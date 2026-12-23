// SPDX-License-Identifier: Apache-2.0
//! Deterministic, host-independent comparison helpers for regression gates.
//!
//! The design is derived from the engineering principles summarized in
//! `docs/research/工程化参考.md` (theme T15). It is an original, minimal
//! implementation of the documented gate contract. Its initial authorship and
//! origin are reported by the original contributor; review is not proof of
//! license clearance. It does not verify rules, authority, sample independence or
//! real host behaviour. Callers supply the frozen gate specification, the
//! comparison context and the complete paired evidence set.

use std::collections::{BTreeMap, BTreeSet};
use std::fmt;

/// How a metric is expected to move. A decrease is harmful for `Maximize`.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Direction {
    Minimize,
    Maximize,
}

/// Whether the non-inferiority margin is an absolute value or a fraction of
/// the baseline magnitude.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Scale {
    Absolute,
    Relative,
}

/// Input identity shared by baseline and candidate runs. All fields are
/// canonicalised (sorted by key); equality is exact string equality.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct ComparisonContext {
    workload_kind: String,
    fields: Vec<(String, String)>,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum InputError {
    EmptyField(&'static str),
    DuplicateContextKey(String),
}

impl fmt::Display for InputError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::EmptyField(name) => write!(f, "empty field: {name}"),
            Self::DuplicateContextKey(key) => write!(f, "duplicate context key: {key}"),
        }
    }
}

impl std::error::Error for InputError {}

impl ComparisonContext {
    /// Builds a canonical context. `workload_kind` distinguishes paired
    /// closed-loop runs from fixed-input open-loop queries; it must never be
    /// mixed silently.
    pub fn new(workload_kind: &str, fields: &[(&str, &str)]) -> Result<Self, InputError> {
        if workload_kind.trim().is_empty() {
            return Err(InputError::EmptyField("workload_kind"));
        }
        let mut sorted = Vec::with_capacity(fields.len());
        for (key, value) in fields {
            if key.trim().is_empty() {
                return Err(InputError::EmptyField("context key"));
            }
            sorted.push(((*key).to_owned(), (*value).to_owned()));
        }
        sorted.sort();
        if sorted.windows(2).any(|pair| pair[0].0 == pair[1].0) {
            let key = sorted
                .windows(2)
                .find(|pair| pair[0].0 == pair[1].0)
                .map(|pair| pair[0].0.clone())
                .unwrap_or_default();
            return Err(InputError::DuplicateContextKey(key));
        }
        Ok(Self {
            workload_kind: workload_kind.trim().to_owned(),
            fields: sorted,
        })
    }

    pub fn workload_kind(&self) -> &str {
        &self.workload_kind
    }

    pub fn fields(&self) -> &[(String, String)] {
        &self.fields
    }

    pub fn matches(&self, other: &Self) -> bool {
        self == other
    }
}

/// A single paired observation. `None` means the evidence is missing and must
/// not be treated as zero.
#[derive(Debug, Clone, PartialEq)]
pub struct PairedObservation {
    pub case: String,
    pub seed: String,
    pub baseline: Option<f64>,
    pub candidate: Option<f64>,
}

/// Frozen gate definition. `margin` and `candidate_limit` must be finite;
/// `margin` must be non-negative.
#[derive(Debug, Clone, PartialEq)]
pub struct GateSpec {
    pub id: String,
    pub case: String,
    pub unit: String,
    pub direction: Direction,
    pub scale: Scale,
    pub margin: f64,
    /// Predeclared, nonempty set of seed/replicate identities for this case.
    /// A missing pair is detected even if neither run sent a row.
    pub expected_seeds: Vec<String>,
    /// Optional absolute candidate bound: upper for Minimize, lower for
    /// Maximize. It is checked
    /// independently of the baseline evidence, so a candidate that already
    /// violates a hard limit cannot pass merely because baseline data is
    /// absent or incomparable.
    pub candidate_limit: Option<f64>,
}

#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)]
pub struct PairKey {
    pub case: String,
    pub seed: String,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Verdict {
    Pass,
    Regression,
    /// Evidence is incomplete, so no pass/fail conclusion is supported.
    Inconclusive,
    /// Baseline and candidate were not measured under the same context.
    Incomparable,
    /// A malformed specification or non-finite/zero-denominator value.
    Invalid,
}

#[derive(Debug, Clone, PartialEq)]
pub struct GateOutcome {
    pub gate_id: String,
    pub verdict: Verdict,
    /// Largest delta in the harmful direction over the pairs that could be
    /// evaluated. Positive means worse than baseline.
    pub worst_harmful_delta: Option<f64>,
    pub comparable: bool,
    pub safety_violations: Vec<PairKey>,
    pub missing_pairs: Vec<PairKey>,
    pub failed_pairs: Vec<PairKey>,
    pub notes: Vec<String>,
}

fn spec_is_valid(spec: &GateSpec) -> Result<(), String> {
    if spec.id.trim().is_empty() {
        return Err("gate id is empty".into());
    }
    if spec.case.trim().is_empty() {
        return Err("gate case is empty".into());
    }
    if spec.unit.trim().is_empty() {
        return Err("gate unit is empty".into());
    }
    if !spec.margin.is_finite() || spec.margin < 0.0 {
        return Err("margin must be finite and non-negative".into());
    }
    let mut expected = BTreeSet::new();
    if spec.expected_seeds.is_empty()
        || spec
            .expected_seeds
            .iter()
            .any(|seed| seed.trim().is_empty() || !expected.insert(seed))
    {
        return Err("expected seeds must be nonempty, unique identities".into());
    }
    if let Some(limit) = spec.candidate_limit {
        if !limit.is_finite() {
            return Err("candidate_limit must be finite".into());
        }
    }
    Ok(())
}

fn invalid_outcome(spec: &GateSpec, note: String) -> GateOutcome {
    GateOutcome {
        gate_id: spec.id.clone(),
        verdict: Verdict::Invalid,
        worst_harmful_delta: None,
        comparable: false,
        safety_violations: Vec::new(),
        missing_pairs: Vec::new(),
        failed_pairs: Vec::new(),
        notes: vec![note],
    }
}

/// Evaluates a frozen gate against paired evidence.
///
/// The expected seed set is part of the gate: an omitted row is not a pass.
/// Malformed identities or definitions are Invalid. A verified hard-bound
/// violation or comparable harmful delta takes precedence over other missing
/// or numerically unevaluable pairs. Otherwise invalid numeric evidence,
/// incompatible comparison contexts, and missing evidence prevent Pass.
/// Bounds are inclusive using actual f64 arithmetic, with no implicit
/// tolerance. The caller owns metric units, context identity and sampling.
pub fn evaluate_gate(
    spec: &GateSpec,
    baseline_context: &ComparisonContext,
    candidate_context: &ComparisonContext,
    pairs: &[PairedObservation],
) -> GateOutcome {
    if let Err(note) = spec_is_valid(spec) {
        return invalid_outcome(spec, note);
    }

    let expected: BTreeSet<&str> = spec.expected_seeds.iter().map(String::as_str).collect();
    let mut received = BTreeMap::new();
    for pair in pairs {
        if pair.case != spec.case || !expected.contains(pair.seed.as_str()) {
            return invalid_outcome(spec, "unplanned case or seed".into());
        }
        if received.insert(pair.seed.as_str(), pair).is_some() {
            return invalid_outcome(spec, "duplicate paired identity".into());
        }
    }

    let comparable = baseline_context.matches(candidate_context);
    let mut outcome = GateOutcome {
        gate_id: spec.id.clone(),
        verdict: Verdict::Inconclusive,
        worst_harmful_delta: None,
        comparable,
        safety_violations: Vec::new(),
        missing_pairs: Vec::new(),
        failed_pairs: Vec::new(),
        notes: Vec::new(),
    };
    let mut invalid_numeric = false;

    for seed in expected {
        let key = PairKey {
            case: spec.case.clone(),
            seed: seed.to_owned(),
        };
        let Some(pair) = received.get(seed) else {
            outcome.missing_pairs.push(key);
            continue;
        };
        // A finite candidate can prove an absolute violation without a
        // baseline. No pair-wise delta is evaluated across contexts.
        if let (Some(candidate), Some(bound)) = (pair.candidate, spec.candidate_limit) {
            if candidate.is_finite() {
                let violated = match spec.direction {
                    Direction::Minimize => candidate > bound,
                    Direction::Maximize => candidate < bound,
                };
                if violated {
                    outcome.safety_violations.push(key.clone());
                }
            }
        }
        if [pair.baseline, pair.candidate]
            .into_iter()
            .flatten()
            .any(|value| !value.is_finite())
        {
            invalid_numeric = true;
            outcome.notes.push(format!("non-finite evidence: {seed}"));
            continue;
        }
        let (Some(baseline), Some(candidate)) = (pair.baseline, pair.candidate) else {
            outcome.missing_pairs.push(key);
            continue;
        };
        if !comparable {
            continue;
        }
        let margin = match spec.scale {
            Scale::Absolute => spec.margin,
            Scale::Relative if baseline != 0.0 => spec.margin * baseline.abs(),
            Scale::Relative => {
                invalid_numeric = true;
                outcome
                    .notes
                    .push(format!("zero relative baseline: {seed}"));
                continue;
            }
        };
        let harmful = match spec.direction {
            Direction::Minimize => candidate - baseline,
            Direction::Maximize => baseline - candidate,
        };
        if !margin.is_finite() || !harmful.is_finite() {
            invalid_numeric = true;
            outcome
                .notes
                .push(format!("comparison arithmetic overflow: {seed}"));
            continue;
        }
        outcome.worst_harmful_delta = Some(
            outcome
                .worst_harmful_delta
                .map_or(harmful, |previous| previous.max(harmful)),
        );
        if harmful > margin {
            outcome.failed_pairs.push(key);
        }
    }

    if !comparable {
        outcome.notes.push("comparison contexts differ".into());
    }
    outcome.verdict = if !outcome.safety_violations.is_empty() || !outcome.failed_pairs.is_empty() {
        Verdict::Regression
    } else if invalid_numeric {
        Verdict::Invalid
    } else if !comparable {
        Verdict::Incomparable
    } else if !outcome.missing_pairs.is_empty() {
        Verdict::Inconclusive
    } else {
        Verdict::Pass
    };
    outcome
}

/// Cumulative cost observation: `calls` invocations, each with `cost_per_call`
/// self cost in a caller-declared unit. The unit is opaque here; mixing units
/// or using inclusive and self costs together is a caller error.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct CostObservation {
    pub calls: u64,
    pub cost_per_call: u64,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum CostShape {
    /// Neither version called the phase.
    BothIdle,
    /// The phase exists only in the candidate.
    AddedPath,
    /// The phase exists only in the baseline.
    RemovedPath,
    /// Both versions call the phase; the delta splits into a call-count
    /// component and a per-call component.
    Rescaled,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum CostError {
    Overflow,
}

impl fmt::Display for CostError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::Overflow => write!(f, "cost decomposition overflowed i128"),
        }
    }
}

impl std::error::Error for CostError {}

/// Exact decomposition of `candidate.calls * candidate.cost_per_call -
/// baseline.calls * baseline.cost_per_call`.
///
/// Components are stored doubled so that
/// `2 * total_delta == call_component_doubled + per_call_component_doubled`
/// holds exactly for integer costs. When a phase exists in only one version,
/// the whole delta is treated as a structural path change and no per-call
/// attribution is invented.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct CostDecomposition {
    pub total_delta: i128,
    pub call_component_doubled: i128,
    pub per_call_component_doubled: i128,
    pub shape: CostShape,
}

impl CostDecomposition {
    pub fn identity_holds(&self) -> bool {
        let lhs = self.total_delta.checked_mul(2);
        let rhs = self
            .call_component_doubled
            .checked_add(self.per_call_component_doubled);
        lhs.is_some() && lhs == rhs
    }

    /// True only when the call-count and per-call components are meaningful
    /// separate attributions.
    pub fn per_call_attribution_supported(&self) -> bool {
        matches!(self.shape, CostShape::Rescaled)
    }
}

fn cost_products(obs: CostObservation) -> Result<i128, CostError> {
    let calls = i128::from(obs.calls);
    let unit = i128::from(obs.cost_per_call);
    calls.checked_mul(unit).ok_or(CostError::Overflow)
}

/// Decomposes a cost change. This is arithmetic attribution for a fixed
/// measurement unit; it is not a causal performance explanation.
pub fn decompose_costs(
    baseline: CostObservation,
    candidate: CostObservation,
) -> Result<CostDecomposition, CostError> {
    let total_baseline = cost_products(baseline)?;
    let total_candidate = cost_products(candidate)?;
    let total_delta = total_candidate
        .checked_sub(total_baseline)
        .ok_or(CostError::Overflow)?;

    let shape = match (baseline.calls, candidate.calls) {
        (0, 0) => CostShape::BothIdle,
        (0, _) => CostShape::AddedPath,
        (_, 0) => CostShape::RemovedPath,
        _ => CostShape::Rescaled,
    };

    let (call_component_doubled, per_call_component_doubled) = match shape {
        CostShape::BothIdle => (0, 0),
        CostShape::AddedPath | CostShape::RemovedPath => {
            let doubled = total_delta.checked_mul(2).ok_or(CostError::Overflow)?;
            (doubled, 0)
        }
        CostShape::Rescaled => {
            let n0 = i128::from(baseline.calls);
            let n1 = i128::from(candidate.calls);
            let c0 = i128::from(baseline.cost_per_call);
            let c1 = i128::from(candidate.cost_per_call);

            let call_component = n1
                .checked_sub(n0)
                .and_then(|dn| c0.checked_add(c1).and_then(|sc| dn.checked_mul(sc)))
                .ok_or(CostError::Overflow)?;
            let per_call_component = c1
                .checked_sub(c0)
                .and_then(|dc| n0.checked_add(n1).and_then(|sn| dc.checked_mul(sn)))
                .ok_or(CostError::Overflow)?;
            (call_component, per_call_component)
        }
    };

    let result = CostDecomposition {
        total_delta,
        call_component_doubled,
        per_call_component_doubled,
        shape,
    };
    if !result.identity_holds() {
        return Err(CostError::Overflow);
    }
    Ok(result)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn context() -> ComparisonContext {
        ComparisonContext::new("paired-closed-loop", &[("runner", "r1"), ("rules", "v1")]).unwrap()
    }

    fn pair(seed: &str, baseline: Option<f64>, candidate: Option<f64>) -> PairedObservation {
        PairedObservation {
            case: "production".into(),
            seed: seed.into(),
            baseline,
            candidate,
        }
    }

    fn spec(direction: Direction, scale: Scale, margin: f64) -> GateSpec {
        GateSpec {
            id: "PROD-DELIVERY".into(),
            case: "production".into(),
            unit: "units/window".into(),
            direction,
            scale,
            margin,
            expected_seeds: vec!["1".into()],
            candidate_limit: None,
        }
    }

    #[test]
    fn context_is_canonical_and_rejects_ambiguous_input() {
        let a =
            ComparisonContext::new("closed-loop", &[("rules", "v1"), ("runner", "r1")]).unwrap();
        let b =
            ComparisonContext::new("closed-loop", &[("runner", "r1"), ("rules", "v1")]).unwrap();
        assert!(a.matches(&b));
        assert_eq!(a.fields()[0].0, "rules");
        assert!(matches!(
            ComparisonContext::new("closed-loop", &[("rules", "v1"), ("rules", "v2")]),
            Err(InputError::DuplicateContextKey(_))
        ));
        assert!(matches!(
            ComparisonContext::new("   ", &[]),
            Err(InputError::EmptyField("workload_kind"))
        ));
    }

    #[test]
    fn non_inferior_candidate_passes_inclusive_boundary() {
        let outcome = evaluate_gate(
            &spec(Direction::Maximize, Scale::Absolute, 0.0),
            &context(),
            &context(),
            &[pair("1", Some(10.0), Some(10.0))],
        );
        assert_eq!(outcome.verdict, Verdict::Pass);
        assert_eq!(outcome.worst_harmful_delta, Some(0.0));
        assert!(outcome.comparable);
    }

    #[test]
    fn harmful_direction_is_respected_for_both_directions() {
        let worse_delivery = evaluate_gate(
            &spec(Direction::Maximize, Scale::Absolute, 0.0),
            &context(),
            &context(),
            &[pair("1", Some(10.0), Some(9.0))],
        );
        assert_eq!(worse_delivery.verdict, Verdict::Regression);
        assert_eq!(worse_delivery.failed_pairs.len(), 1);

        let worse_cost = evaluate_gate(
            &GateSpec {
                id: "PROD-CALLS".into(),
                case: "production".into(),
                unit: "calls".into(),
                direction: Direction::Minimize,
                scale: Scale::Absolute,
                margin: 2.0,
                expected_seeds: vec!["1".into()],
                candidate_limit: None,
            },
            &context(),
            &context(),
            &[pair("1", Some(100.0), Some(102.0))],
        );
        assert_eq!(worse_cost.verdict, Verdict::Pass);
    }

    #[test]
    fn relative_margin_uses_baseline_magnitude() {
        let ok = evaluate_gate(
            &spec(Direction::Minimize, Scale::Relative, 0.1),
            &context(),
            &context(),
            &[pair("1", Some(100.0), Some(110.0))],
        );
        assert_eq!(ok.verdict, Verdict::Pass);

        let bad = evaluate_gate(
            &spec(Direction::Minimize, Scale::Relative, 0.1),
            &context(),
            &context(),
            &[pair("1", Some(100.0), Some(110.5))],
        );
        assert_eq!(bad.verdict, Verdict::Regression);
    }

    #[test]
    fn zero_baseline_cannot_define_relative_margin() {
        let outcome = evaluate_gate(
            &spec(Direction::Maximize, Scale::Relative, 0.1),
            &context(),
            &context(),
            &[pair("1", Some(0.0), Some(1.0))],
        );
        assert_eq!(outcome.verdict, Verdict::Invalid);
    }

    #[test]
    fn missing_evidence_is_inconclusive_not_pass() {
        let mut gate = spec(Direction::Maximize, Scale::Absolute, 0.0);
        gate.expected_seeds.push("2".into());
        let outcome = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[
                pair("1", Some(10.0), Some(10.0)),
                pair("2", None, Some(10.0)),
            ],
        );
        assert_eq!(outcome.verdict, Verdict::Inconclusive);
        assert_eq!(outcome.missing_pairs.len(), 1);
        assert_eq!(outcome.failed_pairs.len(), 0);
    }

    #[test]
    fn empty_pair_set_is_inconclusive() {
        let outcome = evaluate_gate(
            &spec(Direction::Maximize, Scale::Absolute, 0.0),
            &context(),
            &context(),
            &[],
        );
        assert_eq!(outcome.verdict, Verdict::Inconclusive);
    }

    #[test]
    fn hard_limit_violation_fails_even_without_baseline_evidence() {
        let mut gate = spec(Direction::Minimize, Scale::Absolute, 0.0);
        gate.candidate_limit = Some(0.0);
        let outcome = evaluate_gate(&gate, &context(), &context(), &[pair("1", None, Some(1.0))]);
        assert_eq!(outcome.verdict, Verdict::Regression);
        assert_eq!(outcome.safety_violations.len(), 1);

        let within = evaluate_gate(&gate, &context(), &context(), &[pair("1", None, Some(0.0))]);
        assert_eq!(within.verdict, Verdict::Inconclusive);
    }

    #[test]
    fn different_contexts_are_incomparable() {
        let baseline = ComparisonContext::new("closed-loop", &[("runner", "r1")]).unwrap();
        let candidate = ComparisonContext::new("closed-loop", &[("runner", "r2")]).unwrap();
        let outcome = evaluate_gate(
            &spec(Direction::Maximize, Scale::Absolute, 0.0),
            &baseline,
            &candidate,
            &[pair("1", Some(10.0), Some(10.0))],
        );
        assert_eq!(outcome.verdict, Verdict::Incomparable);
        assert!(!outcome.comparable);
    }

    #[test]
    fn malformed_spec_or_values_are_invalid() {
        let mut gate = spec(Direction::Maximize, Scale::Absolute, -1.0);
        let negative_margin = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("1", Some(1.0), Some(1.0))],
        );
        assert_eq!(negative_margin.verdict, Verdict::Invalid);

        gate.margin = 0.0;
        let non_finite = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("1", Some(f64::NAN), Some(1.0))],
        );
        assert_eq!(non_finite.verdict, Verdict::Invalid);

        let wrong_case = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[PairedObservation {
                case: "other".into(),
                seed: "1".into(),
                baseline: Some(1.0),
                candidate: Some(1.0),
            }],
        );
        assert_eq!(wrong_case.verdict, Verdict::Invalid);

        let duplicate = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[
                pair("1", Some(1.0), Some(1.0)),
                pair("1", Some(1.0), Some(1.0)),
            ],
        );
        assert_eq!(duplicate.verdict, Verdict::Invalid);
    }

    #[test]
    fn confirmed_regression_is_not_hidden_by_other_missing_pairs() {
        let mut gate = spec(Direction::Maximize, Scale::Absolute, 0.0);
        gate.expected_seeds.push("2".into());
        let outcome = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[
                pair("1", Some(10.0), Some(8.0)),
                pair("2", Some(10.0), None),
            ],
        );
        assert_eq!(outcome.verdict, Verdict::Regression);
        assert_eq!(outcome.failed_pairs.len(), 1);
        assert_eq!(outcome.missing_pairs.len(), 1);
    }

    #[test]
    fn absent_expected_pair_cannot_pass() {
        let mut gate = spec(Direction::Maximize, Scale::Absolute, 0.0);
        gate.expected_seeds.push("omitted".into());
        let outcome = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("1", Some(8.0), Some(9.0))],
        );
        assert_eq!(outcome.verdict, Verdict::Inconclusive);
        assert_eq!(outcome.missing_pairs[0].seed, "omitted");
        let extra = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("unexpected", Some(8.0), Some(9.0))],
        );
        assert_eq!(extra.verdict, Verdict::Invalid);
        gate.expected_seeds.push("1".into());
        assert_eq!(
            evaluate_gate(&gate, &context(), &context(), &[]).verdict,
            Verdict::Invalid
        );
    }

    #[test]
    fn relative_margin_and_delta_overflow_are_not_pass() {
        let gate = spec(Direction::Minimize, Scale::Relative, 2.0);
        let overflowed_margin = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("1", Some(f64::MAX), Some(f64::MAX))],
        );
        assert_eq!(overflowed_margin.verdict, Verdict::Invalid);
        let gate = spec(Direction::Maximize, Scale::Absolute, 0.0);
        let overflowed_delta = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("1", Some(-f64::MAX), Some(f64::MAX))],
        );
        assert_eq!(overflowed_delta.verdict, Verdict::Invalid);
    }

    #[test]
    fn maximizing_absolute_floor_survives_invalid_baseline() {
        let mut gate = spec(Direction::Maximize, Scale::Absolute, 0.0);
        gate.candidate_limit = Some(5.0);
        let below = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("1", Some(f64::NAN), Some(4.0))],
        );
        assert_eq!(below.verdict, Verdict::Regression);
        assert_eq!(below.safety_violations.len(), 1);
        let boundary = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[pair("1", Some(5.0), Some(5.0))],
        );
        assert_eq!(boundary.verdict, Verdict::Pass);
    }

    #[test]
    fn confirmed_delta_is_not_erased_by_unevaluable_relative_pair() {
        let mut gate = spec(Direction::Maximize, Scale::Relative, 0.1);
        gate.expected_seeds.push("2".into());
        let result = evaluate_gate(
            &gate,
            &context(),
            &context(),
            &[
                pair("1", Some(20.0), Some(12.0)),
                pair("2", Some(0.0), Some(0.0)),
            ],
        );
        assert_eq!(result.verdict, Verdict::Regression);
        assert!(!result.notes.is_empty());
        assert_eq!(result.failed_pairs.len(), 1);
    }

    #[test]
    fn cost_decomposition_call_amplification() {
        let d = decompose_costs(
            CostObservation {
                calls: 7,
                cost_per_call: 11,
            },
            CostObservation {
                calls: 23,
                cost_per_call: 11,
            },
        )
        .unwrap();
        assert_eq!(d.shape, CostShape::Rescaled);
        assert_eq!(d.total_delta, 176);
        assert_eq!(d.call_component_doubled, 352);
        assert_eq!(d.per_call_component_doubled, 0);
        assert!(d.identity_holds());
        assert!(d.per_call_attribution_supported());
    }

    #[test]
    fn cost_decomposition_per_call_slowdown() {
        let d = decompose_costs(
            CostObservation {
                calls: 13,
                cost_per_call: 17,
            },
            CostObservation {
                calls: 13,
                cost_per_call: 29,
            },
        )
        .unwrap();
        assert_eq!(d.shape, CostShape::Rescaled);
        assert_eq!(d.total_delta, 156);
        assert_eq!(d.call_component_doubled, 0);
        assert_eq!(d.per_call_component_doubled, 312);
        assert!(d.identity_holds());
    }

    #[test]
    fn cost_decomposition_splits_mixed_change() {
        let d = decompose_costs(
            CostObservation {
                calls: 5,
                cost_per_call: 7,
            },
            CostObservation {
                calls: 9,
                cost_per_call: 17,
            },
        )
        .unwrap();
        assert_eq!(d.total_delta, 118);
        assert_eq!(d.call_component_doubled, 96);
        assert_eq!(d.per_call_component_doubled, 140);
        assert!(d.identity_holds());
    }

    #[test]
    fn structural_path_changes_are_not_per_call_attribution() {
        let added = decompose_costs(
            CostObservation {
                calls: 0,
                cost_per_call: 50,
            },
            CostObservation {
                calls: 10,
                cost_per_call: 20,
            },
        )
        .unwrap();
        assert_eq!(added.shape, CostShape::AddedPath);
        assert_eq!(added.total_delta, 200);
        assert_eq!(added.call_component_doubled, 400);
        assert_eq!(added.per_call_component_doubled, 0);
        assert!(added.identity_holds());
        assert!(!added.per_call_attribution_supported());

        let removed = decompose_costs(
            CostObservation {
                calls: 10,
                cost_per_call: 20,
            },
            CostObservation {
                calls: 0,
                cost_per_call: 50,
            },
        )
        .unwrap();
        assert_eq!(removed.shape, CostShape::RemovedPath);
        assert_eq!(removed.total_delta, -200);

        let idle = decompose_costs(
            CostObservation {
                calls: 0,
                cost_per_call: 0,
            },
            CostObservation {
                calls: 0,
                cost_per_call: 99,
            },
        )
        .unwrap();
        assert_eq!(idle.shape, CostShape::BothIdle);
        assert_eq!(idle.total_delta, 0);
        assert!(idle.identity_holds());
    }

    #[test]
    fn cost_identity_and_reversal_in_a_mixed_integer_domain() {
        let counts = [0u64, 1, 3, 17];
        let unit_costs = [0u64, 2, 9, 23, 127, 4096];
        for old_calls in counts {
            for new_calls in counts {
                for old_cost in unit_costs {
                    for new_cost in unit_costs {
                        let before = CostObservation {
                            calls: old_calls,
                            cost_per_call: old_cost,
                        };
                        let after = CostObservation {
                            calls: new_calls,
                            cost_per_call: new_cost,
                        };
                        let forward = decompose_costs(before, after).unwrap();
                        let reverse = decompose_costs(after, before).unwrap();
                        assert!(forward.identity_holds());
                        assert_eq!(forward.total_delta, -reverse.total_delta);
                        let expected = i128::from(new_calls) * i128::from(new_cost)
                            - i128::from(old_calls) * i128::from(old_cost);
                        assert_eq!(forward.total_delta, expected);
                    }
                }
            }
        }
    }

    #[test]
    fn cost_overflow_is_reported() {
        let huge = CostObservation {
            calls: u64::MAX,
            cost_per_call: u64::MAX,
        };
        assert_eq!(decompose_costs(huge, huge), Err(CostError::Overflow));
    }
}

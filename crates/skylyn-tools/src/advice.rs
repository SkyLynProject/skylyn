// SPDX-License-Identifier: Apache-2.0
//! A result container and caller-controlled projection, not a solver.

use crate::knowledge::Knowledge;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Completion {
    Complete,
    DeadlineReached,
    Timeout,
    Unavailable,
    Cancelled,
    Failed,
}

/// The caller supplies these fields. The container cannot validate deadlines,
/// legal visibility, actual search completeness or model provenance.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct QueryMetadata {
    pub request_id: String,
    pub rules_version: String,
    pub context_ref: String,
    pub completion: Completion,
    pub unexplored_scope: Knowledge<String>,
    pub rejected_or_unknown_reasons: Vec<String>,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Empirical<E> {
    Disabled,
    Enabled(Knowledge<E>),
}

/// All candidates actually obtained and verified by the upstream solver.
/// This type does not rank or silently discard candidates.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Advice<I, D, C, E> {
    pub metadata: QueryMetadata,
    pub input: Knowledge<I>,
    pub derivation: Knowledge<D>,
    pub candidates: Vec<C>,
    pub empirical: Empirical<E>,
}

/// Default is the full standard result. The caller must explicitly select
/// a narrower view. Metadata remains present for every projection.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct ResponseDetail {
    pub input: bool,
    pub derivation: bool,
    pub candidates: bool,
    pub empirical: bool,
}

impl Default for ResponseDetail {
    fn default() -> Self {
        Self {
            input: true,
            derivation: true,
            candidates: true,
            empirical: true,
        }
    }
}

impl ResponseDetail {
    pub const CANDIDATES_ONLY: Self = Self {
        input: false,
        derivation: false,
        candidates: true,
        empirical: false,
    };
}

pub struct AdviceView<'a, I, D, C, E> {
    pub metadata: &'a QueryMetadata,
    pub input: Option<&'a Knowledge<I>>,
    pub derivation: Option<&'a Knowledge<D>>,
    pub candidates: Option<&'a [C]>,
    pub empirical: Option<&'a Empirical<E>>,
}

impl<I, D, C, E> Advice<I, D, C, E> {
    pub fn project(&self, detail: ResponseDetail) -> AdviceView<'_, I, D, C, E> {
        AdviceView {
            metadata: &self.metadata,
            input: detail.input.then_some(&self.input),
            derivation: detail.derivation.then_some(&self.derivation),
            candidates: detail.candidates.then_some(self.candidates.as_slice()),
            empirical: detail.empirical.then_some(&self.empirical),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::knowledge::UnknownReason;

    fn sample() -> Advice<&'static str, &'static str, u32, u32> {
        Advice {
            metadata: QueryMetadata {
                request_id: "demo".into(),
                rules_version: "rules-v1".into(),
                context_ref: "snapshot-1".into(),
                completion: Completion::DeadlineReached,
                unexplored_scope: Knowledge::Known("remaining combinations".into()),
                rejected_or_unknown_reasons: vec!["additional search incomplete".into()],
            },
            input: Knowledge::Known("legal input"),
            derivation: Knowledge::Known("declared calculation"),
            candidates: vec![1, 2, 3],
            empirical: Empirical::Enabled(Knowledge::Unknown(UnknownReason::InsufficientEvidence)),
        }
    }

    #[test]
    fn standard_returns_all_parts_and_candidates() {
        let a = sample();
        let view = a.project(ResponseDetail::default());
        assert_eq!(view.input, Some(&a.input));
        assert_eq!(view.derivation, Some(&a.derivation));
        assert_eq!(view.candidates, Some(&[1, 2, 3][..]));
        assert_eq!(view.empirical, Some(&a.empirical));
        assert_eq!(view.metadata.completion, Completion::DeadlineReached);
    }

    #[test]
    fn explicit_projection_retains_completion_and_full_candidate_set() {
        let a = sample();
        let view = a.project(ResponseDetail::CANDIDATES_ONLY);
        assert!(view.input.is_none());
        assert!(view.derivation.is_none());
        assert!(view.empirical.is_none());
        assert_eq!(view.candidates, Some(&[1, 2, 3][..]));
        assert_eq!(view.metadata, &a.metadata);
        assert_eq!(a.candidates.len(), 3);
    }
}

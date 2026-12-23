# skylyn-tools — experimental Rust library

Status: 0.2.0 development scaffold; unpublished, API unstable. License: Apache-2.0 ([LICENSE](../../LICENSE), [NOTICE](../../NOTICE)). The starter code is reported as independently authored. The current candidate includes a review correction; upstream provenance and permissions must still be confirmed before publication.

## Purpose

Host-independent, dependency-free building blocks for projects using SkyLyn or just its tools. Does not hold an actual game, tasks, actor scheduler, authorization, or global action budget. No solver, deadline enforcement, event ordering, rollback, profiling or host conformance is implemented by this crate. Architecture remains language-independent.

| Module | Current scope |
|---|---|
| `knowledge` | Explicit known/unknown value and reason; map without conflating absence with false |
| `quantity` | Checked nonnegative integer quantity arithmetic for identical declared measurement bases |
| `advice` | Generic full result container and explicit borrowed projections; preserve every supplied candidate and completeness metadata |
| `regression` (0.2.0) | Deterministic paired-evidence gate evaluation and exact cost-change decomposition for engineering regression research |

The `Unit` label is a caller-defined semantic identifier, not a unit conversion system. A caller must establish comparable measurement bases and avoid double counting. CPU time, game time, actor-time, resource units and opportunity value are not interchangeable. `Advice` does not verify inputs, permissions, actual completeness or deadlines. Upstream code must implement these contracts.

### `regression` scope and limits

Derived from the principles summarized in [工程化参考](../../docs/research/工程化参考.md) theme T15, reported by the original author as independently written; no reference comparator is bundled. Review cannot certify the authoring process.

- `ComparisonContext`: canonical caller-supplied run identity (workload kind plus sorted fields). Exact inequality yields `Incomparable`; the crate does not collect or authenticate those fields.
- `evaluate_gate`: applies a frozen `GateSpec` with explicit `expected_seeds`, direction, margin and optional candidate bound. Omitted expected pairs or missing values cannot pass; duplicate or unplanned identities are invalid. The absolute limit is an upper bound for Minimize and a lower bound for Maximize. Finite hard violations and comparable harmful deltas take precedence over other missing or unevaluable observations. Non-finite inputs/intermediate arithmetic, zero relative baseline, and malformed specifications cannot pass. The threshold check is inclusive with no hidden floating-point tolerance.
- `decompose_costs`: exact integer attribution of a cumulative cost change into call-count and per-call components (stored doubled so the identity is exact), with added/removed paths reported as structural changes without invented per-call attribution. It is arithmetic attribution, not a causal performance explanation.
- Not implemented here: sampling design, confidence intervals, multiplicity correction, behavior traces, host authority, rule checks or threshold calibration. The caller freezes the complete expected seed set, units, contexts and the statistical method. The API now requires expected_seeds; migrate callers and review candidate_limit direction before adoption. See also [tools.md](../../skills/skylyn-development/references/tools.md).

## Local use (after validation)

```toml
[dependencies]
skylyn-tools = { path = "../skylyn/crates/skylyn-tools" }
```

```rust
use skylyn_tools::quantity::{Quantity, Unit};

let ticks = Unit { domain: "simulation".into(), symbol: "tick".into() };
let movement = Quantity { unit: ticks.clone(), value: 12 };
let preparation = Quantity { unit: ticks, value: 8 };
// Only use addition when costs actually compose sequentially.
assert_eq!(movement.checked_add(&preparation).unwrap().value, 20);
```

Parallel actions, conditional outcomes, overlapping resources and opportunity costs require separate real analysis; this helper does not assume their additivity.

## Verification (run at repository root)

```bash
cargo fmt --all -- --check
cargo check --workspace --locked --offline
cargo test --workspace --locked --offline
cargo clippy --workspace --all-targets --locked --offline -- -D warnings
```

Historical result for the original candidate (not the revised source): 2026-12-23, `rustc 1.99.1` / `cargo 1.99.1`, offline workspace checks passed; `24 passed` unit tests (7 existing + 17 `regression`). The 625-combination identity test is an exhaustive small-domain check of the decomposition formula, not a statistical or host experiment. The 0.1.0 delivery remained UNTESTED in its original integration environment because no Rust toolchain was available there; that historical note is superseded only for the checks recorded above. Current review: Rust toolchain unavailable, fmt/check/test/clippy BLOCKED for the corrected candidate. Do not adopt or publish until all checks pass on this exact tree. No network dependencies are declared; the workspace `Cargo.lock` records the local lock. Do not interpret unit tests as conformance or host performance evidence.

Next modules depend on actual domain requests and license-reviewed reference knowledge. Prefer small standalone, testable tools and semantic composition; do not require callers to instantiate all five layers. See [RM-015](../../docs/note/SkyLyn-RM-015-退化抑制与Rust公共工具库.md) and [工程化参考](../../docs/research/工程化参考.md).

## Maintenance / 维护入口

See [SkyLyn skill: tool maintenance](../../skills/skylyn-development/references/tools.md) and the [tool proposal template](../../skills/skylyn-development/assets/tool-proposal.md). Keep the crate host-independent, document actual consumers, error/unknown semantics, examples, compatibility and tests. Follow SHARING for cross-project validation. / 新增 `regression` 模块属本地离线实现与单元测试，不代表任何真实宿主、跨项目采用或 C0/C1/C2/E1/E2 验收。
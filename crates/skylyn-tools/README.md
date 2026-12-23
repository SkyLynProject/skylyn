# skylyn-tools — experimental Rust library

Status: 0.1.0 development scaffold; unpublished, API unstable, compilation and tests UNTESTED in the integration environment. License: Apache-2.0 ([LICENSE](../../LICENSE), [NOTICE](../../NOTICE)). This is independently written starter code, not a port of any upstream project.

## Purpose

Host-independent, dependency-free building blocks for projects using SkyLyn or just its tools. Does not hold an actual game, tasks, actor scheduler, authorization, or global action budget. No solver, deadline enforcement, event ordering, rollback, profiling or host conformance is implemented by this crate. Architecture remains language-independent.

| Module | Current scope |
|---|---|
| `knowledge` | Explicit known/unknown value and reason; map without conflating absence with false |
| `quantity` | Checked nonnegative integer quantity arithmetic for identical declared measurement bases |
| `advice` | Generic full result container and explicit borrowed projections; preserve every supplied candidate and completeness metadata |

The `Unit` label is a caller-defined semantic identifier, not a unit conversion system. A caller must establish comparable measurement bases and avoid double counting. CPU time, game time, actor-time, resource units and opportunity value are not interchangeable. `Advice` does not verify inputs, permissions, actual completeness or deadlines. Upstream code must implement these contracts.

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
cargo generate-lockfile --offline
cargo fmt --all -- --check
cargo check --workspace --locked --offline
cargo test --workspace --locked --offline
cargo clippy --workspace --all-targets --locked --offline
```

Use a locally available stable Rust toolchain. No network dependencies are declared. No lockfile is fabricated; maintainer may commit the real generated lockfile after checks. All seven initial Rust unit tests are UNTESTED at delivery because cargo/rustc/rustfmt are unavailable. Fix formatting and compilation errors before adopting; record toolchain and output. Do not interpret tests as conformance or host performance evidence.

Next modules depend on actual domain requests and license-reviewed Reference evidence. Prefer small standalone, testable tools and semantic composition; do not require callers to instantiate all five layers. See [RM-015](../../docs/note/SkyLyn-RM-015-退化抑制与Rust公共工具库.md).

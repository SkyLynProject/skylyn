# DR-002 verification / 验证回执

2026-12-24。范围：上传快照静态检查、自编 Python 教学模型、开发导航结构验证。不是 v2.1 或领域实现验收。

## Independent examples

[Python model](dr002_contract_examples.py) and [actual local test output](dr002-contract-examples-result.txt). No dependencies other than Python 3 standard library. Run from repository root:

```sh
python docs/research/verification/dr002_contract_examples.py
python skills/skylyn-development/scripts/knowledge.py --repo . validate
python -m unittest discover -s skills/skylyn-development/tests -v
```

| Evidence scope | Checks | Result and limits |
|---|---|---|
| Issuer generation and pending effects | 2 unit tests; actor-scoped transfer, revoke, historical effect, other actor unaffected | PASS, synthetic acceptance/observation only; no host concurrency, actual authority grant, pause/resume or transaction implementation |
| Policy and member ledger | 5 unit tests; explicit ratio rounding/infeasibility, 8/4/16 example, 4/0 shared, fixed identity unavailable, double lease/availability | PASS, synthetic members only; no purchase, seat/cargo, release protocol or scheduler |
| L0 registry and composition | 5 unit tests; new known recipe, rejected invalid registration, multiple bounded candidates, changed conditions/unknown, version and pure query | PASS, toy monotonic symbolic search only; no temporal, consuming, negative-effect, cyclic dependency validation, real execution, time budget or security model |
| DR-002 revision 0.2 clarification | 5 additional unit tests: coupled/independent control ports; known dimensions with unknown effects; multiple projections with explicit semantic IDs; direct and composed task identity | PASS, synthetic declared domains, simple queries and ledger only; no inference of actual topology, native isolation, semantic derivation, policy engine, complete Task lifecycle or game behavior |
| Skill navigation | [actual local output](dr002-skill-validation.txt): 48 routes / 52 cases, 12 unit tests | PASS, structure and teaching checks only |
| Real host and game performance | All R21-S01–10, R22-S01–08, R23-S01–11 | UNTESTED (29). No game, Rust, Java or live host tests executed. |

No derived "PASS" for a host case. Model choices (one issuer per synthetic actor, explicit fixed members, ceil/min and floor/max ratio, exact dependency version, all-or-nothing registration) are illustrations, not required APIs or validated universal rules.

## Real project evidence collection

For Minecraft, run a multi-Actor engineering project with an isolated member blocked, then verify other valid work and actual effects. Trace report -> plan mutation -> permits -> command -> observed results. For VERA20K, trace strategy orders through actual final admission and execution; distinguish hard host safety, selected advice and unauthorized competing soft veto. Add an isolated resource contention scene and legal zero-reserve pool, then a normal whole game replay. For both, first add a new known-mechanism object using only L0 registration; compare against a genuinely unsupported mechanic; independently validate actual host effects. Record build hash, scenario, grants, policy versions, legal observations, actual command outcomes, blocked work, role ownership, game cost and compute cost. Compare identical scenes and seeds with current behavior, default delegated execution and scoped direct control if supported. Do not interpret a static call-path observation as a unique causal explanation or benchmark.

---
name: skylyn-development
description: Develop, review, debug, test, and maintain SkyLyn architecture bots and reusable components across VERA20K, SC2, Minecraft or new hosts. 查找五层权责、授权自治、资源池、协作、能力成熟度、经验、宿主接口、测试回归和共享工具；用于实现新功能、定位缺陷、迁移、贡献新案例，以及复用已确认决策避免重复提问。
metadata:
  version: "0.5.0"
  architecture-baseline: "v2.0"
---

# SkyLyn Development

Use this skill for work affecting SkyLyn behavior, contracts, reusable tools, host adaptation or validation. It is a navigation/workflow layer for developers, **not an additional runtime layer or a new frozen specification**.

## Before asking / 先查决定再提问
Use [decision workflow](../../docs/research/DECISION-WORKFLOW.zh.md) ([English](../../docs/research/DECISION-WORKFLOW.md)) and [DECISION-INDEX.md](references/DECISION-INDEX.md). Reuse settled applicable answers; verify original source and later qualifications. Ordinary authorized reversible implementation choices need not be referred back to the maintainer. Ask only a material unresolved difference, real conflict or required access/authority, not the whole previously answered question. Missing/old index is not proof of no decision. Record explicit new replies in canonical DR/RM or approved version changes; questions stay pending until actual resolution. No automatic client or sibling-repository loading is assumed.

## Start here / 开发前必查
1. Read the current project's AGENTS.md and establish which SkyLyn source version applies. Prefer the actual pinned main repository. Do not silently use an outdated snapshot; if unavailable, use the explicit bundled snapshot only for research/navigation and report limits.
2. Read [QUICK-REFERENCE.md](references/QUICK-REFERENCE.md) and select relevant route IDs. Use the lookup below if Python is available. Do not read every memo for every task. First integration and architecture reviews still follow the root AGENTS full baseline reading rule.
3. Read selected original normative clauses and relevant RM sections, then inspect actual local call paths and tests. Lookup output is navigation, not authority or execution evidence.
4. Follow [workflow](references/workflow.md). Before changing behavior, record owner, grant, input conditions, expected effects and baseline. Preserve correct behavior, minimize unnecessary changes.
5. Follow [testing](references/testing.md) and cite actual tests/status in the result. When discovering reusable knowledge, follow [maintenance](references/maintenance.md). For Rust utilities, read [tools](references/tools.md).

## Lookup
From this Skill directory:
```
python scripts/knowledge.py --repo <skylyn-root> decision "L1没有明确指示，L3可以自己决定吗"
python scripts/knowledge.py --repo <skylyn-root> decision DR-002:DR2-D07
python scripts/knowledge.py --repo <skylyn-root> decision --open
python scripts/knowledge.py --repo <skylyn-root> decision --requests
python scripts/knowledge.py --repo <skylyn-root> lookup "资源池 运输 预约"
python scripts/knowledge.py --repo <skylyn-root> show ORG-05
python scripts/knowledge.py --repo <skylyn-root> case C05
python scripts/knowledge.py --repo <skylyn-root> catalog DR-Q35
```
`--repo` refers to the actual architecture repository, not the domain project. With no `--repo`, the script uses the containing main repo if present, otherwise an explicit exported source snapshot. It never fetches network data. Inspect reported source origin; snapshot use does not prove current repository parity. Without Python, read DECISION-INDEX.md and routes.json/cases.json and open the named original documents manually. The decision command checks source identity and does not silently return stale decision summaries.

## Decision boundaries (short)
- Player grants and Host actual rules/effects constrain all action. Legal mechanism, implementation support, authorization, current feasibility, admission and actual effect differ.
- L0 shares rule interpretation, capability/experience, calculators and reusable tools. L1 sets goals and values. L2 owns organizational facts, tasks, allocations and commitments. L3 owns task-local choices, one active Mission. L4 implements valid intent. Roles are logical, not mandatory separate processes.
- Explicit valid constraints bind; unspecified methods within approved delegation/default policy are free for the responsible layer. No new authority from silence. Out-of-scope change requires coordination. Keep valid work while waiting; reject stale/revoked work.
- L2 can prepare pools and self-service under validated prior authorization, not transfer ownership to L3. Pool role is not a second Mission. Query does not grant control.
- Frozen v2.0 takes precedence over research candidates. The latest DR supplements propose an established-experience runtime profile; v2.0 optional experience service is not silently removed.
- Do not fake unsupported mechanisms or game effects. Respect legal visibility, fairness, deadlines, no host blocking. Do not claim implementation status from file names.
- Tests and examples are evidence only within their actual scope. Report blocked/unrun tests accurately. Do not publish, push, or install dependencies without authorization.

## Maintain / end of task
Short receipt: relevant route IDs, sources actually read, owner and local path, tests and limits, reusable finding (or none). No need for this on unrelated trivial edits. Use the templates in assets/ and canonical contribution process in SHARING.zh.md. Agents may add navigational records and candidate cases; normative changes require independent approval.

See [maintenance](references/maintenance.md), [tool maintenance](references/tools.md), [testing](references/testing.md). Portable export has pinned source copies solely for offline reading; do not treat them as the authoritative working repo.

## Failure knowledge / CAP-001
Use the main repo `sharing/README.md` and `sharing/INDEX.md` for contributions. Consult ORG-08/09, LIFE-04, ENG-03/04 for opportunity preservation, stale dependencies, related task progress, research collection and missing measurements. `case CAP-S01` through `case CAP-S07` are semantic scenario designs, not executed tests. Never distribute restricted originals; use permitted summaries and source fingerprints.

## Engineering reference / 工程化参考
For cross-domain engineering questions — dynamic rule knowledge, bounded query completeness, planning/joint-feasibility limits, reliability counterexamples, regression gates and cost decomposition — read `docs/research/工程化参考.md` in the main repository, then routes ENG-05–ENG-14 and cases C13–C16. It records reference research, offline re-runs and independently authored workshop examples with evidence boundaries. The original `crates/skylyn-tools::regression` candidate reported unit tests; the corrected candidate has Rust checks BLOCKED pending a toolchain (no host validation, no calibrated thresholds); it does not replace the real host path or frozen specification. Reference-library originals stay external and permission-bound: do not copy unlicensed or restricted code.

## DR-002 current development direction
For five-layer ownership, interventions, direct control, policy and L0 extension, read [delegation-and-l0.md](references/delegation-and-l0.md) and routes AUTH-05/06, ORG-10/11, CAP-04/05, ENG-15. DR2-D01–08 are maintainer-confirmed; A/P/M are candidate development contracts. General L1→L4 fine control is an optional version-extension candidate; never impose serial approval or bypass Host admission. L0 modular discovery/composition must not confer control or assign resources. Control granularity follows actual Host topology, L0 multiple semantic projections coexist, and L1 may issue a procedural Task directly or use tools without mandated Policy/DSL. The 29 new host scenario designs remain UNTESTED; independent synthetic examples do not prove runtime behavior.

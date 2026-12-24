# DR-002 · Autonomy, organizational policy and modular L0 development contract

2026-12-24 | revision 0.2 | [Chinese working text](DR-002-ENGINEERING-SUPPLEMENT.zh.md)

**Status:** the maintainer confirmed the design directions and authorized repository refinement. The detailed engineering contracts are candidates, not frozen v2.1 MUSTs. The seven v2.0 root documents, existing IDs and evidence remain intact. Experimental differences must be declared; neither this document nor the Skill grants v2.0 conformance.

## 1. Confirmed design (independent DR-002 numbering)

| ID | Confirmed direction |
|---|---|
| DR2-D01 | L1–L4 work independently under shared purposes, valid delegation and mutual trust, interacting as necessary. |
| DR2-D02 | Higher responsibilities can control lower ones finely; L1 may give detailed game intents directly to L4. Direct control is optional, not a required path or the default. |
| DR2-D03 | Unnecessary escalation, approvals, scheduling, supervision, constraints and substitution of decisions burden the organization. Account for their costs rather than prohibiting cross-layer communication. |
| DR2-D04 | L1 composes and adjusts organizational policies using L0 tools; percentages, fixed counts/types/identities, reserve, shared use and scaling are options, not a mandatory template. |
| DR2-D05 | L0 should be modular, registrable, discoverable and composable; adding known semantics should reuse other layers where possible. L1–L4 need not use equally granular plug-ins, but responsibility, state and execution boundaries remain distinct. |
| DR2-D06 | Control granularity depends on actual scenarios and native topology. Dividing one Minecraft actor's coupled behavior among controllers typically creates problems; a vehicle with multiple independently controllable capabilities may be split where genuinely supported. |
| DR2-D07 | L0 may expose multiple information dimensions, levels of detail, rich classifications and standardized tool methods for the same object. Fine-grained compatible mechanisms are reusable; labels complement them, never replace them. Known properties remain understandable despite novel effects, which must be represented as unknown when appropriate. |
| DR2-D08 | L1 is free to use composition tools to assign durable work to L2, or directly issue a procedural Task. No compulsory policy engine, DSL, editor or authoring workflow. |

The transport-pool examples are alternatives: 5/10/15 percent; eight IFVs with at least four serving transport and the others providing support/defense, expandable to sixteen when funds allow; or four shared vehicles with no dedicated reserve. They do not fix defaults, denominators, rounding, scheduling, or game strategy.

## 2. Responsibility and ownership

| Owner | Formal state and authority | Interface and limits |
|---|---|---|
| L0 | Knowledge revisions, interpretations, tool descriptors, bounded computations | discovery, query, composition, policy evaluation; no strategy, task, resource or native action authority |
| L1 | objectives, policies, priority, risk trade-offs and explicit control requests | acceptance, fixed/delegated parameters, organizational ordinances, optional fine-grained intent; do not routinely replace local choices |
| L2 | durable tasks, organizational facts/OA, resource/member commitments, capacity, coordination and acceptance | contracts, constraints, shared queries and authorized service transactions; no routine actor scripts or parallel ledgers |
| L3 | one active actor task, local intent, target/method/tools, cooperation and recovery | continuing intent, evidence, blockers, support; no new strategy, task-external resource appropriation or needless per-step approvals |
| L4 | skill process, mechanism details, submission and real feedback | execute valid intent, native admission and evidence; do not invent objectives or substitute independent soft-risk preferences |
| Player/Host (not extra layers) | current authorization, native rules, state, effects | legal observations, native admission and feedback; no bypass or fabricated outcome |

Logical roles can be co-located. Reading, advice, notification and assistance do not by themselves trespass on another owner's state. Many proposal sources may exist, but adoption and native submission must have an identifiable authority.

## 3. Candidate autonomy and intervention contracts

- **DR2-A01**: default autonomy within valid delegation until completion, cancellation, invalid conditions/authority or a genuine external decision requirement; silence grants no authority; no mandatory synchronous chain.
- **DR2-A02**: authorized upper roles may choose coarse delegation, fixed parameters, temporary directives or detailed control. Ordinary delegated choices remain local; identify object, reason, scope, effects and end condition for intervention. Fine control is not the default.
- **DR2-A03**: candidate direct L1→L4 control does not require L2/L3 replanning/approval; establish scoped control ownership and generation, suppress conflicting new commands, retain durable tasks and real progress, notify/reconcile L2, suspend/handoff/recover L3 as appropriate. Resolve actual resource conflicts and Host admission. Account for non-retractable in-flight effects. Revalidate on return, never revive stale intent.
- **DR2-A03a (D06)**: derive conflict scope from real control ports, mutually exclusive state, shared resources and effect dependencies. For tightly coupled behavior (typical Minecraft movement, interaction, tool state and recovery), favor unified intent/actor handoff rather than artificial concurrent issuers. Verified independent ports on a vehicle may be scoped separately if shared resources and conflicting effects are coordinated. Distinct ports do not automatically imply distinct actors, missions or resources; follow actual topology under ACTOR-06 and INTERACTION. Reconcile changing dependencies.
- **DR2-A04**: L4 resolves skill details, L3 local choices/risk, L2 cross-task capacity/dependencies, L1 objectives/policy/trade-offs. Escalate genuine out-of-scope conflict, exhausted recovery or significant anomaly to a competent owner; reports are not inherently approval requests and unaffected work continues.
- **DR2-A05**: isolate according to real dependencies; actor block is not project block, replan/phase change need not invalidate unrelated work, action failure is not objective failure. Hard authority/rule changes stop affected new operations, without erasing real history or in-flight settlement.
- **DR2-A06**: evaluate in-game opportunity/interruption/handoff/waste separately from computing/wait/communication overhead. Do not freeze one cost formula or approval count. Legal authority is non-tradable. Trust is supported by scoped delegation and actual capability/evidence, not guessed success.
- **DR2-A07**: trace actual decisions, state writes, arbitration, post-filters and recovery. Distinguish facts, proposals, allocations, intent, execution and evidence. Reduce competing soft decision owners; names are not conformance.

## 4. Candidate policy and pool contracts

- **DR2-P01**: L0 offers selectors, predicates, quantities, capacities, estimates, matching, scheduling, constraints and transaction helpers; L1 composes policy and L2 owns formal allocation. Evaluation is not new strategic authority.
- **DR2-P01a (D08)**: L1 may author objectives, acceptance, fixed workflow steps/conditions and delegated choices directly; delegate workflow choice to L2; or build procedures/policies with L0 tools. All use the same formal L2 Task, resource and effect lifecycle. One-off, continuous, recurrent or conditional work need not be wrapped in Policy or a DSL. Precision alone is not excessive intervention; tool-generated workflow does not grant resources.
- **DR2-P02**: support fixed counts, ratios, predicates, identity/type/capability selectors, exclusions, reserve/shared/recall, scaling, priorities and termination; zero reserve is valid. Specify denominator, unit, scope, observation time, rounding and infeasibility; no mandatory threshold.
- **DR2-P03**: membership, long-term role, active mission, reservation, in-flight consumption, available capacity, native use, recallability and forecast are separate. Multi-use is not concurrent independent missions; no double counting. Actors, consumables, tools, facilities, money and seats differ.
- **DR2-P04**: L2 maintains, matches, reserves, releases, replenishes and recalls within valid policy. Authorized self-service transactions need not repeat cognition/approval; minimum targets do not guarantee physical availability. Unresolvable fixed conflicts are scoped and reported under DIAG-01.
- **DR2-P05**: use existing authoritative ledgers; separate policy evaluation and factual transactions; preserve purchase, production, delivery and current facts; repeated evaluation must not duplicate purchases or revoke unrelated resources. Thresholds, priorities and hysteresis are policy/evidence dependent.

## 5. Candidate L0 development contracts

- **DR2-M01**: register professional functionality via modular extension contracts: namespace, semantic version, dependencies, host/rule applicability, typed inputs/outputs, support and limits. No bus gains organizational authority.
- **DR2-M02**: distinguish recognizers, mechanism descriptions, calculators, advisors, composers, and L4 skill descriptors/native references. Type, unit, subject, time and evidence matter, not labels.
- **DR2-M02a (D07)**: multiple semantic projections and tool methods may describe the same real object: fine-grained in-game damage, range, firing rate, price; richer derived or evidenced classifications; specialized calculation, composition and native capability descriptors. They coexist without a fixed view per layer or unique label. Trace projections to the same object, legal snapshot, rules and declared aggregation/assumptions. Use supported dimensions for relevant questions; expose unknown novel effects and dependencies when they limit conclusions or actual execution. Neither unfamiliar names nor familiar labels determine complete support. Multiple views are not multiple objects or effects.
- **DR2-M03**: discover, validate identities/dependencies/conflicts and expose a consistent registry snapshot with Discover/Query/Compose semantics. Compile/start-time registration is acceptable; no mandatory dynamic ABI. Registration grants neither observation nor control; executable handles use the authorized L4/Host path and caller-owned processes.
- **DR2-M04**: known mechanisms with new objects use data where possible; compose known semantics with conditions/effects/consumption, invalidation, exclusion, timing, capacity and subject binding. Genuinely unknown mechanics need interpretation and potentially execution support. Predicted/observed effect, proposal/permission and maturity are separate.
- **DR2-M05**: verify scope, version, budget, legal observations; return all obtained valid candidates and unexplored/unknown status; stop expired requests. Typed direct hot paths or bounded asynchronous queries are permitted; host never waits for full inference. Version events need not transport every operation.
- **DR2-M06**: stage/validate updates before consistent publication under KNOW-09, avoid mixed semantic versions; recheck stale answers, account for historical/in-flight effects, report isolated failures and dependency gaps.
- **DR2-M07**: add a known-semantics object without changing L1–L4 core logic when the existing contract expresses it; discover and verify actual authorized results. Replace implementations compatibly. New semantics may require explicit adapters; test individual, combined and native behavior, performance and old capabilities.

## 6. Baseline and version boundary

LAYER/KNOW, DEC/RES and TASK/ACTOR/EXEC continue to define logic, ownership and persistent intent. In v2.0 ARCHITECTURE §§1,7, CONTRACTS §6 and INTERACTION §4 directly name L3 intent or L2 direct operation. General fine-grained L1→L4 is an explicit candidate extension for a later frozen version; identify experimental differences and control handoff, rather than claiming it is already specified. AUTH/EFFECT/ASYNC/KNOW-07/08/09/FAIR are not relaxed. L0-SDK and RM-017/018/019 are extended as development guidance, not a frozen API, language, loading scheme, DSL or universal implementation. Migrate by tracing actual paths and preserving known-good behavior, then validating minimal vertical cases before extraction. Formal version freeze awaits protocol review and maintainer decision.

## 7. Closed design directions and open implementation questions

D06–D08 resolve the earlier design-direction questions; the remaining questions concern implementation and empirical validation only.

1. How to assess actual native conflict scopes, ports, shared resources, end signals and safe handoff/recovery.
2. Reuse L2 life cycles for direct Tasks, generated workflows and ongoing policies; conflict/fallback semantics. Authoring format and interface are implementation choices.
3. Traceable multi-resolution semantic projections, unknown effects, cross-host semantic IDs, publication, isolation costs and possible hot loading.
4. Empirical intervention economics and scoped trust; no invented global threshold.

## 8. Evidence and navigation

[Chinese RM-021](../note/SkyLyn-RM-021-五层权责解耦持续委托与干预经济性.md), [RM-022](../note/SkyLyn-RM-022-政策编排与通用资源池.md), [RM-023](../note/SkyLyn-RM-023-L0模块注册能力发现与组合.md) supply detailed research, static observations and 29 native scenario designs (R21-S01–10, R22-S01–08, R23-S01–11; all UNTESTED). [Offline model report](verification/dr002-verification.md), [engineering reference](工程化参考.md) and [development Skill](../../skills/skylyn-development/SKILL.md) distinguish actual model checks, research sources and host acceptance. The Chinese RMs are original working memos with English contract navigation here, not full translations. No third-party source or restricted raw domain evidence is reproduced.

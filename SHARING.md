# SkyLyn cross-project contribution and reuse agreement v1.1
Status: v1.1 (2026-12-23, maintainer-directed consolidation in the umbrella repository; other approved v1.0 collaboration rules retained). This agreement governs cross-project development collaboration only; no change to the v2.0 behavioral specification.
Scope: skylyn, skylyn-vera20k, skylyn-sc2, skylyn-minecraft and subsequently registered implementations. vera20k-autoplay is historical evidence, not a project required to adopt the workflow.

## 1. Principles
Independent implementations, proactive contributions, shared validation, selective reuse, and consolidated knowledge.
MUST/SHOULD in this agreement apply only to the approved development process, not runtime authority, new logical layers, or core conformance. The existing specification prevails. The umbrella repository does not absorb domain implementations, full games or CI; shared research and reference code are not mandatory runtime dependencies. No restored submodules, common language, algorithm, ABI, release cadence or SDK is mandated.
Each project MUST register findings with cross-project value by the relevant feature acceptance/release or research milestone at the latest. Serious shared safety issues, regressions and erroneous conclusions SHOULD be communicated promptly to affected projects. Local development need not wait for universal approval. Pure domain details, routine renames and changes without reuse value need not be registered per commit; uncertain value may be proposed. Restricted material is represented only by permitted summaries and controlled evidence locations.

## 2. Contribution types
| Type | Content | Minimum delivery |
|---|---|---|
| CONTRACT | Reusable interface semantics, identity, authority, lifecycle, evidence | Inputs/outputs, prerequisites, failure semantics, spec references |
| METHOD | Algorithms, data structures, transferable domain-policy ideas | Domain, complexity/budget, counterexamples, validation |
| COMPONENT | Reusable source, libraries, adapters | Pinned version, API, dependencies, license, tests, maintainer |
| VALIDATION | Scenarios, oracles, fixtures, performance methods | Reproducible inputs, predicates, versions, results, limits |
| FINDING | Bugs, regressions, failed experiments, unsupported capabilities | Minimal reproduction, scope, evidence, repair status |
| DESIGN_PROPOSAL | Findings potentially affecting common specifications | Existing clauses, conflict examples, proposed change, compatibility impact |
One primary category suffices; related categories may be recorded. Source code is not the only contribution; negative evidence must be shareable. Experience data does not automatically become another game's facts, rules or authority. Runtime experience, predictions and legal information scope remain governed by L0-SDK.
Distinguish directly reusable code, reimplementable methods, common semantic tests and domain cases for reading only. Do not copy restricted third-party materials, secrets, credentials or unauthorized logs. Unknown licensing permits only a safe summary; source redistribution is blocked until reviewed.

## 3. Authority and locations
- `skylyn`: authoritative specification, project registry, agreement, cross-project design decisions and the sole active [sharing catalog](sharing/README.md). Maintain shared research, Skill, common tools, portable validation and permitted reference material here. Specification changes require separate approval.
- `skylyn-reference`: historical source/archive only; no new parallel registration or synchronization required. Retain contribution identities and evidence; migrate on demand after provenance and license review.
- Implementation repositories: authoritative actual code, builds, native tests, logs and maintenance. Reference a pinned Git commit plus relative path, or immutable archive SHA256; not merely HEAD/default branch.
- Common libraries: maintain in the umbrella repository by default, with actual consumers, ownership, licensing and reproducible validation. Do not create a repository per contribution.
Keep authoritative links and necessary small reproducible attachments, not duplicate repositories. Missing references are BLOCKED, never invented. Authorized reviewers may inspect restricted evidence; record access limitations and never claim independent verification of inaccessible evidence.

## 4. Identity and versions
Use `project:slug@revision`, e.g. `skylyn-reference:regression-governance@1`. Project is registered in PROJECTS or approved as the reference repository; slug is stable lowercase hyphenated text; revision is a positive integer. Each revision is immutable. Link superseding revisions; never overwrite old evidence. Content changes, fixes, changed conditions and withdrawal append revisions; catalog formatting corrections may use a separate maintenance log. A current pointer is optional; consumers pin exact revision and artifact hash/commit. Contribution version is distinct from specification version, package version and acceptance state.
See `CONTRIBUTION-SCHEMA.md`. Record provenance, maintenance responsibility, applicability/exclusions, specification version, dependencies, evidence levels/limits, license/access and consumer records. Copying between repositories never upgrades evidence.

## 5. Status and validation
Publication lifecycle: PROPOSED → AVAILABLE (complete record, ready for evaluation) → DEPRECATED (discouraged for new adoption) / WITHDRAWN (error, safety or licensing). PROPOSED may be withdrawn directly. Append events/new revisions; preserve history. AVAILABLE is not certification of generality or correctness.
Record validation separately per project, pinned revision, environment and semantic scope:
- REFERENCE: literature, abstract models, teaching experiments; not actual host.
- LOCAL: actual applicable source-project execution, with CONFORMANCE coverage.
- TRANSFER: another independent implementation actually validates semantically equivalent scenarios for this contribution.
Each record retains PASS/FAIL/UNTESTED/BLOCKED/N/A, commands/inputs/results and limits. N/A requires justification and is not PASS; FAIL is retained.
COMMON (recommended shared reuse) may be proposed only after actual passing validation from at least two independent implementations in the same declared scope, no unresolved critical counterexample in that scope, and clear licensing/ownership; maintainer review is required. COMMON is not a specification MUST and does not oblige a third project to adopt. Abstract models, translations, or Native/WASM of one implementation are not two independent host implementations. Offline tools/algorithms may be validated in a declared offline domain but do not establish cross-host runtime conformance. Common scope is the supported semantic intersection; two passes cannot erase a third project's failure or inapplicability. Specification amendments require separate approval.

## 6. Consumption
Discover → register → read applicability → adapt or decline locally → validate → report back → jointly maintain if justified.
Consumers MUST record exact contribution revision, adoption mode (dependency/port/reimplementation/tests only), local commit, semantic differences, license and local results when adopting a shared implementation or method. SHOULD consult existing work first, without requiring unsuitable adoption. Record known incompatibilities; no mandatory N/A report for every catalog entry.
Upgrades are explicit dependency changes, never automatic latest synchronization. Defect notices include affected revisions, consequences, minimal reproduction, mitigation and repair. Consumers assess their adoption records and report applicability, upgrades, alternatives or reasons for deferral. Isolate unsafe use where necessary; preserve history and do not modify other repositories without authorization. Origin owns original work, consumers own integration, umbrella maintainers own the catalog and common decisions. Without shared ownership, retain independent copies with fork provenance.

## 7. Common validation and regression prevention
Share semantic scenarios, oracles, evidence formats and comparison methods, not identical win rates, frame times or unit counts. Each host declares capability coverage and legal inputs, and validates its actual adapter. Common safety assertions follow the specification; domain behavior and performance thresholds are frozen locally before evaluation. Protect complete existing behavioral loops during migration using RG dual baselines, fixed inputs, native scenarios, mutation checks and causal localization. Another project's score cannot cancel a failure. Shared test-tool upgrades also need regression checks; preserve original failures.
Do not reuse data across hosts/sessions/rules/authority as current real facts; omniscient test oracles must not feed runtime intelligence.

## 8. Cadence and archiving
At feature acceptance or research milestones, contributors register new/updated reusable findings and negative results, consumers register actual adoption, and maintainers check duplicates, revisions, licenses, scope and notices. Archive catalog snapshots as needed. No empty reports, mandatory synchronized releases or daily reporting.
Preserve immutable research originals, manifests/hashes, indexes, validation logs and untested boundaries. Separate working material from approved specifications. RG is a candidate for AVAILABLE upon approved registration; actual host validation remains absent. Do not rewrite the historical 244 experiences and 824 rerun records or claim a combined rerun of 860 by adding the 36 offline tests.

## 9. v1.1 transition
Register new/revised contributions in umbrella `sharing/`. Old paths in frozen REFERENCE.md and historical records are historical references, not current intake instructions. CAP-001 safe summary is registered; the full RG catalog has not been migrated. Preserve old licenses, identity and evidence status.

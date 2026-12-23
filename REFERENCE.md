# SkyLyn v2.0 — Engineering Reference

> Informative / 非强制工程参考。可采用等价实现。规范性要求以 ARCHITECTURE、CONTRACTS、INVARIANTS、INTERACTION、L0-SDK 为准。本文件不是已实现通用库，伪代码未执行。

## 1. 开发起点与依赖

先了解 Host：实际规则、可见性、功能域及控制入口、事件、命令/效果、时间与资源。映射实际启用路径和状态所有者，再设计实现。不要按五层机械拆文件，也不要将全部策略放在一个 Session。

```text
contracts/          logical IDs, decisions, missions, grants, evidence
interaction/        ports and native adapters (no task planning)
domain-l0/          rules, semantic mechanisms, advisors, tool registry
organization/       L2 ledgers, OA, coordination, recovery
actor/              L3 mission and persistent local intention
execution/          L4 skills, runtime state and effect feedback
runtime/            bounded scheduling, storage, transport
tests/              contract, replay, host, performance
```

模块名及语言自由。核心面向接口；装配时绑定 Native/WASM/合法其他适配。每个角色消费 L0 的工具；不要让 L2 和 L3 各自重复实现某类物品的机制判断。L0 不持有实际任务；Runtime 不成为第六智能层。

## 2. 参考类型与所有者

| 类型 | 所有者/语义 |
|---|---|
| Grant | Player/Host 授权边界；各层不能扩张 |
| RevisionToken | 会话、主体代次、授权、决策、任务及意图等关联 |
| Evidence | 合法观察、来源、时间、版本及不确定性 |
| Decision/Policy | L1 选择目的/条件/固定项/委托；L2 持久化 |
| Task | L2 组织承诺、资源、依赖、部分成果、状态、验收 |
| Mission | L2 分派给一个 Actor 的活动任务；L3 持续执行 |
| Intent | L3 局部意图、固定操作约束、风险与验收 |
| ExecutionInstance | L4 技能过程、临时操作、实际效果 |
| Queue | 待处理消息/工作，不拥有目标、资源或授权 |
| OA | L2 正式组织认知、时间、历史及预测引用 |
| Collaboration | L2 成员分派、所需效果、终止与后备 |
| Diagnostic | 事实、级别、作用域、需有权者解决的问题 |

```python
Choice = Fixed(value) | Delegated(eligible, policy) | NotApplicable

Decision:
    id, revision
    purpose, acceptance
    parameters: Choice[]
    priority, grant_ref
    risk_policy, resource_budget
    trigger?, termination?, fallback?
Task:
    id, decision_ref, status
    progress, verified_effects
    allocations, dependencies, mission_refs
    pending_effects, settlement_state, history
Mission:
    id, task_ref, actor_identity, revision
    goal, fixed_constraints, delegated_choices
    permitted_effects, prohibited_effects
    risk_envelope, acceptance, fallback, grant_ref
Intent:
    id, mission_ref, persistent_goal
    method_constraints, risk_state
    acceptance, revision
```

没有关键字段不是默认授权。允许单一任务包含多个相关局部意图或并行操作；不允许并存独立活动任务。每次切换重新核对身份和当前权限。状态机、行为树、规划器、规则网络或模型均可。

## 3. 消息与状态边界

| 消息 | 方向 / 内容 |
|---|---|
| SubmitDecision / Revise / Cancel | L1→L2；有效决定及修订 |
| DecisionReceipt / TaskSummary | L2→L1；接单、实际进展、待决定事项 |
| AssignMission / Amend / Revoke | L2→L3；任务、约束、授权及后备 |
| ObservationReport / Progress | L3/L4→L2；合法观察与效果 |
| QueryOrganization / View | 授权查询 OA，不获得写入/控制权 |
| AuthorizedCorrection | L1→L2；事实纠正/政策修订分开 |
| AssistanceRequest / ExceptionReport | L3→L2；阻塞、证据、需要的效果或选择 |
| DecisionRequired | L2→L1；超出委托的明确问题 |
| ExecuteIntent / ExecutionReport | L3↔L4；持续意图、实际执行反馈 |
| DirectOperation | L2→L4；无需个体规划的固定操作 |
| CapabilityQuery / Advice | 各层↔L0；知识、候选与期限 |
| NativeCommand / Effect | 执行边界↔Host；当前准入与真实效果 |

消息传递允许异步，修订和授权有明确身份，重复投递不重复承诺。背压优先保护控制修订及真实效果，禁止高层等待阻塞 Host。对非幂等原生动作结果不明先核对，不盲目重试。L2 正式记录只由授权管理接口更新；局部状态和高频临时通知不必全量写入 OA。

## 4. 组织与个体运行

```python
def l2_step(view):
    reconcile_legal_events_and_effects(view)
    update_owned_commitments_and_OA()
    evaluate_valid_L1_policies()
    findings = L0.analyze_related_task_effects_and_resources(view)
    coordinate_within_delegation(findings)
    plan_handoffs_and_assistance()
    report_unresolved_choices_with_severity()
    assign_eligible_baseline_or_guard()

def l3_step(mission, view):
    validate_mission_and_scope(mission)
    if mission.ended:
        report_and_enter_valid_fallback()
        return
    options = L0.analyze_local_conditions(mission, view)
    choose_valid_local_intent_or_report(options)
    # If awaiting a decision, continue remaining valid work.
    execute_current_intent()

def l4_step(intent, view):
    select_supported_mechanism_combination(intent, view)
    submit_through_current_host_gate()
    report_observed_effect_or_blocker()
```

这是责任分割示意，不要求每层逐 tick 全量遍历。L0 提供候选及预算；调用者采纳。L2 使用相关性索引、后备池与原子短分派避免全局两两扫描；没有资源冲突则不加虚构锁。L3 不管理其他成员的死亡和替补。L4 的规避不替代持续意图。

## 5. 典型场景

### 5.1 开放/固定采矿与农业

宽泛使命可委托选择合法位置、工具、路线及准备条件。固定 P/A/B 的任务不得擅改位置、工具或作物；显式禁止战斗时，即使自卫有收益也不得新增攻击。许可的生存、进食、恢复、火把、运输等服务当前使命；新战略或跨任务帮助由上层决定。

```yaml
mission:
  goal: deliver_approved_ore
  quantity: 16
  location: {selection: Delegated, eligible: known_authorized_sites}
  tool: {selection: Delegated, eligible: compatible_tools}
  prohibited_effects: [combat_if_explicitly_forbidden]
  acceptance: verified_delivery
  fallback: approved_baseline_or_guard
```

实际禁止字段应由真实委托给定，示例不表示所有采矿自动禁战或自动授予战斗权。

### 5.2 共享工作台/矿区与补给

L2 以 OA 管理已知矿区、实际库存、设施容量与预约。L3 查询其他 Actor 的合法探索记录，不需逐次请示；记录过时可自行验证。公共工具缺失由 L3 处理自身获准前置，组织补充需求由 L2 编排。多个任务共享同一工作台，按实际容量使用；后来者准备材料而非罚站。L0 提供冲突、成本、条件和可共享效果。一个消耗资源不算两次交付。

### 5.3 L4 复合到达与射击

`ReachPosition` 可含走、跳、合法垫脚、必要准备、重新规划及实际到达证据；L0 提供机制及组合，L4 执行，超出当前意图的资源需求由 L3/L2 处理。射击只固定目标时 L4 可选择合法站位；若显式要求射击时不能移动，则尊重互斥条件。宿主自带寻路可复用，不强制重复实现。

### 5.4 多人载具与任务切换

实际独立控制入口决定 Actor 身份；L0 以共同合法上下文提供妥协及完整候选，L2 提前安排席位和优先级。任务切换前比较剩余成本与后果；L3 发现疏忽再次报告，在有效原使命内继续。玩家撤权立即停止旧授权新命令。已完成任务进入已授权默认发展或警戒；无合法可行工作时明确待命。搭载保留存根，不虚构乘员开火/脱离入口。

### 5.5 矛盾政策与重启

L1 下达互斥政策且无已授权解决办法时，L2 报 FATAL 并记录涉及条件和需决定事项；暂停受影响工作，其他继续。不能将玩家水平低当作扩权依据。重启加载持久记录、重新合法观察 Host、核对会话及当前授权，结算未确认效果，重建有效工作；保留 Task 存根直至显式移除。外部工具 panic 局部隔离，错误不可伪报成功。

### 5.6 接口迁移与非对称条件

同一核心使用原生和 WASM 适配器，比较接口、回放、实机、成本。缺失操作降级或拒绝；不绕过宿主限制。标准模式合法玩家视角/资源；宿主已授权额外产出由 L0 识别，L2 计划，L4 执行实际原生能力，不在智能里复制资源。

更详细场景见 [RM-004](docs/research/RESEARCH-INDEX.md)、RM-005–011 和 CONFORMANCE。历史伪代码若与 v2.0 规范冲突，以 v2.0 为准。

## 6. 工程验收与抽离路线

1. 记录现有代码真实入口、拥有状态、Host 权限及接口差额；固定可复现基线。
2. 优先验证授权、实际效果、Task 身份及单一活动任务。现有可用能力不要全面重写。
3. 通过 Minecraft 基础发展/工具设施/探索、VERA20K 选择性托管/生产战斗、SC2 独立实现进行纵向验证。
4. 验证 L0 注册、共同妥协、完整候选及两种期限，避免高层专项分支。用状态枚举、属性测试、故障注入和真实宿主测试。
5. 对不同复杂度及实际预算比较有效成果时间、质量和成本。独立项目记录 commit、规则、seed、配置及原始证据。
6. 从多个实际项目提取可验证公共契约、Core、L0 SDK、Interaction、Runtime、Testing；回归并反哺各项目。不要求立即建六个仓库或强制共享同一语言。

## 7. 开发 Agent 交付模板

```yaml
spec_version: "2.0"
project_commit: TBD
host_rules_and_permissions: TBD
role_state_ownership_and_write_paths: {}
interaction_ports_and_capability_gaps: {}
decision_task_mission_intent_mapping: {}
baseline_policy_and_fallback: TBD
diagnostic_and_recovery: TBD
l0_registry_and_query_deadlines: TBD
fairness_profile: TBD
invariant_tests: []
host_scenarios_and_evidence: []
performance_and_regressions: []
open_engineering_choices: []
status: UNTESTED
```

规范是统一语义，不是性能保证；在真实运行路径证明，不能仅凭命名、文件数量、mock 或历史 AutoPlay 成绩认证。

## 8. 跨项目成果共享入口

已批准的 [SHARING.zh.md](SHARING.zh.md) / [SHARING.md](SHARING.md) 定义贡献、验证、采用与反馈流程；统一成果目录在本地 `../skylyn-reference/sharing/`（参考库暂无公开远端）。共享成果不自动成为本文件或其他冻结规范的 MUST，也不强制各实现采用相同代码。

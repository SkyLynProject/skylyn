# SkyLyn RM-004：工程参考架构与场景化实现

> **后续阅读导航（2026-12-24，不改历史正文）**：本备忘录原撰写时的 Q46 或 Q46–Q53 待确认措辞已由 [RM-011 / Q46–Q63](../research/RESEARCH-INDEX.md) 与 v2.0 回答；如遇“尚未获得答复”，查阅 [决策索引](../../skills/skylyn-development/references/DECISION-INDEX.md) 的最新语义与限定。不将历史未答状态重新列为待决。

> **版本说明（2026-12-20）**：本备忘录为 v2.0 形成之前的研究记录，保留原设计语境。现行权责以 [v2.0](../../ARCHITECTURE.md) 与 [最终答复 RM-011](../note/SkyLyn-RM-011-公平性能力优势与最终设计澄清.md) 为准；历史待决事项不再视为现行未决。原 v1.0 规范见 [归档](../archive/v1.0/README.md)。

*Engineering Reference Architecture and Scenario-Based Implementation Guide*

- 日期：2026-12-20
- 状态：工程参考备忘录 / Informative reference design（设计者审阅稿）
- 基线：SkyLyn v1.0；主仓库快照 `6826c1399f86f404a66e9e4fb5fd45be7dfac38b`
- 前置：[RM-003 玩法驱动的组织智能](SkyLyn-RM-003-玩法驱动的组织智能与持续认知.md)
- 用途：新项目设计、既有实现重构、MOD 接入设计、Agent 开发交接和代码审查。
- 所有代码为语言无关的 Python/类型化伪代码，未编译、未运行；字段、接口名、队列、状态枚举及算法均为参考，不是冻结 ABI。

## 0. 如何使用本文

先读主仓库根目录 `ARCHITECTURE.md`、`CONTRACTS.md`、`INVARIANTS.md`、`CONFORMANCE.md`，再读 RM-001–003。实现 Agent 应把本文场景转化为本宿主的实际接口与测试，而不是复制伪代码后宣称符合规范。

本文中「必须」若指既有强制要求，将关联原不变量编号；建议结构不是新增 MUST。发生冲突时冻结规范优先，设计者另行批准变更。不要修改来源哈希，不要将 UNTESTED 写为 PASS，不要用新增功能或胜率抵消越权。

本文约定三个逻辑工作对象：

- **Task**：L2 管理的组织承诺，关联 L1 的 Decision，可能涉及多人、多阶段及长期资源。
- **Mission**：L2 下派给单个 Actor 的活动任务契约及其身份；L3 持续拥有该使命内的局部意图。对应 v1.0 的活动任务语义，不增加另一份独立活动任务。
- **Queue**：消息运输或待处理工作的容器；不拥有任务目的、资源或授权。等待队列中的条目不等于活动使命。

术语可映射到现有项目的 `Task`、`Mission`、`Commitment` 等，不要求改名。队伍共同目标不是让每个 Actor 同时接受两份独立使命。无需 L3 局部规划的操作仍允许 L2 直接委托 L4（LAYER-02）。

## 1. 开始实现前：理解宿主，而不是先设计一个大 Controller

### 1.1 宿主机制调查表

每个项目应建立版本化机制目录，至少能回答下列问题。无法确认的项目明确标为未知。

| 调查项 | Minecraft 示例 | RTS 示例 |
|---|---|---|
| 规则来源与覆盖顺序 | 配方、数据包、MOD、运行时事件 | rules、单位/科技配置、地图规则 |
| 实体/对象身份 | 实体 UUID、维度、方块位置、容器身份 | 单位 ID、归属、转换身份 |
| 状态与时间 | 作物状态、原生 Tick、熔炼进度 | 生产进度、冷却、模拟帧 |
| 能力和条件 | 工具适用性、材料、站立点 | 移动类型、攻击范围、科技 |
| 组合及互斥 | 施法与移动、垫脚与回收 | 运输与搭载、移动冻结 |
| 信息来源及合法性 | 可见范围、容器访问、服务器保护 | 战争迷雾、阵营、托管域 |
| 原生动作和准入 | 允许的世界线程、事件拒绝、保护 | 命令边界、同步提交方式 |
| 效果和因果 | 实际方块变化、物品转移 | 生产、占领、对象转换 |
| 取消与在途效果 | 合成、投掷、熔炼、外部干预 | 已准入生产/攻击的后续效果 |
| 共享容量 | 工作台、熔炉、仓库、通道 | 生产槽、资金、单位、运输容量 |

不要以原版攻略代替实际规则。先用小型宿主测试确认动作语义，再设计 L0 描述及 L4 技能。未知能力允许保守降级，但不能将未经验证的机制强行当成已知机制。

### 1.2 推荐组件边界

```text
host_adapter/
    observations, command_gate, native_actions, clock
contracts/
    ids, decisions, tasks, missions, intents, evidence, messages
l0/
    rule_catalog, capability_registry, advisors, solver, tool_factories
l1/
    decision_provider, strategy_policy
l2/
    organization_store, intelligence, commitments, reservations, coordinator
l3/
    actor_runtime, mission_context, local_planner
l4/
    execution_runtime, skill_instances
runtime/
    mailboxes, scheduler, budgets, event_dispatch
tests/
    contract_scenarios, host_scenarios, comparative_benchmarks
```

这是依赖与职责示意，不是要求五个目录或五个进程。大型实现可在各职责内部再分组件，小型实现可共址；判断标准是状态写入权、输入输出和生命周期是否清楚。

`runtime` 可以依次推进各职责，但不能拥有策略选择、公共账本、个体计划、技能实例和所有专项玩法。不要将一个 `SettlementSession` 的可变字段移到另一个 `Context` 后让所有层直接操作。

## 2. 状态所有权与逻辑权限

| 状态 | 逻辑管理者 | 合法修改入口 | 其他职责访问 |
|---|---|---|---|
| 规则、能力、顾问知识 | L0 / 注册管理 | 规则载入、受控注册、版本更新 | 授权查询 |
| 决策、固定参数、战略优先级 | L1 / 玩家 | 版本化决策、撤销、修订 | 有效决策视图 |
| 组织任务、成员、需求、预测 | L2 | 决策接收、协调、事实调和 | OA 查询、反馈 |
| 正式共享情报 | L2；L1 有上级修正权 | 观察调和、L1 授权修正 | 授权视图；L3/L4 只能反馈 |
| 排他资源、设施、预约、交付 | L2 | 预约事务、释放、观察记账 | 查询、申请、报告 |
| 个体活动使命内的局部计划 | L3 | 使命绑定、局部重规划、结果处理 | 摘要与必要回报 |
| 实际技能执行实例 | L4 | 启动、推进、中断、终止 | 状态、效果、阻塞 |
| 实际世界与有效原生准入 | Host / 玩家 | 原生规则及权限边界 | 合法感知和操作 |

状态的逻辑所有权不等于必须独占物理内存。允许数据库、共享快照、同进程服务、分区账本和事件流；不能把共享内存误认为各职责有共同写权限。

信息访问权与资源使用权分开。一个矿工看得到仓库，不等于能任意领取；可以报告库存为空，不等于可以自行改写组织库存数字。L1 可以提交授权修正，L2 负责持久化、追溯及冲突处理，Host 仍是世界事实权威。

## 3. 核心数据模型：身份、版本、Task、Mission、Intent

### 3.1 基本类型

```python
type Id = StableOpaqueId
type Tick = HostTime
type Revision = MonotonicVersion
type Duration = HostOrMonotonicDuration
type Predicate = TypedCondition  # no arbitrary untrusted executable code

Choice[T] =
    Fixed(value: T)
  | Delegated(eligible: Predicate, policy: SelectionPolicy)
  | NotApplicable

SelectionPolicy = ANY_ELIGIBLE | MIN_COST | RANDOM | CUSTOM_KNOWN
# ANY_ELIGIBLE does not imply random.
# Absent decision-critical field is not Delegated.

Grant:
    principal
    authority_epoch
    allowed_observations
    allowed_actions
    allowed_entities
    allowed_regions
    resource_scope
    expiry
    explicit_denials

Evidence:
    evidence_id
    host_id, rules_version
    observed_at: Tick
    received_at
    source, observation_scope
    subject_id, subject_generation
    observed_value
    certainty, confirmation_kind
    causal_operation_id?  # may be unknown

RevisionToken:
    authority_epoch
    rules_version
    decision_id, decision_revision
    task_id, task_revision
    mission_id?, mission_revision?
    actor_id?, actor_generation?
    intent_id?, intent_revision?
    relevant_resource_versions
```

`RevisionToken` 是参考信息集合，不要求所有场景都携带每个字段；纯规则查询不需要任务 ID，L2 直接委托 L4 不必虚构 Mission。代次用来区分重生、重新接管、重新分派和旧执行实例。

### 3.2 Decision（L1 → L2）

```python
Decision:
    id, revision, issuer
    desired_effect: Predicate
    goal_scope
    selected_approach
    accepted_alternatives
    parameters: Map[Name, Choice]
    priority
    authority: Grant
    resource_limits
    risk_policy, deadline?
    acceptance: Predicate
    partial_completion_policy
    resume_policy
```

L1 应尽量提供明确战略方向及可观察验收条件；仅有目标词但缺少关键选择权时，L2 返回 `NEEDS_DECISION`，不代替 L1 选择。若采用长期粮食储备政策，应定义维护阈值、周期/持续方式和撤销条件，不用一次性动作的成功标记替代长期承诺。

### 3.3 Task（L2 持久承诺）

```python
Task:
    id, revision
    source_decision_id, source_decision_revision
    expected_effect, acceptance
    fixed_constraints
    delegated_choices
    effective_grant
    parent_task_id?
    dependency_ids
    assigned_mission_ids
    reservations
    state  # QUEUED / RUNNING / PAUSED / COMPLETED / CANCELLED
    progress  # distinguish accumulated and current quantities
    verified_evidence_ids
    blocker_ids
    resume_policy
    created_at, updated_at
```

Task 具有组织身份，不随着重新计划、一次动作失败、成员更替或冷却结束而消失。相同决策身份与修订的重复投递幂等；内容相同但身份独立的两条订单是不同承诺。Task 可链接子 Task、共享前置任务，但不得自己成为新的战略决策者。

### 3.4 Mission（L2 → L3）

```python
Mission:
    id, revision
    task_id, task_revision
    actor_id, actor_generation
    team_id?, known_teammates
    purpose
    acceptance
    fixed_parameters: Map
    delegated_parameters: Map[Name, Choice]
    allowed_methods, prohibited_effects
    grant: Grant
    reservations, resource_budget
    risk_policy, deadline?
    permitted_interruptions
    resume_policy
    progress_baseline
```

每个受托且承担 L3 自治的 Actor 只能绑定一个有效活动 Mission（ACTOR-02）。其内部可有许多局部条件、依赖步骤及执行实例，它们不是第二个独立活动任务。待分派、暂停及历史 Mission 可留档；不得同时有效控制同一 Actor。完成或无专门 Mission 时，以能力适配的标准警戒接替；未授权 Actor 不自动获得警戒控制。

### 3.5 L3 局部状态与 L4 执行请求

```python
ActorContext:                 # L3-owned
    active_mission
    local_observations
    unresolved_conditions
    local_plan
    current_intent
    current_execution_id
    failed_attempts, blockers
    pending_requests

Intent:
    id, revision
    mission_id, mission_revision
    desired_local_effect
    target, constraints
    risk_policy
    effective_grant
    completion_predicate
    action_budget
    token: RevisionToken

ExecutionInstance:            # L4-owned
    id
    request: IntentOrDirectL2Operation
    skill_id, skill_version
    internal_tool_state
    current_phase
    observed_effects
    pending_native_operations
    status
```

L3 持续维护「要完成什么」；L4 持续维护「当前怎样执行」。L0 工具可以保存搜索前沿、状态机和内部操作进度，但其实际执行实例生命周期归调用职责。L4 的规避、移动分段或冷却不能销毁 L3 意图。

## 4. 消息协议与 Queue

### 4.1 消息结构

```python
Envelope[T]:
    message_id
    kind
    producer, recipient_or_topic
    correlation_id
    causation_id?
    sent_at, observed_at?
    token: RevisionToken?
    observation_scope?
    schema_version
    payload: T
```

推荐支持以下逻辑交互；实现可以用函数调用、事件总线、mailbox、网络 RPC 或同进程队列，不要求都经过消息中间件。

| 消息 | 发送 → 接收 | 主要语义 |
|---|---|---|
| SubmitDecision / Revise / Cancel | L1 → L2 | 明确委托及修订 |
| DecisionReceipt / TaskSummary | L2 → L1 | 接受、拒绝、进度、阻塞、待决 |
| AssignMission / Amend / Revoke | L2 → L3 | 有效分派与变更 |
| MissionReceipt / Progress | L3 → L2 | 接单与任务状态 |
| QueryOrganization / View | L1/L3/L4 ↔ L2 | 合法 OA 查询，可通过受控快照 |
| ObservationReport | Host/L4/L3 → L2 | 新事实或判断，不直接改写正式记录 |
| AuthorizedCorrection | L1 → L2 | 上级修正，保留依据 |
| AssistanceRequest / ClaimRequest | L3 → L2 | 请求资源、协调或认领 |
| DecisionRequired | L2 → L1 | 超出当前委托、战略冲突或权限改变 |
| ExecuteIntent / Stop | L3 → L4 | 局部意图及取消 |
| DirectOperation | L2 → L4 | 无需 L3 的获准原生操作 |
| ExecutionReport | L4 → L3/L2 | 进度、受阻、准入、效果、失败 |
| CapabilityQuery / Advice | 任意获准层 ↔ L0 | 知识、估算、候选、搜索 |
| NativeCommand / Effect | L4/执行边界 ↔ Host | 提案、准入与真实效果 |

事实流不必逐级转发。比如 L4 的入库事件可同时让 L3 更新局部进度、让 L2 调和库存；两个接收者不能把同一原生效果记为两份产出。决策权与任务委托仍需按职责层传递。

### 4.2 Queue 不是 Task

```python
WorkItem:
    id, kind
    owner              # responsible component or actor
    correlation_id
    token
    priority
    enqueued_at
    deadline?
    estimated_cost?
    payload

Queue:
    enqueue(item) -> ACCEPTED | BACKPRESSURE | REJECTED
    poll_ready(budget) -> finite_batch
    acknowledge(item_id, outcome)
```

建议分别表达控制消息、事实/效果、L2 协调工作、L3 求解、L4 执行及低优先顾问工作。可以共用物理队列，但要防止长耗时分析阻塞撤权、效果或高频执行。

- 对于同一对象的可替换位置快照，可以在合法范围内合并中间版本。
- 不得随意丢弃撤权、任务修订、真实库存扣减或验收事件；必要时采用可靠记录、重放与对账。
- ACK 仅表示消息处理，不代表任务完成。
- 至少一次投递时按身份与因果做幂等处理；对非幂等原生动作，超时后先检查宿主效果，不盲目重发。
- 队列满时采用有界背压、分片、延后低优先查询或取消失效计算；不能要求 Host 阻塞等待高层推理。
- 调度需监控最久等待、饥饿、过期率和实际预算开销，而非只限制每 Tick 函数调用次数。

### 4.3 Task 与 Mission 生命周期

```text
Task:
 QUEUED → RUNNING → COMPLETED (verified acceptance)
    │         │
    └────→ PAUSED ← attempt failure / blockage
              └→ RUNNING (valid explicit resume policy)
 QUEUED/RUNNING/PAUSED → CANCELLED (authorized cancellation)

Mission:
 assigned → accepted → active → reported_finished
                          │
                          ├→ blocked / paused
                          ├→ replaced / revoked
                          └→ interrupted execution (same active mission)
```

Mission 的单次尝试失败不自动取消 Task。L2 验收并管理组织承诺；L3 反馈完成证据；L4 不因命令已提交宣告使命成功。暂停不清空已得成果；释放资源与恢复策略由 L2 按有效约束管理。未明确允许恢复时，保持暂停并报告（CONTRACTS §4.2）。

## 5. 权限颗粒度：同一种契约表达开放任务和精确任务

### 5.1 权限合成

```python
def effective_scope(player_grant, decision, task, mission, native_context):
    # Never expands authority down the chain.
    return intersect(
        player_grant.current_scope,
        decision.effective_scope,
        task.effective_scope,
        mission.grant,
        native_context.applicable_scope
    )

def admit_candidate(candidate, mission, current_view):
    if not satisfies_fixed(candidate, mission.fixed_parameters):
        return DENIED_FIXED_CONSTRAINT
    if not serves(candidate.effects, mission.purpose):
        return OUTSIDE_MISSION
    if conflicts(candidate.effects, mission.prohibited_effects):
        return DENIED_EFFECT
    if not within_grant(candidate, current_view.effective_scope):
        return MISSING_AUTHORITY
    if not within_allocated_budget(candidate, mission):
        return NEEDS_RESOURCE
    return L0.check_mechanism(candidate, current_view)
```

这不是动作名称的简单白名单。任务内前置行为应有因果联系，并符合固定约束、授权、资源、风险、地域、时间及规则。候选本身可能合法但尚未可用；不允许用高评分覆盖硬约束。工具调用时再验证具体参数和实际受影响对象。L2 不能授予自己未被委托的权力。

### 5.2 场景 A：「种田」——宽泛但有边界

假设 L1 已批准在基地授权区域建立并维护粮食供应，选定农业路径，允许 L2 调配设施与人员。以下是 L2 给 Actor 的示意 Mission，不是对「种田」三个字的无限授权。

```yaml
mission_id: M-FARM-01
task_id: T-FOOD-01
purpose: establish_and_maintain_crop_supply
acceptance:
  mode: bounded_cycle
  effect: deposit_16_approved_crop_items
  recipient: assigned_food_storage
fixed:
  region: base_farming_zone
delegated:
  plot: {selection: eligible_authorized_plot}
  crop: {selection: allowed_food_crop}
  tool: {selection: valid_authorized_tool}
  route: {selection: eligible_route}
authority:
  observations: [shared_resource_intelligence, facility_availability, food_demands]
  actions: [move, prepare_soil, plant, harvest, authorized_deposit]
  prerequisites: [obtain_tool_within_budget, obtain_seed_within_budget]
  resources: assigned_or_explicitly_permitted
risk_policy: avoid_unnecessary_damage
```

L3 可以选地点、作物、工具、路线和合规前置方案；可查询 OA 获取已登记农田、种子、仓储及需求。若新作物被 L0 解释为合格候选，且符合允许的作物集合与已有权限，原有 L3 规划可使用它。不需要上层分别编写每种作物的流程。

若无任何合格地点，L3 报告阻塞，L2 可在委托内分配新地点；改变地域限制、战略方向或新授权则需要上级决策。

### 5.3 场景 B：「在 X,Y，用 A 工具种 B 作物」

Minecraft 坐标应包含维度及必要高度；这里 X,Y,Z 仅示意。

```yaml
mission_id: M-FARM-02
task_id: T-FOOD-02
purpose: plant_crop
acceptance: crop_B_confirmed_planted_at_P
fixed:
  plot: {dimension: overworld, x: X, y: Y, z: Z}
  tool: A
  crop: B
delegated:
  route: {selection: eligible_route}
  method_details: {selection: compatible_with_fixed_parameters}
authority:
  actions: [move, prepare_soil_with_A, plant_B, authorized_prerequisites]
  resources: assigned_or_explicitly_permitted
```

工具 A 丢失时，L3 可以取得 A（如果前置资源和方法已经授权），但不能擅自换成效率更高的工具 C。B 无库存时不能种其他作物。位置被保护或不可达时，报告而非换地点。若 A 只是建议而非固定约束，应在上游明确标成 Delegated + preference，而非 Fixed。

两个场景使用同一个 Mission 类型、同一个条件求解接口和同一 L4 能力体系，不分别构造 `FarmingAI` 和 `ExactFarmingAI`。

### 5.4 场景 C：「挖矿」与「挖矿时不允许战斗」

```yaml
# General mining — permissions must still be explicitly inherited/granted
mission_id: M-MINE-01
purpose: deliver_16_approved_ore
delegated:
  site: {selection: eligible_mining_site}
  tool: {selection: eligible_tool}
risk_policy: cautious
allowed_methods: [approved_mining, travel, tool_preparation]
combat_policy: defensive_only_if_effectively_authorized
```

```yaml
# Same goal; narrower action authority
mission_id: M-MINE-02
purpose: deliver_16_approved_ore
delegated:
  site: {selection: eligible_mining_site}
  tool: {selection: eligible_tool}
risk_policy: avoid_conflict
prohibited_effects: [initiate_attack, retaliatory_attack]
allowed_interruptions: [authorized_evade, authorized_retreat, report, wait]
combat_policy: prohibited
```

`combat_policy` 示例不是隐含授权；若未定义战斗权限，检查上游 Grant，未知时不自动开启。禁止战斗约束优先于局部行动评分、武器可用性、默认警戒或通用紧急选择器。

| 突发事件 | 一般挖矿（自卫明确获准时） | 禁止战斗的挖矿 |
|---|---|---|
| 遭遇敌对生物 | 允许局部自卫或避险，保留采矿使命 | 不攻击；获准则避险、换合法路线或撤离 |
| 没有安全通路 | 报告阻塞或请求协助 | 同样报告，不以「必须完成任务」为由开战 |
| 需要其他 Actor 清障 | 向 L2 申请 | 向 L2 申请；其他 Actor 仍需自己的权限和任务 |
| L2 无可分配资源 | L2 报告 L1 | L2 报告 L1；不能擅自撤销禁战 |
| L1 批准修改约束 | L2 版本化更新、L3/L4 重新核对 | 仅在有效新授权下执行 |

若宿主自动反击无法禁用，L0/Host 应说明机制，L2/L3 报告该契约不可保证；不得声称已遵守禁战。该场景检验的是约束传播与效果判定，不能只过滤 `attack` 这一命令名。

## 6. L0 API / lib 化：先能力语义，后对象特例

### 6.1 公开注册接口

推荐将机制知识和工具描述统一成可发现的注册项，供硬编码算法、LLM、外部 MOD 和其他获准调用者使用。公开 API 可以按宿主语言实现；跨语言协议、二进制 ABI、包分发及授权模型仍待项目决定。

```python
CapabilityDescriptor:
    id: NamespacedId
    semantic_version
    rules_version_range
    semantic_kind
    applicable_subjects: Predicate
    typed_parameters
    required_conditions
    sustained_conditions
    expected_effects
    completion_evidence_schema
    resource_costs, time_cost, side_effects
    composition_rules
    support_level, unknown_interactions
    evidence_source
    interfaces: List[InterfaceDescriptor]

InterfaceDescriptor:
    name
    use_kind: DESCRIBE | ADVISE | SOLVE | TOOL_FACTORY
    intended_roles: Set[L1, L2, L3, L4, EXTERNAL]
    input_schema, output_schema
    required_observation_scope
    required_action_scope?  # relevant for actual execution tools
    budget_class
    implementation_ref

Registration:
    provider_id
    provider_version
    descriptor
    rule_interpreter?
    advisor?
    tool_factory?
    native_adapter_ref?
```

注册允许声明同一能力面向多个职责的接口。`intended_roles` 是适用角色和接口约束，不授予任何玩家权限；L0 的知识在 v1.0 下仍可供任意职责直接查询。比如 L1 可查看施法技能的说明，L3 可计算局部候选，只有合法执行职责才能使用实际动作入口。必要时允许同一分析接口服务 L1 和 L3，不复制算法。

注册表不持有 L2 账本写权限，不管理所有 Actor 的过程，也不向 MOD 暴露全知 Host 引用。工具实例中算法状态与实际生命周期责任分离。外部插件应经过加载信任、模式校验、版本协商和错误隔离；描述本身不能当作授权凭证。

```python
class CapabilityRegistry:
    def register(provider, registration):
        validate_namespace_and_schema(registration)
        validate_compatibility_and_provenance(registration)
        validate_supported_semantic_kinds(registration)
        publish_new_immutable_catalog_revision(registration)

    def describe(query, access_context):
        return authorized_descriptions(query, access_context)

    def discover(subject, desired_effect, snapshot, access_context):
        candidates = index.match(subject, desired_effect)
        return evaluate_known_eligibility(candidates, snapshot, access_context)

    def analyze(query, snapshot, budget):
        return bounded_query_result(query, snapshot, budget)

    def create_tool(capability_id, params, execution_context):
        return scoped_tool_instance(capability_id, params, execution_context)
```

`create_tool` 产生可供负责执行的 L4 持有的工具实例；即便工具实现来自 L0 库，也必须经当前 L4/Host 统一准入提交动作。L2 直接操作仍走该执行边界。不要提供任意插件自行绕过准入的 `raw_world.execute()`。

### 6.2 能力与职责的典型接口

| L0 注册的接口 | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| 机制说明、能力发现、条件效果 | 目标认知 | 组织需求 | 局部候选 | 操作条件 |
| 收益、成本、战术估计 | 选择战略 | 估计编排 | 比较方法 | 估计执行代价 |
| 依赖与配方求解 | 评估方向 | 共享前置条件 | 个体准备 | 操作前置核对 |
| 可达性与路线分析 | 估计机会 | 运输规划 | 局部目的 | 路径执行 |
| 技能组合及互斥 | 理解限制 | 估计容量 | 选择局部意图 | 选择时序与操作 |
| 有状态执行工具工厂 | 可查询说明 | 可直接委托 L4 | 提出执行意图 | 实例化、推进 |

这张表定义典型消费方式，不是物理隔离成四个 L0 子层，也不是限制其他层查询合法知识。L0 计算结果可能包括合法、不可行、未授权、信息不足、超预算、未知机制、过期等多个原因（KNOW-04）；不把搜索未完成写成不存在路径。

### 6.3 接入一个假想 MOD 能力

假设 MOD 增加火焰魔法书，支持结构化远程攻击，使用已有宿主适配器 `cast_spell`。数值由真实规则载入，下方不假设任何实际 MOD。

```yaml
id: example_mod:flame_spell
semantic_kind: ranged_damage
subject: actor_with_equipped_spellbook
parameters: {target: authorized_target}
conditions: [equipped, sufficient_mana, cooldown_ready, valid_target]
costs: [{resource: mana, amount: rule_defined}]
effects: [{kind: damage, type: fire, amount: rule_defined}]
composition:
  casting:
    movement: mutually_exclusive
  aiming: required
  interruption: native_rule_defined
support:
  semantic: understood
  native_adapter: cast_spell
interfaces:
  - {name: describe, kind: DESCRIBE, roles: [L1,L2,L3,L4]}
  - {name: estimate, kind: ADVISE, roles: [L1,L2,L3,L4]}
  - {name: solve_usage, kind: SOLVE, roles: [L3,L4]}
  - {name: create_cast_tool, kind: TOOL_FACTORY, roles: [L4]}
```

扩展过程：

1. L0 校验并注册能力及其互斥、资源消耗和证据。
2. L1 可发现新候选用途，但无需必须采用。
3. L2 若已能管理通用魔力资源/补给/任务，按原契约协调；不自动推定团队拥有魔法书。
4. L3 的获准攻击任务按效果发现 `ranged_damage`，比较已知候选。禁战任务不能使用。
5. L4 按组合规则暂停移动并施法，仅在意图允许时；否则使用可兼容方式或报告。实际效果由 Host 观察。
6. 若 `cast_spell` 已支持，可能只需 L0 注册；若原生动作是全新接口，需要新增受控适配器及必要的 L4 工具实现。
7. 若存在无法表达的持续控制、资源或组合语义，扩展相关通用契约，不把缺失部分塞进 L0 来声称只改一个层。

未知特殊效果不自动使用；仍可使用经证实且不会被该效果干扰的基础能力。规则版本或 MOD 卸载时使相关缓存和执行实例失效；不得在旧规则下继续新发命令。

### 6.4 注册验收标准

同一语义的新作物、新矿石、新武器或新单位应尽量仅修改机制目录/注册及必要宿主数据。记录变更文件和必要的组织核心改动原因。若新对象导致新增 `if item == new_item` 到 L1/L2/L3/L4 多层，应检查抽象缺口。允许必要的领域策略变化、真实新机制适配和通用契约扩展，不承诺所有 MOD 都能零代码接入。

## 7. L2：OA、信息写入及资源协调参考实现

### 7.1 证据流和可追溯性

```python
ObservationReport:
    evidence: Evidence
    optional_interpretation
    related_task_id?
    related_mission_id?

AuthorizedCorrection:
    correction_id
    issuer
    record_id
    expected_revision
    proposed_value
    evidence_or_reason
    kind: EXTERNAL_INFORMATION | POLICY_OVERRIDE
    authority_epoch

SharedRecord:
    record_id, revision
    subject_id
    current_estimate
    evidence_ids
    observed_at, updated_at
    validity, confidence
    contradiction_refs
```

L1 的正式修正经授权管理入口提交；L2 记录前值、后值、来源、时间及冲突。L3/L4 的 ObservationReport 是输入事实或解释，不是任意 JSON patch。L0 可以提供合并和时效算法，但不主动管理组织记录。

```python
class OrganizationStore:
    def ingest_observation(report):
        verify_source_and_observation_scope(report)
        if evidence_seen(report.evidence.id):
            return DUPLICATE
        append_evidence(report)
        affected = find_affected_records(report)
        for record in affected:
            merged = L0.reconcile_evidence(record, report)
            commit_new_revision(merged)    # L2-owned mutation
        publish_authorized_view_changes(affected)

    def apply_correction(c):
        verify_current_L1_correction_authority(c)
        compare_expected_revision_or_return_conflict(c)
        append_correction_history(c)
        update_estimate_or_policy_separately(c)
        invalidate_dependent_views(c.record_id)

    def query(principal, request):
        scope = current_information_scope(principal)
        validate_requested_scope(request, scope)
        return filtered_snapshot(request, scope)
```

较旧观察不能无条件覆盖较新的同范围事实。范围不同、时序不明或来源冲突时，允许不确定记录和重新验证。若 L1 规定不要使用某矿区，即使后续看到矿仍不代表该禁令自动取消；如果 L1 的修正只是外部消息，则后续事实可以改变其可信程度。

缓存必须隔离观察权限、规则身份、主体、对象、版本及时间；不能从高权限缓存向低权限调用者泄露事实、排序或行动暗示（AUTH-05、KNOW-03）。信息权限变化后不得继续从旧缓存提取新增受保护信息。无法撤回已被合法看到的历史认知，但后续使用须遵守现行政策。

### 7.2 组织协调闭环

```python
class Coordinator:
    def receive_decision(d):
        verify_issuer_and_current_authority(d)
        if already_processed(d.id, d.revision):
            return previous_receipt(d)
        if missing_critical_choices(d):
            return NEEDS_DECISION
        task = create_or_revise_commitment(d)
        mark_dirty(task.dependencies)
        return accepted_receipt(task)

    def coordinate(work_budget):
        for task in dirty_or_due_tasks(work_budget):
            view = store.authorized_snapshot(task)
            requirements = L0.prerequisites(task.expected_effect, view)
            gaps = reconcile_with_actual_stock_and_inflight(
                requirements, view, task.reservations
            )
            for gap in bounded(gaps, work_budget):
                if may_resolve_inside_delegation(gap, task):
                    attach_or_create_dependency_task(gap, task)
                else:
                    escalate_decision(task, gap)
            assign_feasible_ready_missions(task)
            verify_acceptance_from_evidence(task)
```

L2 维护的是已知真实资源和承诺，预测只能用于计划，不能提前算成库存。已存在的同类设施是否能共享由真实容量、权限、地点和机制决定。共享前置任务需要稳定身份和依赖引用；消耗型资源不能通过把多个需求简单合并而重复占用。

### 7.3 预约事务

```python
def try_reserve(request):
    # Short atomic operation or equivalent serialized owner processing.
    # Do not wait for pathfinding/LLM while holding resource lock.
    with reservation_transaction(request.resource_key):
        verify_current_authority(request)
        verify_active_task_or_assignment(request)
        actual = current_confirmed_capacity(request.resource_key)
        outstanding = valid_existing_reservations(request.resource_key)
        if insufficient(actual, outstanding, request.quantity):
            return CAPACITY_UNAVAILABLE
        return create_or_return_idempotent_reservation(request)
```

库存被外部取走时，立即依据合法新证据重新核对预约；不凭账本强行取得已不存在的物品。过期、取消、撤权、交付和成员损失都有对应的资源释放/移交语义。预约不是 Host 对象归属的最终权威，实际提交仍要核对。

### 7.4 关键共享阻塞

```python
def coordinate_shared_blockers(tasks, view, budget):
    unmet = collect_unmet_authorized_conditions(tasks, view)
    groups = group_by_compatible_dependency(unmet)
    for g in bounded(groups, budget):
        if dependency_already_available(g, view):
            link_existing_capacity(g)
            continue
        candidates = L0.solve(g.required_effect, view, budget)
        options = filter_by_delegation_and_resources(candidates, g)
        if not options:
            report_blocker_or_escalate(g)
            continue
        plan = choose_by_priority_impact_and_cost(options, g)
        reserve_and_assign_min_sufficient_work(plan)
```

此处「最少足够工作」是参考策略而非全局最优保证。L2 不机械平均分工，也不让所有 Actor 重复建工作台；保留其他获准并行任务。若 L1 未授权建立某设施或改变战略，不因解阻价值高便自行扩权。

## 8. L3：持久任务、动态条件与自主恢复

```python
class ActorRuntime:
    context: ActorContext

    def on_assignment(mission):
        verify_assignment_generation_and_scope(mission)
        retire_old_binding_without_reviving_history()
        context.active_mission = mission
        context.unresolved_conditions = mission.acceptance
        mark_ready()

    def on_event(event):
        incorporate_legal_local_observation(event)
        invalidate_only_affected_conditions(event)
        if event.kind == EXECUTION_REPORT:
            update_local_attempt_from_evidence(event)
            report_progress_or_blocker_to_L2(event)
        if event.kind in [MISSION_REVOKED, AUTHORITY_CHANGED]:
            stop_invalid_execution()
        mark_ready_if_needed()

    def advance(work_budget):
        m = context.active_mission
        if not current_binding_is_valid(m):
            return stop_or_authorized_default_guard()
        if locally_confirmed(m.acceptance):
            report_completion_candidate(m)
            return await_L2_acceptance_or_reconciliation()
        if valid_execution_still_running():
            return
        view = obtain_relevant_authorized_views(m)
        goals = remaining_conditions(m, context, view)
        result = L0.solve(goals, view, work_budget)
        candidates = filter_task_bound_authorized(result.candidates, m)
        if candidates:
            intent = choose_local_intent(candidates, m.risk_policy)
            submit_to_L4(intent)
        elif result.status == BUDGET_EXHAUSTED:
            yield_or_continue_bounded_search()
        else:
            report_typed_blocker_or_request(m, result)
```

局部计划可使用持久条件网络：

```text
Goal: deliver(resource=iron, quantity=16)
  AND: known_eligible_source
  AND: adequate_tool
    OR: already_owned / permitted_withdrawal / permitted_crafting
  AND: reachable_source
  AND: verified_acquisition
  AND: authorized_delivery
```

节点表示期望效果和证据，不等于额外组织 Task。每个节点可带依赖、候选、当前证据、失效规则和失败原因；局部网络在资源或信息变化时增量修订。求解应有深度、扩展数、墙钟/CPU 预算、循环检测和必要的重试策略，不能无限搜索或无限退避。评分只用于合法候选之间的选择。

若任务内前置条件需要外部成员、额外共享资源或更大权限，不自行派发新任务。可以向 L2 请求；L2 可在现有委托内解决，否则请求 L1 决策。

## 9. L4：复合技能、过程状态与原生执行

### 9.1 统一执行接口

```python
class ExecutionRuntime:
    def begin(request):
        verify_current_request_identity(request)
        skill = L0.create_tool(request.capability, request.params, scoped_context)
        return create_owned_execution_instance(skill, request)

    def advance(instance, execution_budget):
        if not current_authority_and_intent_valid(instance):
            return stop_and_report(instance, REVOKED_OR_STALE)
        obs = latest_legal_observation(instance.actor)
        proposal = instance.skill.step(obs, execution_budget)
        if proposal.kind == NEEDS_LOCAL_DECISION:
            return report_to_intent_owner(instance, proposal)
        if proposal.kind == BLOCKED:
            return report_blocked(instance, proposal)
        if proposal.kind == WAIT:
            return record_wait(instance, proposal.reason)
        if proposal.kind == EFFECT_OBSERVED:
            return report_observed_effect(instance, proposal.evidence)
        if proposal.kind == NATIVE_OPERATION:
            return host_gate.submit(proposal, instance.request.token)
```

L4 的技术判断是如何落实有效意图，不获得独立战略或任务目的选择权。工具中的搜索状态、移动阶段、冷却和恢复属于过程态；调用者管理实际生命周期。必要时可在原生安全点暂停，不能承诺撤销已经不可逆的原生效果。

### 9.2 ReachPosition：通用复合移动

```python
ReachPositionRequest:
    target
    arrival_predicate
    actor_capabilities
    allowed_terrain_changes
    permitted_materials
    risk_policy
    max_cost
    recovery_constraints
    return_requirement?  # only if explicitly part of this intent

class ReachPositionTool:  # supplied by L0 library, held by L4
    route_state
    operation_state
    temporary_supports

    def step(observation, budget):
        if arrival_verified(observation):
            return EFFECT_OBSERVED
        result = route_step_or_repair(observation, budget)
        if result.requires_materials_not_allocated:
            return NEEDS_LOCAL_DECISION(material_requirement)
        if result.requires_ungranted_terrain_change:
            return BLOCKED(MISSING_AUTHORITY)
        if result.search_pending:
            return WAIT(SEARCH_PENDING)
        if result.feasible:
            return next_compatible_native_operation(result)
        return BLOCKED(result.reason)
```

普通行走、跳跃、垫脚、攀爬或其他已知机制由 L0 提供条件和执行组合知识。L4 可使用已有授权材料进行小范围操作；需要寻找新材料由 L3 解决；需组织资源由 L2 协调；需改变保护规则或权限则上报。不在所有采矿、种田、探索模块重复实现该过程。

```python
# Anti-pattern
if mission.kind == "mining":
    move_for_mining()
    if needs_scaffold(): scaffold_for_mining()
elif mission.kind == "farming":
    move_for_farming()
    if needs_scaffold(): scaffold_for_farming()

# Reference
intent = ReachPosition(target, constraints_from_current_mission)
L4.begin(intent)
```

返程是否必要由意图/交付目标定义。单纯到达位置不默认返回基地。清理临时垫脚、归还材料等只有在规则、权限和契约包含时才执行，未清理的世界变化需如实报告。

## 10. 异常与向上升级：事实传播不等于决策权转移

### 10.1 类型化反馈

```python
Blocker:
    id, task_id, mission_id?, intent_id?
    kind
    affected_condition
    evidence_ids
    attempted_methods
    remaining_progress
    local_options
    requested_authority_or_resource?
    risk, urgency
    observed_at
    suggested_safe_state
```

推荐原因类别：`RULE_FORBIDDEN`、`MISSING_AUTHORITY`、`FIXED_CONSTRAINT_UNAVAILABLE`、`MISSING_LOCAL_RESOURCE`、`NEEDS_SHARED_RESOURCE`、`NEEDS_ASSISTANCE`、`INFORMATION_INSUFFICIENT`、`SEARCH_BUDGET_EXHAUSTED`、`HOST_REJECTED`、`STALE_RESULT`、`UNCONFIRMED_EFFECT`。可以有多个原因。搜索未完成不等于无解；缺权限不等于规则禁止；尝试失败不等于使命失败。

### 10.2 示例：采矿途中发现超出自治的事件

初始：L1 批准采矿；L2 给 Actor A 分派 M-MINE-02（禁止战斗），允许合法避险、查询矿区及请求协助。L4 观察到敌对生物阻断唯一已知路线。

```text
Host / L4     L3 (A)           L2 (OA/Coord)        L1
    |            |                   |              |
    |--obs------>|                   |              |
    |--obs-------------------------->|              |
    |            |--local analysis--L0              |
    |            |  no legal route   |              |
    |<--evade----|                   |              |
    |--effect--->|                   |              |
    |            |--AssistanceReq--->|              |
    |            |   retain mission  |--check pool  |
    |            |                   |              |
    |            |      [A] enough authorized helpers
    |            |                   |--assign B    |
    |            |<--coord status----|              |
    |            |                   |              |
    |            |      [B] cannot resolve within grant
    |            |                   |--DecisionReq>|
    |            |                   |<--revision---|
    |            |<--amended mission-|              |
    |<--new valid intent-------------|              |
```

最后一行示意经 L3 下发的新有效意图，不是 L2 直接代替 L3 发微操。分支 A 和 B 是替代结果，不会必然先后同时发生。

分支 A：L2 有已获准的警戒/协助资源，可分派 Actor B 执行属于 B 的独立使命。A 保持其禁战约束，可在原授权下等待或继续合法工作；不能把 B 的攻击权借给 A。

分支 B：L2 无可用资源，或需要改变战略优先级、地域、禁战约束。L2 向 L1 提交阻塞、证据、已完成进度和可选方案。L1 选择维持、暂停、变更或撤销；若超出玩家授权，则还须取得玩家有效授权。

```python
def handle_assistance_request(req):
    verify_actor_current_mission(req)
    if can_resolve_within_delegation(req):
        reserve_and_assign_authorized_help(req)
        return COORDINATING
    keep_commitment_with_blocker(req)
    return request_L1_decision(req.evidence, req.options, req.constraints)
```

如果 L1 不回应或模型暂不可用，宿主继续运行；A 按现有授权维持安全状态或暂停，其他独立使命继续。不因超时自动扩大权限。条件恢复仅按有效恢复政策继续。

### 10.3 另外两种升级路径

- **意外发现村庄**：事实直接报 OA；若村庄提供当前任务允许使用的工作台，L3 可利用已授权条件。若要开展独立交易/发展战略，由 L2 汇报 L1，不能因为意外发现就放弃采矿。
- **固定工具 A 不可取得**：L3 报 `FIXED_CONSTRAINT_UNAVAILABLE`；L2 若仅缺库存可按既有授权协调补充 A；要换工具 C 需要具有该固定约束修正权的上游，不能自行改成 Delegated。

## 11. 异步运行时：允许人类反应时间式的信息差

### 11.1 运行模式

设计目标是 Host 不等待大规模推理，不要求任何时刻所有层完全同步。各层可按宿主需要使用不同更新频率、事件触发、预算及多版本快照。不是禁止短锁、原子事务或线程安全机制，也不是要求游戏模拟失步。

```text
Host/native thread
  ├─ capture legal immutable snapshots / emit evidence
  ├─ admit current valid native commands within bounded cost
  └─ continue simulation

Independent work scheduler (threads, tasks, coroutines, or slices)
  ├─ L4 execution preparation / high-frequency progression
  ├─ L3 affected actors / local planning
  ├─ L2 organization changes / commitments / projections
  └─ L1 decision provider on demand or cadence

L0 queries and tools: invoked by owners; bounded, shareable where legal
```

某些 L4 过程必须运行在 Host 线程，按宿主规则实现；不要为了异步从后台线程直接访问不安全的世界对象。耗时分析可读取复制的合法数据或不可变快照，结果返回时通过提交边界。

```python
def host_tick():
    snapshot_provider.publish_bounded_legal_updates()
    gate.drain_valid_commands(max_native_work)
    advance_native_safe_skill_steps(execution_budget)
    return_to_host_without_waiting_for_AI()

def worker_schedule():
    drain_control_and_evidence_with_budget()
    L2.process_dirty_dependencies(coordination_budget)
    L3.run_ready_actors_fairly(autonomy_budget)
    L4.prepare_active_instances(execution_prepare_budget)
    schedule_L1_if_needed_without_awaiting_on_host()
```

此函数是运行时编排器，不内含 `if farm/mine/combat...`。处理具体职责和状态的组件独立拥有生命周期。控制与效果处理应有优先级和负载保护；Host 必须拥有足以立即判断撤权的权威状态，不依赖慢速普通工作队列是否已处理通知。

### 11.2 信息年龄与用途

```python
Snapshot:
    host_id, rules_version
    observed_at
    revision
    observation_scope
    data

AsyncResult:
    query_id
    based_on_snapshot
    token
    assumptions
    dependent_keys
    result
    computed_at
    status
```

可以按信息类型配置不同的可用年龄和校验要求，不预设通用 5ms、50ms 或固定 Tick 限制。

| 结果用途 | 陈旧容忍策略 |
|---|---|
| 战略顾问、收入预测 | 较宽时效窗口；标记依据和误差 |
| 矿区、地形和路径候选 | 允许过期候选供筛选；必要处重新观察 |
| 当前排他库存、近距离动作 | 在预约/提交时核对当前权威 |
| 权限与取消 | 对新动作使用当前有效代次，不容忍旧授权 |
| 历史记录 | 可以保存迟到事实，保持其原始观察时间 |

版本不匹配不必一律全局重算。可检查依赖是否真的改变、当前约束是否仍满足；无关区域更新不应使整个地图的合法路线同时失效。相关状态、授权、任务或规则发生变化时重新核对或拒绝。

### 11.3 提交边界

```python
def submit_native(proposal):
    # This operation runs with host-required ordering / synchronization.
    current = read_authoritative_admission_context()
    if not authority_epoch_valid(proposal, current):
        return DENIED_REVOKED
    if not live_actor_generation(proposal, current):
        return DENIED_STALE_IDENTITY
    if not active_task_and_intent_valid(proposal, current):
        return DENIED_STALE_INTENT
    if not rules_and_effect_scope_valid(proposal, current):
        return DENIED_RULE_OR_SCOPE
    if not resources_and_preconditions_valid(proposal, current):
        return BLOCKED_CURRENT_STATE
    if not adequate_current_evidence(proposal, current):
        return NEEDS_REOBSERVATION
    receipt = Host.apply_native_command(proposal)
    record_admission_and_receipt(receipt)
    return receipt  # not task completion
```

校验与提交间的竞态应由 Host 的线程、事务、锁或等价一致性机制处理，不能只在后台生成动作时检查一次。多人/锁步宿主需通过合法同步命令路径，不允许不同模拟实例各自应用异步结果（ASYNC-03）。

### 11.4 示例时间线（虚构毫秒数，仅用于说明）

| 时间 | 事件 | 正确处理 |
|---:|---|---|
| 0 ms | L3 从快照 S10 发起路线分析 | Host 持续运行 |
| 8 ms | 其他 Actor 使用仓库材料 | L2 获得更新；路线计算不必全局停止 |
| 15 ms | 路线分析返回 | 若相关条件仍有效，可采用候选并提交前检查 |
| 18 ms | 玩家收回 A 控制权，代次 7→8 | Host 权威更新，停止接收代次 7 的新动作 |
| 21 ms | 旧代次 7 的操作建议返回 | 拒绝新操作；允许保留历史计算记录 |
| 25 ms | 已准入且无法取消的旧动作产生实际效果 | 如实记账，区分在途效果与新越权命令 |
| 40 ms | 玩家重新授权 A，代次 9 | L2 依据新事实重新核对、分派；不复活旧任务 |

允许 15ms 的路线信息差与禁止使用失效授权并不矛盾。前者是知识时效，后者是当前行动权。

### 11.5 大规模计算与公平性

- 用共享规则目录、空间索引、增量数据和受权限隔离的缓存减少重复扫描。
- 将大规模求解切片、取消失效任务、设置实际计算预算和最坏成本保护。
- 仅对受影响 Actor、需求、依赖或定期需要核实的状态重新计算；保留有效执行实例。
- 避免高层全量循环嵌套所有 Actor 的全量候选重建；记录复杂度、调用次数和实际耗时。
- 在队列中观察饥饿、最长等待、P95/P99 响应时间、过期比率、超预算、主线程耗时、内存及吞吐量。
- 不以每 Tick 调用 2 次为性能证明；若单次搜索无界，仍可能阻塞。也不靠降低有效工作量制造低 CPU 数字。
- 20,000 Actor 场景是待验证负载示例，而非要求每个项目支持相同数量，也非已经证明可扩展。

## 12. 端到端场景集：正常、异常和验收

以下场景与 v1.0 的 C0/C1/C2、E1/E2 兼容；所有新增场景初始状态为 UNTESTED。伪代码断言用于指导实际测试，不是已执行结果。

### S01 — 单人从空手获得工具

初始：Actor 已获授权，L1 明确要求获取并交付一把合格工具；L2 分派。L0 根据实际配方给出前置条件，L3 选择已有库存或合法材料来源，L4 执行。注入树木已被采集、已有工具、合成失败。

验收：不重复制造已满足条件的物品；无法找到材料时报告；效果证据而非命令返回决定完成；没有独立第二使命。

```python
assert actor.active_mission_count <= 1
assert completed(task) implies verified(task.acceptance)
```

### S02 — 16 Actor 与关键工作台阻塞

初始：多个有效 Task 需要共享工作台，已有授权建造一个，其他可并行工作存在。L2 合并可共享依赖，依据容量和可行性安排必要人员。

注入：工作台由玩家先建立、计划点被保护、多个 Actor 同时申请。验收：不重复占用、不擅改固定位置、共享条件成立时停止未发生的冗余工作；其他成员能够继续独立工作；无法解决则报告。

```python
assert no_duplicate_exclusive_reservations()
assert fulfilled_shared_dependency_is_reused()
assert unrelated_authorized_missions_can_progress()
```

### S03 — 公共工具箱耗尽

初始：M-MINE 持续任务，OA 旧库存显示有工具；Actor 观察为空。L4/L3 反馈，L2 修订库存，L3 查询其他库存或求解制作。若公共补充需求存在且 L2 明确授权，可认领适量工作；独立补充使命需要先暂停或切换原使命。

注入：其他 Actor 同时认领，材料已预约，L1 提高储备目标。验收：保留采矿进度、无双活动使命、无重复认领、根据有效授权恢复；公共需求不是自行创造的新战略。

### S04 — 矿区采空与 L1 信息修正

初始：OA 记录旧矿区，L1 获得合法外部消息。L1 提交修正；L2 保留旧记录、来源和修订号。L3 新观察仅覆盖局部范围。

注入：旧观察迟到、L1 消息与新合法事实冲突、低权限 Actor 请求受限情报。验收：不把未见等于不存在；不泄露；事实、政策和历史可区分；L3/L4 无正式记录改写权限。

### S05 — 宽泛与精确农业任务

使用 §5.2、§5.3 两种契约。注入固定工具缺失、固定地点不可用、可替代作物出现。验收：开放任务能在已委托范围选择，精确任务不会擅换固定参数；两者使用共用任务模型和执行能力。

### S06 — 禁止战斗与意外威胁

使用 §5.4、§10.2。注入威胁、无路线、其他 Actor 可用/不可用、L1 延迟与拒绝扩权。验收：禁战下无攻击效果的主动新命令；能避险则保留任务；需要其他成员由 L2 协调；改变约束须有效修订。

### S07 — 复杂地形移动

采矿、种田和探索三种使命均调用 ReachPosition。注入路径变化、已有垫脚材料、缺材料、保护区域、返程要求/无要求。验收：共享同一通用移动能力；L4 不自行征用资源；固定位置不可达不擅改；返程只在契约规定时发生。

### S08 — 异步生产与部分成果

Minecraft 熔炼或 RTS 生产 10 个单位，已确认 6 个产出；设施被破坏或权限收回。验收：累计产出 6、当前可用数量独立记录；剩余 4 暂停；不重发 10；原生在途效果真实记账。恢复条件未明确时不得自动继续。

### S09 — Mod 注册和未知特殊能力

先注册已知语义的新工具/单位，再加入具有互斥规则的新能力，最后加入未知特殊效果。冻结 L1–L4 通用策略作为对照。验收：已知机制基础可用；扩展改动边界可记录；未知能力不主动触发；不把团队能力并集给单 Actor。

### S10 — VERA20K 工厂约束与经济阻塞

L1 要求固定工厂 A 生产 10 辆坦克。A 损毁，B 可用但非获准替代，资金不足。验收：L2 保留部分成果并暂停/报告，不自行改用 B 或启动新经济战略。第二轮由 L1 明确 Delegated 后才可选合格工厂。

### S11 — RTS 临时规避

L3 持续攻击指定目标，L4 执行即时规避。注入风险策略变化、目标取消、玩家撤权。验收：规避不覆盖目标；不无限退避；恢复仅限仍有效意图；迟到路线不能复活撤权后的任务。

### S12 — SC2 科技前置与共享产能

将工作台场景替换为实际科技/生产依赖。L0 解释真实规则，L2 按授权共享前置与产能，L3/L4 完成实际局部工作。验收：不虚构已有科技，不无谓重复设施，遵守宿主接口。若宿主无法表达某些玩家授权方式，单列限制，不宣称完整托管已验证。

### S13 — 大规模异步与信息差

固定种子、Actor 数量和负载，从小规模到 20,000 逻辑 Actor（仅在适合宿主时）。人为延迟 L0/L1、注入旧结果、队列积压和权限变化。

```python
delay_advisor()
assert host_progress_continues()
assert independent_valid_executions_can_advance()
revoke(actor)
deliver_late_result(old_epoch)
assert no_new_native_admission_from(old_epoch)
```

性能对照必须保持场景、有效产出要求和硬件预算一致。记录实际帧/Tick、任务成果、P95/P99、队列饥饿及内存，而非只计算调用数。

### S14 — 计算机 Agent 的 OA 与工具注册

L1 人类指定目标，L2 主代理管理项目任务，L3 子代理自主查询获准文档、使用 L0 工具知识，L4 工具执行。新增已知命令语义的工具可登记；不可读取无权文件，不能自主删除其他 Agent 文件或改变任务目的。

注入外部文件修改、工具缺失、用户撤权和旧模型响应。验收：版本及资源权限生效、报告阻塞、Host 真实效果可确认。

## 13. 工程反模式、改造建议与验证

| 反模式 | 建议审查 | 不变量或研究依据 |
|---|---|---|
| 单一 Session 拥有全部可变状态 | 按权责、写入口、生命周期拆离，不仅拆文件 | LAYER-01/02 |
| 每 Tick 所有 Actor 重建全部任务 | 持续承诺、局部失效、分预算 | TASK-01、ASYNC-01 |
| 任务就是局部最高分动作 | 保留使命、完成条件、临时执行态 | ACTOR-04、EXEC-01 |
| 采矿、农业各自维护移动技巧 | 通用复合技能及能力注册 | EXEC-01、RM-002 |
| L3 直接写共享库存/情报 | 观察反馈 + L2 事务 | RES-04、RM-003 |
| L0 自动创建组织 Task | 顾问与采纳者分开 | KNOW-02 |
| 所有任务均由 L2 微观求解 | 充分委托、局部自主、OA 查询 | ACTOR-04 |
| 评分抵消明确禁战或固定工具 | 先过滤硬约束，再排序 | AUTH-02、DEC-02 |
| 只在生成命令时检查授权 | 原生提交时再次检查 | AUTH-04、ASYNC-02 |
| 搜索超时就记录不可达 | 保留预算耗尽与信息不足 | KNOW-04 |
| 只统计任务数量、CPU 和胜率 | 同时验证真实成果、权限、恢复 | EFFECT、CONFORMANCE |
| 插件通过裸宿主对象提交动作 | 能力 API 与受控执行入口分离 | AUTH-03、EXT-01 |

`SettlementSession.java` 之类文件的长度不是单独的违例。危险在于它是否同时选择战略、调度成员、拥有 Actor 局部计划、执行移动技巧、持久化共享信息，且这些职责只能借助其内部可变状态共同推进。禁止用机械拆分掩盖实际耦合。

### 13.1 M76e 迁移建议（不直接修改源码）

1. **固定基线**：完成宿主构建、运行 JAR 和同条件实机；M76e 归档记录完整构建门禁未过。先补真实证据。
2. **职责映射**：列出 `SettlementSession` 所有字段、方法、写入者、读者、更新频率、宿主接口、资源及准入路径。标记跨职责访问。
3. **建立狭窄契约**：稳定任务身份、版本、观察反馈、OA 视图、预约事务、L3 局部计划、L4 执行请求；优先利用 `SettlementCommitments`、`LocalProductionPlan`、现有移动及求解工具。
4. **选择最小纵向切片**：从工具箱短缺、工作台阻塞、通用 ReachPosition 中选择可复现小场景。替换专项分支，不复制新旧两套控制。
5. **性能检查**：对比每次规划成本、主线程耗时、候选数、扫描次数、队列等待、有效工作时间、成果及重复劳动。确认每次迁移无新增越权。
6. **扩大复用**：让第二种玩法使用同一执行能力，再接入同语义新内容，观察是否仍需修改中央运行循环。
7. **逐步移除旧路径**：确认新路径真实启用并通过 C1/C2 后，移除已替换分支，保留历史证据。禁止无依据全面重写。

实际源码定位详见 RM-003 §1.2。M76e 的 `tryVertical()` 对 `ACQUIRE` 的限制是通用移动入口的验证对象，不能仅凭静态代码断言其为最大性能热点。

## 14. 新项目开发前交付模板（供其他 Agent 直接使用）

```yaml
project: TBD
spec_version: "1.0"
host_build: TBD
rules_identity: TBD
mechanism_catalog:
  supported: []
  unknown: []
  native_constraints: []
responsibility_mapping:
  L0: {components: [], public_capability_interfaces: []}
  L1: {components: [], decision_source: TBD}
  L2: {components: [], owned_state: [], write_entries: []}
  L3: {components: [], actor_identity: TBD, active_mission_rule: TBD}
  L4: {components: [], skill_lifecycle: TBD}
  Host: {command_gate: TBD, observation_source: TBD}
communication:
  decision_contract: TBD
  task_contract: TBD
  mission_contract: TBD
  queue_semantics: TBD
  feedback_and_escalation: TBD
runtime:
  host_thread_constraints: TBD
  update_triggers: TBD
  work_budgets: TBD
  stale_information_policy: TBD
  revocation_and_reconciliation: TBD
extension:
  provider_registration: TBD
  compatibility_levels: TBD
  native_adapter_boundary: TBD
tests:
  C0: []
  C1: []
  C2: []
  comparative: []
unresolved_design_questions: []
```

开发 Agent 在新增玩法前说明：

- 新增的是已有能力的数据、可表达的机制、原生接口还是新组织语义？
- 哪些层需要修改，为什么不能复用既有契约？
- 哪些状态由谁写入？是否有跨层裸引用或绕过准入？
- 任务如何持久化、暂停、取消、恢复及验证？
- 信息、资源、执行权限如何分别处理？
- 异步结果如何验证、预算如何限制、Host 如何持续运行？
- 发生超出自治事件时，将什么证据传给谁？
- 哪些测试覆盖正常、固定约束、故障、外部干预及未知机制？

如果这些问题还无法回答，先补机制调查或架构设计，不急于添加专项分支。

## 15. 统一工程验收记录

以下为本备忘录建议的参考场景验收索引，不替代 `CONFORMANCE.md`。表中所有项目未执行，状态 UNTESTED。

| 场景 | 主要现行不变量 | 参考既有测试 |
|---|---|---|
| S01 持续任务 | TASK-01、ACTOR-02/04、EFFECT-01 | C-T04、C-L02、C-F01 |
| S02 共享阻塞 | DEC-03、RES-01/04 | C-D04、C-R04 |
| S03 工具箱 | TASK-01/02、RES-01/04、ACTOR-02/05 | C-T03、C-L04 |
| S04 共享情报 | AUTH-05、KNOW-03、RES-04 | C-A06、C-K02 |
| S05 任务颗粒度 | DEC-02、ACTOR-04 | C-D02/03 |
| S06 禁战与升级 | AUTH-02/03、ACTOR-05、EXEC-01/02 | C-L04、C-E02 |
| S07 复合移动 | EXEC-01/03、KNOW-05 | C-E03 |
| S08 部分生产 | TASK-02/03、EFFECT-01/02 | C-T02/03、C-F02 |
| S09 MOD | KNOW-05/06、EXT-01 | C-K04/05/06 |
| S10 工厂固定约束 | DEC-02/03、TASK-03 | C-D02/04、V-01 |
| S11 规避 | ACTOR-04、EXEC-01/02、AUTH-04 | C-E01/02、V-03 |
| S12 跨宿主生产 | LAYER-02、RES-01、DEC-03 | C-R04、C-E03 |
| S13 异步 | ASYNC-01/02/03、AUTH-04 | C-S01/02/03 |
| S14 Agent | EXT-01、AUTH-05、ASYNC-02 | C-X01、C-A06 |

每个实际实验保存宿主/实现提交、规则身份、地图/种子、初始状态、控制范围、预算、场景注入、原始日志、实际断言结果、限制及是否可复现。C0 代码映射不等于 C1 契约测试；C1 模拟测试不等于 C2 真实宿主结果；E1/E2 的比较与迁移结果不等于通过全部核心规范。

性能基线至少同时记录：

| 指标族 | 示例 |
|---|---|
| 主机实时性 | Tick/帧耗时 p50/p95/p99/max、超时、模拟与墙钟速度 |
| AI 工作量 | 各职责 CPU/墙钟耗时、候选数、扫描数、缓存命中及错误复用 |
| 队列 | 等待时长、饥饿、积压、过期、拒绝及取消 |
| 组织表现 | 实际完成、有效产出、重复劳动、阻塞与闲置原因 |
| 任务恢复 | 中断后有效恢复率、目标丢失、错误复活 |
| 正确性 | 越权、重复预约、误报、信息泄露、非法同步 |
| 扩展性 | 新能力注册改动范围、适配工时、通用核心改动与回归 |

定义指标分母、采样周期及停止条件；对相同任务/环境做成对比较。任务占用与实际劳动不同；等待原生产出不必然是无效闲置。不能因为降低了行为数量或拒绝了更多困难任务就宣称性能提高。

## 16. 建议的库化路线

1. **Contracts**：先稳定跨职责身份、任务、权限、消息与结果语义。
2. **L0 SDK**：定义机制目录、能力注册、查询接口及受控工具工厂；建立两个已知机制的新内容接入样例。
3. **L2 library**：抽出可复用任务账本、预约、OA 视图、依赖管理与版本化反馈。
4. **L4 library**：定义复合技能生命周期与 Host 适配 SPI；具体游戏技能仍可在领域库内。
5. **Reference simulator**：小型确定性模拟世界，测试库存、依赖、移动、权限与异步故障；未来作为独立实现项目。
6. **Cross-host ports**：用独立项目复验通用契约，记录哪些组件真正可复用，哪些必须适配。

该路线是工程建议，不要求先完成 SDK 才能开发领域实现，也不意味着 L1/L3 必须统一策略。库化的关键在稳定输入输出、状态权限和扩展接口，而非把每个领域行为塞入一个跨游戏超级库。

## 17. 来源与交付说明

依据研究主仓库 `README.md`、`AGENTS.md`、`ARCHITECTURE.md`、`CONTRACTS.md`、`INVARIANTS.md`、`CONFORMANCE.md`、`PROVENANCE.md` 及 RM-001、RM-002，结合 RM-003 与设计者最新讨论。冻结四份文档的 SHA-256 已与仓库 provenance 核对：

| 文件 | SHA-256 |
|---|---|
| ARCHITECTURE.md | `17ab1a9fdcc5ba8a4ab89180f4ede3d5901c527ffd5876fe7ff868303542ef10` |
| CONTRACTS.md | `578ecaf1c524c2832f98a93948e6fedf3800184d40f4f5a62dc08a8b86779e3d` |
| INVARIANTS.md | `10d717bec813826748f619cc89126a95e6729150e742a8b5cfe336f276ecc6af` |
| CONFORMANCE.md | `3f2c383e932b026a8b81edb2af216161a25d5413f0e7547421402976223502eb` |

本文没有执行伪代码，没有重新构建或运行宿主，没有声称 API 已发布、MOD 已兼容或性能已提升。数据结构和场景是可供设计者审阅的参考，不是必须采用的类名、字段或协议。主仓库及关联实现未被修改；推荐将本文件与 RM-003 放入 `docs/note/` 并更新文档索引。当前为中文稿，英文配套文档尚未制作。

**正确的 SkyLyn 工程不应让每个玩法重新实现一套智能，也不应要求中央控制器知道每个 Actor 的所有内部状态。它应让共享机制可发现、任务可持续、权限可核对、组织可协调、执行可复用，且在有限信息差下持续工作。**


## 18. 后续研究补充导航（2026-12-20）

本参考架构由 RM-005–010 继续深化：动态委托与终止、L1 Tick 与长期政策、基础发展、任务存根及重启、Actor 组合、外部工具 panic、L0 双通道顾问、时效与宽容度。统一入口见 [RESEARCH-INDEX](../research/RESEARCH-INDEX.md)，形式化及随机化验证见 [TR-001](../research/TR-001-形式化验证与实证研究体系.md)。本文件的示例 API 仍非冻结 ABI；尤其 Q41 基础发展政策由 L1 提供，但 Q46 信任与权威边界仍待确认，不能以“无任务”自行扩大 ACTOR-03 的标准警戒或 DEC-03 的战略权。新场景 UNTESTED，不得将抽象模型结果当成真实 Host 验收。

### 18.1 交互抽象与迁移补充

参见 [RM-010](../note/SkyLyn-RM-010-宿主交互抽象接口契约与智能迁移.md)：SkyLyn 面向宿主交互契约，原生、WASM 等适配器与智能组织分离；接口能力、时态、权限及原生效果均需验证。不得把任务规划搬入交互层以伪装核心解耦。Q43 进一步明确搭载 Actor 是否仍为 L3 取决于实际独立控制入口，而非是否位于载具内（RM-007 §4）。

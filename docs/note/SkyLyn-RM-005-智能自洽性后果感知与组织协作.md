# SkyLyn RM-005：智能自洽性、后果感知与组织协作

> **版本说明（2026-12-20）**：本备忘录为 v2.0 形成之前的研究记录，保留原设计语境。现行权责以 [v2.0](../../ARCHITECTURE.md) 与 [最终答复 RM-011](../note/SkyLyn-RM-011-公平性能力优势与最终设计澄清.md) 为准；历史待决事项不再视为现行未决。原 v1.0 规范见 [归档](../archive/v1.0/README.md)。

*Intelligence Coherence, Consequence Awareness and Organizational Cooperation*

- 日期：2026-12-20
- 状态：研究备忘录 / Informative research and engineering guidance（设计者审阅稿）
- 基线：SkyLyn Architecture v1.0；研究主仓库快照 `6826c1399f86f404a66e9e4fb5fd45be7dfac38b`
- 前置：RM-001 优势导向与自治边界；RM-002 能力扩展与智能组织解耦；RM-003 玩法驱动的组织智能与持续认知；RM-004 工程参考架构与场景化实现。
- 适用：SkyLyn 及独立宿主实现，包括 Minecraft、VERA20K、SC2 及类似的多 Agent 系统。
- 本文依据设计者对 Q01–Q15 的回答、既有研究及冻结规范编写；不修改 v1.0，不认证当前实现。伪代码和新增验收场景均未运行。

## 0. 摘要

即使每个 Actor 都正确地执行自己的局部逻辑，整体仍可能发生任务相互抵消、资源争用、行动振荡、无效等待、风险不匹配及协作失效。RM-005 研究独立个体如何在有限信息差下保持自洽，又如何形成有效的智能组织。

设计者提出的核心概念是：

> 对行为下播的颗粒度管控与自主权自洽性协调。

这一原则贯穿 L1–L4。上层应明确自己真正需要决定的部分；下层自主承担已被委托的部分；出现无法在当前权责中处理的意外时，才将事实和真正需要决定的问题交还给上层。

同时，智能不应只判断行为是否可行，还应理解成功、失败和副作用对当前任务及组织意味着什么。同一损失对可替代单位与不可替代资产的意义可能完全不同。任务后果的预期与风险授权，是减少逐级请示的重要基础。

组织协作依靠 L2 的持续管理、任务队列、共享信息与资源编排，而非让每个 L3 同时管理其他 Actor 的生命周期。局部冲突可就地处理；跨任务成员调度仍由 L2 负责；战略取舍属于 L1。允许异步信息差，但实际行为仍需遵守当前有效授权和宿主规则。

### 0.1 研究体系

| 资料 | 核心问题 |
|---|---|
| Architecture v1.0 | 哪些权责和行为边界不可违反？ |
| RM-001 | 优势、承诺、部分托管与自治颗粒度 |
| RM-002 | 能力扩展、机制组合及组织解耦 |
| RM-003 | 世界时态、OA、组织认知与玩法驱动设计 |
| RM-004 | 工程契约、数据结构、异步运行与场景实现 |
| RM-005 | 跨层委托自洽、任务后果、同层冲突与协作 |

本文承接 RM-004 的 Decision、Task、Mission、Intent、ExecutionInstance、Queue、Grant、Evidence 和 RevisionToken，不重新发明五层，不要求一个全局 ConflictManager，不冻结具体 ABI。

### 0.2 结论状态

- 冻结基线：v1.0 已明确的权责及不变量，本文不得降低或扩大。
- 设计者已明确方向：Q01–Q15 的回答，作为本文直接依据，但不自动成为新版 MUST。
- 工程推导：参考数据结构、算法、协议及场景，可采用满足相同语义的替代实现。
- 后续确认：Q16–Q18 已由设计者回答，见 §14（2026-12-20 修订）。具体风险度量、信任更新算法及契约字段仍为工程选择。
- 实验结果：本文没有新增实测结果，新增场景均为 UNTESTED。

## 1. 自洽性与冲突的尺度

| 研究对象 | 示例 | 主要职责 |
|---|---|---|
| 个体内部 | 攻击、移动、规避、补给是否共同服务任务 | L3 维持意图，L4 组合执行 |
| 同层横向 | Actor 争资源、阻路、破坏其他任务成果 | 局部协调或 L2 组织管理 |
| 跨层纵向 | L3 的推进与 L4 的规避相抵消 | 明确委托、风险及反馈 |
| 跨时态 | 旧计划、在途效果、新授权、未来承诺冲突 | 状态管理者处理，Host 裁定实际效果 |
| 正向协作 | 一项任务的成果成为其他任务的优势 | L2 组织，L3/L4 落实 |

行动自洽要求操作遵守机制和有效意图；个体自洽要求局部计划、临时行为和资源使用服务唯一活动任务；组织自洽要求任务、资源和协作关系在有效战略下可协调。这不是三个新层级，不要求全员掌握完整计划或每毫秒同步。

VERA20K 早期出现规避导致攻击意图丢失、接近后撤退再接近、工程师任务未完成便触发重复生产等问题。Minecraft 的 16 Actor 开局则暴露重复建设、共享前置条件、工具短缺和集中式控制等问题。M76e 静态证据及历史运行记录见 RM-003 §1.2、RM-004 §13。它们是设计动机，不是本研究已验证的性能因果。

## 2. 行为下播颗粒度与自主权自洽性（Q01、Q02、Q09、Q10）

*Granularity-Driven Delegation Coherence*（工作术语）

### 2.1 统一委托思想

上层明确期望结果、固定约束、委托选择、授权及验收；下层利用 L0 的机制、组合和工具在剩余合法空间内解决问题。命令长短并不等于自治大小，简短命令可以引用严格政策，详细命令也可以保留许多选择权。

| 委托 | 宽泛但充分 | 更精确 | 下层仍负责 |
|---|---|---|---|
| L1 → L2 | 生产指定类型十辆坦克，委托选择工厂 | 指定工厂 A | 资源、排期、前置、验收 |
| L2 → L3 | 在授权区域采矿，地点工具委托选择 | 在 P 用 A 工具采集 | 局部计划、准备、恢复 |
| L3 → L4 | 射击指定目标 | 射击时禁止移动，或原地射击 | 剩余许可内的操作技巧 |

L1 不把尚未完成的战略决策交给 L2；L2 不让 L3 为每项正常行为申请；L3 不承担每种武器或移动机制的专项微操。

Q01 并未冻结多 Intent 数据结构。多个局部意图、复合请求、辅助行为或状态机均可，只要服务唯一活动任务，L4 不拥有独立任务目的选择权。

### 2.2 射击示例

| 有效请求 | L4 行为 |
|---|---|
| 射击目标 A | 在合法范围内选择站位、移动准备、瞄准、射击及相关辅助操作 |
| 射击 A，射击时不能移动 | 可进行获准的射击前准备，射击期间遵守限制 |
| 原地射击 A | 不自行改变位置 |
| 使用指定武器 W | 不因其他武器评分更高而替换 |
| 使用任意合格武器 | 在明确委托内选择 |

若 MOD 本身禁止移动与射击并行，即使上游未写明，L4 仍须遵守。若规则允许而上游明确禁止，委托限制仍有效。“支援”等辅助行为必须服务当前意图；不能凭宽泛射击要求改派其他 Actor 或另接任务。

### 2.3 参考契约（继承 RM-004）

```python
Delegation:
    id, revision, parent_ref
    purpose, acceptance
    fixed_parameters
    delegated_choices
    allowed_effects, prohibited_effects
    action_scope, observation_scope
    resource_budget
    risk_envelope_ref
    validity, revision_token
```

```text
Effective autonomy =
    current player authority
  ∩ valid upstream delegation
  ∩ mission purpose and constraints
  ∩ supported native mechanisms
  ∩ applicable resource and risk limits
```

此交集是权责说明，不要求枚举全部行为或计算自治百分比。固定字段矛盾时报告，不悄悄放弃约束。

```python
def evaluate_local_option(option, contract, view):
    if not rule_legal(option, view):
        return RULE_FORBIDDEN
    if not current_authority_covers(option, contract, view):
        return NOT_AUTHORIZED
    if not respects_fixed_and_prohibited(option, contract):
        return CONSTRAINT_CONFLICT
    if not serves_effective_purpose(option, contract):
        return OUTSIDE_PURPOSE
    if not prerequisites_and_resources_sufficient(option, view):
        return UNAVAILABLE_NOW
    return evaluate_consequences(option, contract.risk_envelope_ref)
```

规则、权限、可行性、后果和顾问评分不能混为一谈。实际提交仍经 Host 当前准入。

### 2.4 Minecraft：采矿不是反复执行挖掘

L2 发布宽泛且有效的采矿任务时，L3 自行处理合理的任务相关行为：寻找矿源、工具准备、进食、治疗、运输、探索、摆放火把、合法自卫及恢复。

```text
Mission: Collect and deliver ore
 ├─ Maintain ability to work
 │   ├─ Eat / recover / obtain approved tools
 │   └─ Manage inventory and hazards
 ├─ Find and reach an eligible source
 ├─ Acquire required output
 └─ Deliver and verify
```

这些是同一使命的相关条件，不是新的独立组织任务。饥饿、生命、装备、负载等个体状态持续存在；不因此获得放弃原使命、调动其他成员或创建战略的权力。

设计者指出，通常 L1 不会专门要求“即使有食物也让所有人饿着肚子去挖掘”。正常任务内准备与自我维护不应要求上层逐项列举，而应由通用机制、自治政策及有效委托支持。

若 L2 明确禁止战斗，即使战斗能解决阻塞也须遵守；若上游仅授权采矿而未授权武器控制，普通采矿不自动获得战斗权限。反之，已获授权的高风险任务不应被不可覆盖的生存偏好阻碍。

## 3. 任务后果预期与后果感知自治（Q03）

*Consequence-Aware Autonomy*（工作术语）

### 3.1 后果是相对于需求与组织状态的

设计者指出：重要单位的损失可能是致命的，而容易重复获得的单位参与高风险博弈可能很有价值。

| 维度 | 分析对象 |
|---|---|
| 任务效果 | 成功、部分成功、延期、不可完成 |
| 个体损失 | 生命、装备、状态、能力、恢复时间 |
| 组织损失 | 资源、设施、在途承诺、受阻任务 |
| 可替代性 | 补充能力、成本、恢复时间 |
| 不可逆性 | 是否能恢复及恢复条件 |
| 外部影响 | 其他成员、受保护对象、已有成果 |
| 机会收益 | 当前需求及未来发展优势 |
| 不确定性 | 证据、模型、概率范围及未知机制 |

任务失败不必然等于 Actor 损失，任务成功也可能有不可接受的副作用。一个普通运输单位如果携带唯一关键物品，损失意义可能远大于生产成本。Q17 已确认 Actor 重要性动态变化；是否需要独立等级及其计算方法仍为工程选择。

### 3.2 简化数字示例

假设游戏内两种方案成功概率均为 60%，成功收益为 100 个虚构效用单位，失败损失分别为 30 和 300：

```text
EV = p(success) × benefit − p(failure) × loss
Case A: 0.6 × 100 − 0.4 × 30  = 48
Case B: 0.6 × 100 − 0.4 × 300 = −60
```

仅说明相同概率下后果不同，不是固定评价函数。真实情形有多种结果、成功时的代价、非线性风险、概率未知和硬约束。正期望值不能自动批准禁止的行为；风险高也不等于规则禁止。

### 3.3 风险权责与提前下播

| 职责 | 后果相关工作 |
|---|---|
| L0 | 机制、代价、候选结果、可恢复性及依赖分析 |
| L1 | 任务价值、战略风险、可接受损失、保护政策 |
| L2 | 结合组织时态，在委托内安排参与者、资源和适用约束 |
| L3 | 在有效使命内选择局部方案、风险状态及应变 |
| L4 | 使用机制及即时观察落实意图，不擅改风险决策 |

如果所有风险都经 L4→L3→L2→L1 才能处理，L1 没有得到减负。应提前下播足以判断哪些后果可接受的语义，超出边界才升级。

```python
RiskEnvelope:
    id, revision, task_ref
    accepted_outcome_classes
    protected_subjects
    hard_constraints
    delegated_risk_choices
    resource_loss_limits?
    recovery_requirements?
    escalation_conditions
    evidence_policy, validity

ConsequenceAssessment:
    candidate_id, affected_subjects
    possible_outcomes, expected_task_effects
    possible_losses, recovery_requirements
    affected_commitments
    uncertainty, assumptions
    evidence_refs, observed_at, rules_version
    completeness
```

可以采用类别、区间、阈值或策略表达，不要求每个宿主计算准确概率。

```python
def assess_within_delegation(candidate, context, envelope, budget):
    estimate = L0.estimate_consequences(candidate, context, budget)
    if violates_hard_constraints(candidate, estimate, envelope):
        return REJECT_CANDIDATE
    if insufficient_evidence_for_required_risk(estimate, envelope):
        return NEEDS_EVIDENCE_OR_FEEDBACK
    if inside_delegated_risk(estimate, envelope):
        return ELIGIBLE_FOR_LOCAL_SELECTION
    return OUTSIDE_DELEGATED_RISK
```

拒绝候选不代表取消任务；应寻找其他合法候选。ACTOR-05 已允许获准的不可逆机制，不能仅因不可逆就交 L1 微操。L0 不批准风险、不分配资源、不修订任务。

### 3.4 游戏场景

L1 对容易补充的普通单位允许较高任务风险，对当前唯一生产能力或携带重要物品的资产明确保护要求。L2 据此组织参与者，L3 选择局部方案，L4 进行不妨碍有效推进的即时规避。普通单位发生新的重要依赖时，L2 重新核对组织事实和风险契约。Q17 确认动态重要性，具体保护表达、阈值与更新算法见 §14。

## 4. 跨层协作、例外反馈与副官模型（Q03、Q09–Q11）

| 异常 | 优先责任 |
|---|---|
| 局部路线、即时操作变化 | L4 在意图内处理 |
| 工具失效、候选地点变化 | L3 在使命内处理 |
| 公共资源不足、死亡、需要外部协助 | L2 |
| 改变战略、固定方案、超出既有风险政策 | L1/玩家 |
| MOD 未知机制、事实解释矛盾 | L0 提供核实工具，调用者保守处理 |

事实可直接进入 L2 OA，同时供 L3 更新局部计划，不必逐级转述。只有需要上级作出的决策才沿权责升级。

```python
ExceptionReport:
    report_id, source_role, source_actor?
    task_ref, mission_ref?, intent_ref?
    observation_refs, observed_at
    failed_or_threatened_condition
    actual_progress
    attempted_or_considered_local_options
    unresolved_constraint_or_risk
    expected_consequences
    requested_decision_or_assistance
    validity, revision_token

def handle_exception(owner, report):
    update_owned_state_from_evidence(owner, report)
    options = L0.suggest_resolutions(report, owner.authorized_view, budget)
    eligible = filter_within_existing_delegation(options, owner)
    if eligible:
        apply_choice_owned_by(owner, eligible)
        return HANDLED_IN_SCOPE
    preserve_valid_partial_work(owner, report)
    suspend_affected_work_when_required(owner, report)
    send_unresolved_question_to_responsible_authority(report, options)
```

此处是各职责复用的语义，不是一个拥有全部状态的中央异常管理器。L1 未回复时宿主和无关工作继续运行，未回复不等于扩权。

### 4.1 L2 是副官而非第二战略层

设计者明确 L2 可以思考、比较和调配，但不负责 L1 意义上的战略决策。L1 若指定工厂 A，L2 不擅换 B；若明确委托选择工厂，L2 可根据资金、容量、优先级安排。若缺钱必须开辟新收入方式，应报告 L1。

L0+L2 可在已有明确政策下长时间运行，正是预先决策带来的减负，不代表可以自行产生组织的新目的。

设计者提出的典型模式：L1 可由 Jev、LLM、人类等承担，L0、L2 主要使用代码化知识和管理工具。依 ARCHITECTURE §8.3、EXT-01，这是推荐的混合实现方式，并非禁止 L0/L2 接入模型的新不变量，也不要求某种技术具备意识才具有相应职责。

### 4.2 L0 给答案，调用者采纳

L0 可同时给出更快、更安全、更经济等候选及多目标分析。L1 可选择、组合，或提出顾问未枚举的新方案；L2–L4 在自己的委托内采纳相关结果。不需要每个局部顾问结果由 L1 挑选。

不同偏好不等于事实冲突。机制事实矛盾时，应核对规则身份、合法观察及证据，不以平均或多数票产生虚假事实。

## 5. 横向认知、协助与组织后备资源（Q04、Q05、Q13、Q15）

### 5.1 Team 是组织关系，不是信息隔离边界

L2 维护组织时态，包括队伍、成员、能力、任务、位置、进展、需求、可用资源和重要效果。L3 在授权范围内可以访问自己的 Team，也可以访问其他 Team 的相关信息，不需要为每个小组再建立一套独立认知系统。

例如游戏内火炮 Actor 的支援任务涉及 A、B 两支部队。若 L2 已委托选择支援对象，则 Actor 可根据相关任务、合法观察及 L0 顾问选择。如果任务固定支援 A，读取 B 的状态不赋予更改任务的权利。若 B 的情况需要调整组织安排，向 L2 反馈；战略取舍必要时由 L1 决定。

| 操作 | 权责 |
|---|---|
| 查询其他队伍的合法信息 | L3 通过授权 OA 查询 |
| 提供局部事实或避让通知 | 任务内合法交流，不获得指挥权 |
| 同一任务内协商配合 | L3 在有效 Team 和任务内自主 |
| 在已授权支援使命内选择支援对象 | L3，限委托选择范围 |
| 跨任务协助、成员调离、资源改派 | L2 |
| 改变支援战略或价值优先级 | L1/玩家 |

信息访问、局部协商、资源分派和实际控制分别授权。不能将跨队查询解释为任意跨任务调度。

### 5.2 按需提供协作信息

不要求每个 Actor 暴露全部计划和思考过程。L2 可利用现有任务账本与反馈提供必要摘要：

```python
ActorCoordinationView:
    actor_id, actor_generation
    active_mission_ref, team_ref
    granted_role_summary
    relevant_capabilities
    current_status
    available_or_committed_capacity
    relevant_intent_summary?
    predicted_effect_or_arrival?
    local_blockers?
    evidence_time, revision
```

意图摘要是可选字段，而非所有 Actor 必须发布的高频数据。局部避让可以依据合法感知和必要的通知完成，不必等待 OA 全量持久化。正式任务状态、资源变化和组织关系仍由 L2 管理。

缓存及摘要不能泄露超过调用者观察范围的信息，包括通过建议、排序及预测间接泄露。

### 5.3 L2 组织跨任务协助

设计者倾向由 L2 维护后备资源池，收到 L3 请求时决定哪个 Actor 适合协作。L3 说明所需效果和当前阻塞，而不是直接指挥其他任务的成员。

```python
AssistanceRequest:
    id, requester_actor
    requester_mission_ref
    required_effect, required_capability?
    constraints, location_or_scope?
    latest_useful_time?, urgency
    evidence_refs, impact_if_unresolved
    revision_token

def resolve_assistance(req, budget):   # L2-owned
    verify_current_requester_and_mission(req)
    deduplicate_or_link_existing_request(req)
    candidates = reserve_pool.eligible(req.required_effect)
    estimates = L0.compare_assignments(
        candidates, req, authorized_view, budget)
    selected = choose_within_current_policy(estimates)
    if selected:
        atomically_reserve_and_assign(selected, req)
        return COORDINATING
    if alternative_reassignment_allowed(req):
        return coordinate_valid_reassignment(req)
    retain_blocker(req)
    return report_or_request_L1_choice_if_needed(req)
```

原子分派表达管理一致性，不要求全局锁。若要调配已有任务的成员，L2 先安全处理原有承诺及交接，保持单一有效活动任务。重复请求不得重复占用成员。

不能因 L3 提出需要就认定需求已经批准；L2 要核对既有任务、授权和适用能力，必要时向 L1 请求战略取舍。

### 5.4 后备资源池

后备池可以是现有 L2 资源账本生成的视图，不一定是单独数据库、固定编制或新的智能层。

```python
ReserveEntry:
    resource_id, generation
    kind  # Actor / stock / facility capacity / time window
    supported_capabilities
    availability
    current_commitment_ref?
    applicable_grant
    protected_constraints
    owner_domain
    valid_at, revision
```

| 后备资源 | Minecraft | RTS |
|---|---|---|
| Actor | 可调配 BOT | 可调配单位 |
| 物资 | 备用工具、食物 | 可用资金、资源 |
| 设施容量 | 工作台、熔炉等可用容量 | 生产槽、维修能力 |
| 能力与时间 | 合格成员的可用工作窗口 | 运输、支援能力的可用窗口 |

扩展至物资、设施与时间属于工程推导。设计者直接提出的是后备 Actor 的组织方式。

后备不意味着无任务、无约束、任意自由行动。依 ACTOR-03，无专门任务的受托 Actor 处于能力适配的标准警戒。可被调配的已有承诺也必须按有效策略处理。

L1 可规定战略储备要求，L2 在委托范围内维护实际后备容量。不规定固定人数或百分比；预测产出不等于现有资源；后备的机会成本须由实验评价。

### 5.5 成员死亡及协作修复由 L2 管理

假设 A 提供材料，B 负责生产。A 死亡，L2 应依据合法 Host 事件更新成员、实际资源、预约与任务承诺（RES-03），核对受影响的组织依赖，并安排后备成员或调整工作计划。

```text
Host: Actor A lost
 → L2: reconcile member, reservation, inventory and task
 → L2: identify affected commitments
 → L2: choose eligible replacement or adjust schedule
 → L2: publish necessary assignment / status changes
 → L3: continue its own valid work
```

B 不需要知道死亡的完整经过，也不负责管理其他成员是否存活、是否补充。它需要的是与自身工作有关的信息，例如材料延期、替换协作者或任务修订。若 B 仍可执行其他合法局部步骤，应允许继续。

L2 即使不向所有 L3 广播死亡也应处理此事件；若死亡直接影响某个 Actor 的执行安全或前置条件，则提供必要的状态更新。处理迟到事件时关联 Actor 代次、任务身份及授权版本，避免错误释放新实例的资源。

## 6. 局部冲突消解：优先级、主动感知与先来者（Q06、Q14）

### 6.1 两条规则的适用范围

设计者以盲人与能看见道路的人相遇类比：能够先感知冲突的一方可以主动提醒并避让，不必等双方同时认识到问题。

- **瞬时行动冲突**：按任务优先级处理；同级时，先意识到冲突的一方主动通知对方并避让。
- **排他资源竞争**：同等条件下先来者优先；后来者可调整自己当前任务中的工作顺序，不必原地等待。

两者不可混同。先感知者避让并不是先申请者失去资源；先来者优先也不是先发现问题者获得控制权。对于有效预约、不可逆操作及受保护对象，高优先级并不赋予自行抢占的权力。需要改派时由 L2 处理。

### 6.2 Minecraft 窄通道场景

| 情况 | 行为 |
|---|---|
| A 优先级高于 B | B 在合法可行时让行 |
| B 优先级高于 A | A 在合法可行时让行 |
| 同级，A 先发现 | A 通知 B 并主动避让 |
| 同级，B 先发现 | B 通知 A 并主动避让 |
| 无法避让、优先关系不明 | 在现有权限内保持安全状态并反馈 |
| 持续拥堵、局部方法反复失败 | L2 管理共享容量或工作时序 |

即使只有一方感知冲突，该方仍可实施自身获准的避险。通知对方前进只是局部协作信息，不是直接控制对方；对方仍核对真实空间、当前意图及授权。

### 6.3 同时感知与异步竞态

如果双方几乎同时发现冲突，或各自认为自己先发现，简单让行可能产生反复振荡。稳定决胜机制属于工程补充，并非已经冻结的设计者答案。

```python
YieldNotice:
    interaction_id
    sender_actor, actor_generation
    active_mission_ref
    observed_conflict, observed_at
    effective_priority
    proposed_local_resolution
    valid_until

def resolve_local_interaction(self, other, observation):
    if not mechanisms_conflict(observation):
        return CONTINUE
    if not sufficient_current_priority_evidence(self, other):
        return safe_local_avoidance_or_feedback()
    if self.priority != other.priority:
        yielding = actor_with_lower_priority(self, other)
    elif first_detector_is_established(observation):
        yielding = established_first_detector(observation)
    else:
        yielding = stable_tie_break(self.id, other.id, interaction_id)
    notify_relevant_peer(yielding, interaction_id)
    if yielding == self:
        return choose_authorized_yield_motion_or_report()
    return proceed_only_if_currently_feasible_and_authorized()
```

实际实现可以使用稳定 Actor ID、有效通行令牌或 Host 顺序作为决胜条件，但需要约定同一交互身份和失效规则。不同本地时钟不能证明谁最先感知；未能建立双方共同认可的通行条件时不能盲目前进。

L4 能利用 L0 处理瞬时避碰时，L3 不必介入每一步；涉及局部目的、风险或材料变化时报告 L3；涉及持续通行和跨任务预约时由 L2 编排。

### 6.4 共享设施与工作顺序

A、B 同时需要一处确实排他的设施。已有合法预约优先于无预约的新申请；在同优先级、同资格且无其他限制时，按 L2/Host 确认的有效顺序安排。

```python
def on_facility_unavailable(mission, facility):
    report_observation_if_new(facility)
    ready = L0.find_other_ready_local_conditions(
        mission, authorized_view, bounded_budget)
    if ready:
        choose_alternative_step_serving_same_mission(ready)
    else:
        request_capacity_or_wait_with_valid_reason()
```

后来者可以准备材料、运输已获准的物资、验证其他前置条件，但不可擅自取得独立组织任务。若实际设施支持多人同时使用，不应虚构排他锁。

### 6.5 先来者优先不能单独保证无死锁

| 问题 | 例子 | 候选工程保护 |
|---|---|---|
| 死锁 | A 持 X 等 Y，B 持 Y 等 X | L2 检测等待依赖，合法释放、重编排或多资源一致预约 |
| 活锁 | 两人反复互相让路 | 稳定决胜、进展检测、有界重试 |
| 饥饿 | 低优先任务长期无资源 | 监测等待，在现行政策内公平调配 |
| 振荡 | 局部判断反复覆盖原意图 | 持续使命、条件失效、适当滞回 |
| 级联阻塞 | 共享设施失效造成多个任务受阻 | L2 依赖追踪、共享解阻、后备资源 |

这些是对 Q14 的工程补充，不声称简单先到规则已经解决全部分布式问题。不得为公平性自行改变 L1 的固定战略优先级。L0 提供检测、估算和候选解法；状态管理者负责采取措施。

## 7. Task Queue 与世界效果关系（Q07、Q08、Q09）

### 7.1 不仅是资源竞争，也有世界效果冲突

| Task A | Task B | 关系 |
|---|---|---|
| 畜牧业保留繁殖动物 | 捕猎同一动物 | 效果冲突 |
| 建立农田 | 在同一区域挖掘 | 空间及效果冲突 |
| 建立围墙 | 清理通路 | 可能抵消，也可能经编排互补 |
| 生产单位 | 出售相关工厂 | 设施与任务依赖冲突 |
| 建立工作台 | 制作工具 | 共享前置条件 |
| 探索矿区 | 采矿、运输 | 信息与效果互补 |

设计者强调，一个动物实体不可能既被保留用于畜牧业又被杀死。L2 应利用持久化信息、Task Queue 及 L0 工具发现这种问题。

Queue 本身仍只是承载待处理任务或工作的容器；持久承诺、条件、资源、影响范围与验收属于 Task 及组织账本。无需把全部任务塞入一个全局关系图。

### 7.2 通用关系与效果描述

| 关系 | 含义 |
|---|---|
| Independent | 在当前信息及范围内无相关影响 |
| Dependency | A 提供 B 所需条件 |
| Complementarity | A 的效果提高 B 的收益或效率 |
| Competition | A、B 需要同一有限容量 |
| Conflict | A 的效果破坏 B 的目标或持续条件 |
| Unknown | 当前证据或机制不足 |

关系可能有方向、范围、时间，同时成立多种。两个任务可以共享同一设施又竞争其容量。未知不能写成无冲突。

```python
EffectFootprint:
    required_conditions
    predicted_effects
    maintained_conditions?
    affected_subjects_or_regions
    required_capacity
    possible_side_effects
    time_window
    evidence_and_uncertainty

RelationAssessment:
    subject_a_ref, subject_b_ref
    relation_types, affected_condition, affected_scope
    evidence_refs, applicable_time
    possible_resolutions, uncertainty
    based_on_revisions
```

持续条件可以表示有效政策要求保留繁殖动物、农田或指定设施。其来源、作用域和有效期需要明确；不能让已完成的任务永久锁住所有相关世界对象。以上字段属于建议实现。

L0 的规则注册提供条件、效果、互斥和组合机制；可向任何层提供关系分析工具，但不修改调用者的状态。

```python
relation = L0.analyze_relation(a, b, authorized_context, budget)
```

L2 用于组织任务关系，L3 用于自身局部计划，L4 用于操作互斥和组合。

### 7.3 L2 调配而非替 L1 改战略

```python
def reconcile_task_relations(changed_task, budget):  # L2
    related = task_index.query_relevant(
        changed_task.affected_scope,
        changed_task.dependencies,
        changed_task.resource_keys)
    for other in bounded(related, budget):
        relation = L0.analyze_relation(
            changed_task, other, organization_view, remaining_budget())
        if relation.is_unknown:
            record_uncertainty_and_required_checks(relation)
            continue
        options = L0.suggest_resolutions(relation, organization_view)
        valid = filter_by_L1_decisions_grants_and_commitments(options)
        if valid:
            coordinate_within_delegation(valid)
        elif relation.requires_action:
            preserve_progress_and_report_unresolved_choice(relation)
```

这是按相关变化触发的思路，不是所有 Task 每 Tick 两两计算。发现未知关系时按实际后果要求验证或阻塞，不能自动当作安全。

畜牧场景中，若 L1 已规定繁殖保留条件，L2 可协调其余合法捕猎对象、时间及成员；若食物不足而只有保护对象可供选择，且没有既有委托解决冲突，则向 L1 报告短期食物需求与长期生产之间的战略取舍。不能因局部高评分自动取消保护。

依 DEC-02/03，若 L1 已明确指定任务顺序或对象，L2 不擅改；若已明确委托组织编排，则可以先解决低优先级的共享前置任务，使多个高优先级任务能够推进。这是副官的组织工作，不是新战略。

### 7.4 一次行为产生多重收益

设计者认可 L2 根据 L0 建议协调多效果行为。例如合法采集产生物资，又清理出另一个任务需要的空间；道路服务多个运输任务；探索情报为多个 Actor 提供优势。

须区分共享条件与消耗型资源：一座容量足够的工作台可以同时满足多个任务的前置条件；同一个铁锭不能同时交付两项独立的消耗承诺。

```python
def consume_observed_effect(event):
    evidence_store.append_once(event.id, event)
    reconcile_actual_stock_once(event)
    for task in relevant_acceptance_queries(event):
        update_verified_conditions(task, event)
    reconcile_reservations_without_double_spending()
```

同一真实事件可具有多个分别验证的效果，保留其因果来源。未确认效果不能作为已完成，历史事实、库存、预测和组织承诺必须区别。

## 8. 多 L2 分域管理与统一 L1（Q12、Q15）

设计者允许在某些场景设置多个 L2，例如 VERA20K 生产管理与战斗管理。L1 则倾向一个统一决策权威，可在内部抽象不同决策专家；尚未遇到需要两个独立 L1 的场景。

```text
             L1 / Unified decision authority
        (economic, military, development experts)
                       /          \
          L2 production            L2 combat
          orders / assets         teams / commitments
                       \          /
           Authorized OA, ownership, handoff
                         |
             Independent L3 / L4 work

L0: shared rule and advisory tools, invoked by each role
```

这不增加逻辑层，不规定不同进程或线程。多个专家可提供不同判断，重叠决策范围仍有明确最终决策。多个独立 L1 的仲裁模型未冻结。

### 8.1 分域不等于重复拥有资源

同一排他资源在同一时段只有一个有效分派者或所有者（CONTRACTS §1.2、RES-01）。多个 L2 可查询共享资金、成员和任务，但不得分别把同一份资源独占分派。

```python
ResourceOwnership:
    resource_key, generation
    owning_management_domain
    current_allocation
    current_authority_epoch, revision

def handoff_resource(request):  # L2 management boundary
    verify_current_owner_and_grant(request)
    confirm_target_domain_and_effective_scope(request)
    reconcile_inflight_operations_and_reservations(request)
    transfer_effective_ownership_at_defined_boundary(request)
    publish_relevant_update()
```

可以用分区账本、事务接口、串行管理入口或等价机制保证一致性。不能因此建立拥有全部生产、战斗、L3 局部计划和 L4 细节的中央控制器。

### 8.2 Q15 的权责解释

设计者回答：“是否协作由L2分配，L1决策。”

本文按以下语义落实：

- L1 决定战略目的、是否采用需要协作的组织方案以及可接受的代价。
- L2 在既有决策及授权内分配参与者、任务、资源、后备及工作时序。
- L3 在唯一活动任务内自主开展合法队内配合。
- L4 负责执行意图内的具体时序、让行和机制组合。

不要求每次局部避让或已经委托的支援对象选择都请求 L1；也不允许 L3 绕过 L2 改派跨任务成员。

## 9. 异步协作与相关性驱动计算

### 9.1 允许人类反应时间式的信息差

沿用 RM-003 §7 和 RM-004 §11。Actor A 取走物品后，B 仍可能根据稍旧的合法观察前往箱子。这不必然是 B 的智能错误，但实际取用必须核对当前预约和 Host 状态。

| 时刻（虚构） | 事件 | 处理 |
|---:|---|---|
| 0 ms | A、B 合法读取库存快照 | 均可规划 |
| 7 ms | A 取得有效预约 | 排他容量已分配 |
| 10 ms | A 实际取用 | 记录原生效果 |
| 15 ms | B 基于旧快照提交申请 | 核对当前容量，拒绝或调整 |
| 20 ms | OA 更新相关记录 | 无关工作继续 |

允许观察滞后，但不允许旧授权复活、重复占用、重复记账、泄露受限信息或破坏宿主模拟一致性。局部让行通知应有时效；不能把旧通知当作道路一定安全的证据。

### 9.2 只计算真正相关的关系

20,000 个 Actor 若建立全员无序两两关系，潜在边数为：

```text
N × (N − 1) / 2 = 199,990,000
```

若每个 Actor 平均只跟踪 8 个相关对象，则有向关注记录为 160,000；若全部互惠，对应无序边为 80,000。计数口径需要一致。这只是关系规模的算例，不是实际通信量或性能证明。

建议利用任务、局部空间、资源键、设施容量、依赖和影响范围筛选相关关系。热门设施、高密度区域和全局依赖可能产生大量真实关联，不能保证所有情形都是线性成本。

Q15 确定的是 L1/L2 的协作权责。相关性索引、选择性通知、缓存和有限邻域是本文的工程候选，不是设计者已指定的固定算法。

```python
def process_relevant_change(event, work_budget):
    publish_authorized_observation(event)
    affected = owner_local_index.match(event)
    for item in bounded(affected, work_budget):
        mark_dirty(item)
    schedule_owner_work_without_blocking_host()
```

L2 更新组织依赖，L3 更新自身受影响的局部条件，L4 及时处理即时冲突，L0 按需提供分析。消息队列应区分控制修订、事实效果、协调工作、查询及临时通知，避免低优先级计算永久阻塞撤权或真实效果处理。

## 10. 工程组件与反模式

| 参考组件 | 归属 | 输入与输出 |
|---|---|---|
| ConsequenceAdvisor | L0 | 授权上下文、候选、预算 → 后果与不确定性 |
| RelationAnalyzer | L0 | 条件、效果、范围 → 关系及候选解法 |
| MechanismConflictTools | L0 | 规则、状态、请求 → 操作互斥及组合 |
| OrganizationStore | L2 | 合法证据、L1 修订 → 共享认知 |
| Task/Reservation/Dependency Ledger | L2 | 有效任务与资源变化 → 承诺、分派及依赖 |
| Reserve/Assistance Coordinator | L2 | 请求、可用资源 → 合法编排 |
| ActorRuntime | L3 | Mission、OA、反馈 → 持续局部意图 |
| ExecutionRuntime | L4 | Intent、执行状态、感知 → 操作与效果 |
| NativeCommandGate | Host 边界 | 提案、当前权限和状态 → 原生准入 |

名称为参考，不要求增加所有组件，优先复用 RM-004 的现有实现。不可复制一套平行控制链。

### 10.1 反面示例

```python
def tick():
    for actor in all_actors:
        read_every_other_actor_plan(actor)
        if actor.mission == "mining":
            resolve_hunger_and_combat_and_path(actor)
        elif actor.mission == "farming":
            resolve_hunger_and_combat_and_path_again(actor)
        choose_global_priority_and_reassign(actor)
        issue_commands(actor)
```

问题不是存在 `tick()`，而是它同时拥有战略取舍、组织管理、个体自治、执行过程和所有可变状态，并随玩法扩展持续增加专项分支。

```python
def runtime_step():
    ingest_legal_events_with_budget()
    advance_native_safe_execution()
    schedule_affected_actor_work()
    schedule_organization_updates_and_coordination()
    request_L1_decision_only_when_needed()
```

运行时只负责编排，不直接决定玩法。避免 `Context` 将全部可变对象暴露给各层。关系分析、风险分析按需调用并设置实际预算。

### 10.2 现有项目的最小迁移建议

先固定可运行基线、检查真实调用和写状态路径，选择矿道让行、工具短缺、工作台依赖等小场景进行纵向验证。确认当前使命不会被临时行为覆盖，L4 能被至少两种玩法复用，跨任务协助通过 L2 有效分派，效果冲突不依赖中央的具体物品专项分支，且 Host 不等待高层推理。

新增同语义机制优先通过 L0 注册及必要宿主适配扩展。不要先全面重写再验证，也不要单凭文件行数、类数、测试数量或较低 CPU 宣称解耦与性能提升。

## 11. 参考场景与验收

以下新增场景编号 R5-Sxx，以免与 RM-004 的 S01–S14 混淆。全部为 UNTESTED；场景中的游戏动作及效果依具体 Host 规则确认。可先做确定性契约测试，再进行真实宿主测试。

### R5-S01 — 射击委托颗粒度

初始：相同 L3 使命及执行能力，分别下播射击、射击期间禁止移动、原地射击。注入不同机制互斥和固定工具参数。

验收：L4 只在合法剩余空间内组合操作；禁止射击时移动不误禁获准的前期准备；原地与指定武器约束不被局部评分覆盖；保持唯一活动任务。

### R5-S02 — 采矿中的任务内需求

初始：宽泛采矿使命，出现饥饿、背包满、工具损坏、黑暗和危险。注入获准与未获准的补给、战斗和地形操作。

验收：L3 自行解决合法前置条件并恢复采矿；不逐项请求 L1；禁战时不新增攻击命令；需要外部协助时由 L2 编排。

### R5-S03 — 相同成功概率，不同失败后果

初始：可替代单位与关键资产具有不同风险契约，任务候选具有相似成功概率。注入携带物资、依赖变化、风险估计不确定及政策撤销。

验收：区分个体和组织损失，不仅根据生命值或造价；风险契约约束局部选择；已获准不可逆机制不被一律禁止；不用每次请示 L1。动态价值模型另列 Q17 研究，不作为现行必需实现。

### R5-S04 — 异常升级与条件式减负

初始：L4 方法失败，L3 有替代方案；第二轮需要共享资源；第三轮必须改变固定约束。

验收：分别由 L3、L2、L1/有权主体处理；提供观察、实际进度和待决定事项；未回复不自动扩权；Host 和无关任务继续。

### R5-S05 — 跨 Team 查询与支援

初始：支援 Actor 可以查询 A、B 队。分别测试固定支援 A 与明确委托选择 A/B。

验收：允许合法跨队认知；固定对象不擅换；委托范围内自主选择；改派属于 L2；不泄露超出观察范围的信息。

### R5-S06 — 后备资源池和协助请求

初始：L3 提出协助请求，L2 有多个不同能力的后备 Actor。注入并发、重复、过期请求、撤权及后备不足。

验收：有效成员才可分派；无重复占用；保持单一活动任务；后备不足则合法重编排或报告；L3 不直接指挥其他任务成员。

### R5-S07 — 窄通道避让

初始：不同或相同优先级的 A、B 在排他通道相遇。注入先感知、同时感知、通知延迟及无可行让行空间。

验收：合法情况下优先保障高优先级；同级先感知方通知并避让；同时发现时有可记录的稳定决胜或反馈，不无限振荡；通知不代替当前感知与准入。

### R5-S08 — 共享设施竞争

初始：同级任务申请真实排他设施，其中一个已合法占用；后来者有其他可执行条件。

验收：不擅自抢占；尊重有效先到顺序；后来者可在同一使命中调整步骤；支持并行的设施不虚构锁定需求。

### R5-S09 — 畜牧业与捕猎冲突

初始：两项合法 Task 可能作用于同一动物实体，繁殖保留政策有效。注入资源不足、替代对象出现、旧观察及政策修订。

验收：L2 利用持久任务和事实识别效果冲突，L0 提供建议；不同时承诺不可并存的效果；不自行取消固定保留政策；战略取舍上报 L1。

### R5-S10 — 一个行动产生多重效果

初始：真实行为产生可共享条件及可消耗物资。注入重复投递、部分效果未确认。

验收：共享条件可供多个任务引用，消耗物资不重复分派；未证实效果不计完成；原生因果与验收可追溯。

### R5-S11 — 多 L2 资产交接

初始：生产与战斗域均可合法查询资源，新单位生成后需要交接。注入并发申请、迟到消息、撤权和在途效果。

验收：同一排他资源无重叠分派；生产数、存活数、可用数及已分配数分开；旧控制失效；各域可独立工作；战略取舍依 L1。

### R5-S12 — 成员死亡与依赖修复

初始：A 提供材料、B 生产、C 为候选后备。注入死亡、资源掉落、B 有其他可执行工作、事件迟到。

验收：L2 核对实际状态并修复依赖；B 不负责组织补员；必要更新可达；不能继续则保留已确认成果，旧身份不得复活。

### R5-S13 — 死锁、活锁与饥饿

初始：多个任务竞争 X、Y 并共享设施。注入循环等待、反复避让、长队列和设施失效。

验收：检测持续无进展；采用获准的释放、局部重排或组织修复；无法解决则报告；不得自行改变 L1 的固定战略优先级。

### R5-S14 — 多顾问与副官管理

初始：L0 提供成本、风险、收益不同的候选，L1 选择；第二轮 L1 提出候选集之外的新方案。

验收：L0 不限制合法开放查询，不创建实际任务；L1 持有战略选择权；L2 在委托内编排；事实矛盾和价值差异可辨别。

### R5-S15 — 异步、大规模及协调成本

初始：相同规则、地图、种子、授权及负载，对比合理基线与采用相关性索引、局部协调的实现。规模按宿主能力递增，必要时包括 20,000 逻辑 Actor。

注入 L1 延迟、L0 超预算、OA 旧快照、撤权、热门资源和队列积压。验收：独立合法工作不中断；旧授权不复活；无不必要的全局无界两两扫描；共同记录实际成果、正确性、通信和计算成本。

```python
revoke(actor)
deliver_late_coordination_result(old_epoch)
assert no_new_native_admission_from(old_epoch)
assert observed_effects_are_reconciled_without_double_counting()
```

### R5-S16 — 跨宿主迁移

用真实 VERA20K/SC2 生产、资源、移动与支援机制替换 Minecraft 场景，或用计算机多 Agent 的文件、工具与构建依赖验证。

验收：复用权责、关系及能力契约而非复制 Minecraft 专项判断；宿主限制如实记录；不以形式分层代替运行证据。

## 12. 与冻结规范的关系及研究评价

| 场景 | 主要相关不变量 |
|---|---|
| R5-S01–02 | DEC-02、ACTOR-02/04/05、EXEC-01/02、AUTH-02 |
| R5-S03–04 | DEC-03、ACTOR-05、EXEC-02/03、TASK-02/03 |
| R5-S05–06 | AUTH-05、KNOW-03、RES-01、ACTOR-01/04/05 |
| R5-S07–08 | AUTH-02/03、RES-01、ACTOR-04、EXEC-01/03 |
| R5-S09–10 | DEC-02/03、RES-01/04、EFFECT-01/02 |
| R5-S11–12 | LAYER-01/02、RES-01/03、TASK-01/03、AUTH-04 |
| R5-S13 | TASK-02/03、RES-01、EXEC-02/03 |
| R5-S14 | KNOW-01/02/03/04、DEC-01/02/03、EXT-01 |
| R5-S15–16 | ASYNC-01/02/03、AUTH-04/05、EXT-01 |

这只是相关性索引，不将新增避让算法、风险函数或后备数据结构纳入 v1.0 MUST。原文件规定强度优先。

### 12.1 研究假设及反例

| 假设 | 支持证据 | 削弱假设的结果 |
|---|---|---|
| H5-1 委托颗粒度匹配可减负 | 必要决策与请示减少，原任务保留，无越权 | 误解委托增多、恢复变差 |
| H5-2 后果感知改善风险分配 | 关键资产无谓损失降低，合理高风险任务仍推进 | 预测成本高、保护错误或过度保守 |
| H5-3 局部避让减少协调负担 | 局部冲突解决率提升，等待与重复消息下降 | 活锁、拥堵、高优先任务延迟增加 |
| H5-4 L2 后备及依赖管理改善协作 | 重复劳动降低、成员损失后恢复较快 | 后备机会成本过高、调度成瓶颈 |
| H5-5 分域与相关性计算提高规模适应性 | 相同成果下尾延迟和协调成本下降 | 跨域资源争用及修复抵消收益 |

对照组应允许合理局部避碰、数据驱动机制和任务管理，不能故意使用低劣实现。设计者答复及伪代码都不证明上述假设。

### 12.2 评价指标

| 指标族 | 示例 |
|---|---|
| 个体自洽 | 临时行为后目标丢失、非法任务切换、有效恢复率 |
| 冲突 | 重复占用、互斥提交、任务效果被抵消、局部无进展 |
| 组织效果 | 真实交付、有效劳动、重复劳动、共享解阻时间 |
| 后果 | 按预先定义的资产类别记录损失、恢复与任务收益 |
| 协作修复 | 成员退出至重编排时间、相关任务恢复率 |
| 决策负担 | 必要升级、重复请示、L1 工作量及响应时间 |
| 实时性 | 主线程耗时、各职责 CPU、p95/p99、有效信息年龄 |
| 通信 | 消息数与字节、通知范围、查询成本、过期率 |
| 公平与进展 | 最久等待、饥饿、活锁、积压 |
| 扩展性 | 新能力注册、原生适配、通用核心改动与回归 |

固定实验条件、版本、初始状态、观察授权、风险策略和硬件预算，定义分母、采样及停止条件。任务占用率不等于有效劳动率；压制异常报告不能算减负；单纯停止更多任务不能算冲突优化。C0、C1、C2 与 E1/E2 证据级别分别记录。不能以胜率、低 CPU 或产出抵消权限违例。

## 13. 设计者 Q01–Q15 答复索引

| 问题 | 已明确方向 | 本文 |
|---|---|---|
| Q01 | 下播颗粒度与自治自洽；L4 遵守显式限制，宽泛请求允许合法准备及组合 | §2 |
| Q02 | 采矿等使命内自主处理进食、战斗、治疗、运输、探索、火把等合理行为 | §2.4 |
| Q03 | 意外超界反馈，结合任务后果、重要性及可替代性；减少层层微观请示 | §3–4 |
| Q04 | L2 持久化信息，L3 可授权跨队伍查询 | §5.1 |
| Q05 | L2 决定协助分派，倾向后备资源池 | §5.3–4 |
| Q06 | 任务优先级；同级先感知者主动通知并避让 | §6.2 |
| Q07 | L1 决策，L2 结合持久化信息与 Task Queue 发现效果冲突 | §7 |
| Q08 | L2 依据 L0 建议协调多个任务的有效成果 | §7.4 |
| Q09 | L2 是副官；L1 指定则不擅改，委托范围内可调配；L1 可由 Jev、LLM、人类承担 | §4.1 |
| Q10 | 充分信任的 Actor 可获较大自治，超界异常则反馈 | §2、4、14 |
| Q11 | L0 提供多个答案，L1 可选择或提出新选择，L0 不决定 | §4.2 |
| Q12 | 允许多 L2 分域管理；倾向统一 L1，内部可有专家 | §8 |
| Q13 | L2 处理死亡与协作修复，不让 L3 监控整个组织 | §5.5 |
| Q14 | 同等条件先来者优先，后来者可调整任务内顺序 | §6.4–5 |
| Q15 | L1 决策，L2 分配协作 | §8.2、9 |

原答复优先于助理此前未获确认的提案。特别是不把 Q01 写成已确认的多 Intent 数据结构，不把 Q05 写成已批准绕过 L2 的跨任务直接协商，不把 Q12 写成已冻结多个独立 L1 的仲裁模型。

## 14. 后续设计确认 Q16–Q18（2026-12-20）

本节取代首稿的三个开放问题。设计者已明确方向；算法、参数和接口仍属工程参考，不改变冻结 v1.0。相关延伸见 RM-006（默认工作）和 RM-008（经验分析）。

### Q16：由 L0 提供能力结论，L2 动态调整委托

设计者明确：能力/可靠性判断的依据由 L0 分析得出，而不是让 L2 重复实现领域判断。L2 可动态调整任务与委托颗粒度，并承担实际分派责任。完成任务的 Actor 不应长期发呆；退路/后备行为应显式提供，或存在已授权的基本生存状态。

```python
assessment = L0.assess_actor(actor, mission, authorized_view)
delegation = L2.select_valid_delegation(assessment, existing_policy)
L2.revise_assignment(actor, delegation)
```

L0 提供依据、估计和候选，不自行修改 Grant。L2 可在上游权责内采纳、调整；不能因信任高而取得新的玩家权限。分析不确定时保留明确原因。对表现不佳者应优先诊断能力、资源、环境、任务或工具问题（Q30），而非直接降级为永久低信任。默认生存及发展工作须有有效策略；若要扩大冻结 ACTOR-03 的标准警戒范围，见研究变更提案。

### Q17：Actor 重要性动态变化

设计者确认重要性不是一成不变的。L0 根据 L2 提供的当前事实与依赖分析后果；L2 依既有战略风险政策更新有效编排或保护要求。普通 Actor 携带唯一任务物品、成为共享能力唯一提供者时，其损失意义可显著增加；交付或依赖解除后也可下降。

不强制采用统一标量价值或固定保护等级；允许分类、约束或后果向量。实际后果不明确时不得虚构概率。L2 不借动态保护改变 L1 的战略价值取舍。

### Q18：明确协作终止条件

协作者应当获知显式的结束条件，可同时列出成功、失败、无法继续等情形。L2 建立、维护和终止组织关系；L3/L4 反馈实际状态。终止协作不自动删除来源 Task 或取消其他成员的有效工作。

```yaml
collaboration:
  purpose: support_assigned_team
  termination:
    any_of:
      - verified_success
      - confirmed_failure
      - no_longer_feasible
      - authorization_revoked
  on_end: reconcile_and_reassign_under_current_policy
```

暂时受阻与已确认无法继续必须区分。退出后停止旧协作的新命令，核对在途效果和资源，再按当前授权安排后续任务或默认警戒。旧通知不得复活已结束关系。

### 14.1 补充验收（UNTESTED）

- R5-S17：同一 Actor 在不同任务或证据条件下获得不同委托；L0 只返回分析，L2 合法修订；任务结束后采用有效后备行为，不空转、不隐式扩权。
- R5-S18：普通 Actor 获得唯一关键资产后风险约束随已授权政策调整；资产交付后重新核对；迟到结果不覆盖当前保护限制。
- R5-S19：分别注入协作成功、失败、不可继续及撤权；确认结束条件传播、资源结算和旧关系失效。

风险阈值、具体可靠性算法、后备比例、结束判定实现及跨域事务机制仍需验证。

## 15. 与相关研究的关系

以下是此前讨论涉及且本轮重新核实公开摘要、出版信息或研究项目说明的文献。用于发现研究问题，而非声称 SkyLyn 是这些理论的实现、优于它们或已经得到数学证明。本轮没有进行全文系统综述。

1. Levesque, H. J., Cohen, P. R., & Nunes, J. H. T. (1990). *On Acting Together*. AAAI-90. https://www.sri.com/publication/on-acting-together/  
   联合行动研究强调共同努力的整体状态不能仅由同时发生的个体行动代替。对 SkyLyn 的启发是明确组织依赖及协作失效的管理责任；SkyLyn 将成员编排和组织修复交给 L2。
2. Grosz, B. J., & Kraus, S. (1996). *Collaborative Plans for Complex Group Action*. Artificial Intelligence, 86(2), 269–357. https://doi.org/10.1016/0004-3702(95)00103-4  
   SharedPlans 讨论复杂协作、部分知识和共同计划。SkyLyn 可借鉴局部认知与共同目的关系，不要求把完整组织计划复制给每个 L3。
3. Tambe, M. (1997). *Towards Flexible Teamwork*. Journal of Artificial Intelligence Research, 7, 83–124. https://doi.org/10.1613/jair.433 ; https://arxiv.org/abs/cs/9709101  
   STEAM 关注团队进展、协作修复及选择性通信。SkyLyn 可据此研究如何减少无关通信、重复监测以及成员失效后的修复负担。
4. van den Berg, J., Guy, S. J., Lin, M. C., & Manocha, D. (2011). *Reciprocal n-body Collision Avoidance*. In Robotics Research, Springer Tracts in Advanced Robotics. ORCA 项目：https://gamma-web.iacs.umd.edu/ORCA/  
   ORCA 在特定运动模型与假设下提供局部互惠避碰方法。SkyLyn 的任务优先级、主动感知方避让属于设计者提出的组织约定，不能直接声称享有 ORCA 的数学保证。

后续可考察多机器人任务分配、多智能体规划的条件效果关系、分布式死锁与饥饿，以及多 Agent 软件任务一致性。不能据上述背景断言本架构的学术新颖性、普遍有效性或优越性。

## 16. 研究原则工作索引

继承 RM-001–003 的 P01–P17 及各自确认状态。以下为建议编号，不加入 INVARIANTS，不自动成为新 MUST。

| 编号 | 工作名称 | 核心含义 |
|---|---|---|
| P18 | 颗粒度驱动的委托自洽性 | 上层明确需控制的部分，下层承担合法剩余空间 |
| P19 | 后果感知自治 | 理解任务成功失败对个体及组织的意义，提前传递风险边界 |
| P20 | 组织认知与协作分派 | 授权跨队认知，L2 管理组织依赖与协助，L1 战略决策 |
| P21 | 优先级与主动避让 | 局部冲突依据优先级和主动感知；同等资源竞争尊重既有顺序 |
| P22 | 任务效果相容与互补 | 根据任务、持久信息及机制识别冲突和共享收益 |
| P23 | 分域管理与权责一致 | 多 L2 可分域，但排他资源的有效分派边界明确 |
| P24 | 最小必要协调（工程候选） | 相关工作按需协调，局部解决优先，必要时升级；效果须验证 |

## 17. 给其他开发 Agent 的工程基线

开发 Agent 应完整阅读 v1.0、RM-001–005。RM-005 不是要求为每种玩法增加冲突处理器，而是要求说明现有职责、状态、机制与通信如何支持自洽及协作。

```yaml
project: TBD
host_and_rules_version: TBD
spec_version: "1.0"
delegation:
  L1_to_L2: {fixed: TBD, delegated: TBD, acceptance: TBD}
  L2_to_L3: {mission: TBD, local_choices: TBD, grant: TBD}
  L3_to_L4: {intent: TBD, operation_constraints: TBD}
consequences:
  policy_owner: L1_or_player
  management_owner: L2
  advisor: L0
  uncertainty_and_escalation: TBD
cooperation:
  organization_view: TBD
  team_local_coordination: TBD
  cross_task_assistance_owner: L2
  reserve_and_handoff: TBD
  local_yield_and_resource_wait: TBD
task_relations:
  required_conditions: TBD
  affected_scope: TBD
  effect_and_dependency_analysis: TBD
  evidence_and_accounting: TBD
runtime:
  management_domains: TBD
  resource_ownership: TBD
  relevant_change_index: TBD
  stale_result_policy: TBD
  budgets_and_host_gate: TBD
validation:
  C0: []
  C1: []
  C2: []
  E1_E2: []
open_design_questions: []
```

审查时回答：

- 上层是否下播明确决策而不是将未决定的价值取舍甩给下层？
- 固定约束与委托选择是否使用共同契约，是否存在隐式扩权？
- L3 局部需求与 L4 动作是否持续服务唯一活动任务？
- L0 是否只提供事实、估计、工具和候选？
- 风险判断是否考虑实际任务及资产依赖？
- L2 是否通过 OA、Task、资源、后备及依赖管理发现冲突并修复协作？
- 局部避让能否避免全局调度，资源竞争能否遵守真实预约？
- 信息、分派和行动权限是否独立？异步结果是否重新核对？
- 新增能力是否需要修改无关层、重复行为或扩展上帝对象？
- 是否有实际运行路径、真实效果和性能/协作成本的可复验证据？

先交付实际调用路径、拥有状态及写入入口，再提出最小必要修改和验收计划。Q16–Q18 的设计方向已确认，见 §14；参考算法不自动成为强制实现。

## 18. 来源、版本与交付边界

内部依据：研究主仓库 `README.md`、`AGENTS.md`、`ARCHITECTURE.md`、`CONTRACTS.md`、`INVARIANTS.md`、`CONFORMANCE.md`、`PROVENANCE.md`；RM-001–004；设计者关于 VERA20K、Minecraft、L0 机制及 L2 OA 的讨论，以及本轮 Q01–Q15 的原始答复。

本轮重新核对上传仓库冻结四件套的 SHA-256，与 `PROVENANCE.md` 一致：

| 文件 | SHA-256 |
|---|---|
| ARCHITECTURE.md | `17ab1a9fdcc5ba8a4ab89180f4ede3d5901c527ffd5876fe7ff868303542ef10` |
| CONTRACTS.md | `578ecaf1c524c2832f98a93948e6fedf3800184d40f4f5a62dc08a8b86779e3d` |
| INVARIANTS.md | `10d717bec813826748f619cc89126a95e6729150e742a8b5cfe336f276ecc6af` |
| CONFORMANCE.md | `3f2c383e932b026a8b81edb2af216161a25d5413f0e7547421402976223502eb` |

相关条款主要包括 ARCHITECTURE §§3–8、CONTRACTS §§1–8，以及 AUTH、KNOW、DEC、TASK、RES、ACTOR、EXEC、EFFECT、ASYNC、EXT 系列不变量。

本文为中文研究及工程参考稿，建议放入 `docs/note/` 与 RM-001–004 一起管理。未修改仓库或冻结规范，未编译伪代码、未运行真实游戏，新增验收均为 UNTESTED。英文配套尚未制作。本次补充 Q16–Q18 与 R5-S17–19，未执行新增场景。工作术语、参考接口、风险模型、决胜算法及相关性机制须结合实际实现验证。

## 19. 研究结语

SkyLyn 不希望每个 Actor 像互不理解的独立玩家，也不希望通过掌握全部细节的中央大脑消除自治。

L0 让不同智能共享机制及分析方法；L1 确定目的和价值取舍；L2 通过持续管理、共享认知和合法编排创造协作条件；L3 自主处理使命；L4 利用机制落实意图。

合理颗粒度使上层不必决定下层可以承担的每一件事。合理后果预期使下层能够在既定边界内承担必要风险。合理局部协调使智能在有限信息差中保持进展。合理组织管理使独立行动的成果为其他行动创造优势，而不是互相抵消。

**个体自洽不是永远不改变计划，而是所有合法变化都持续服务有效目的；组织协作不是让所有个体同步思考，而是让它们在明确权责下互相创造条件，并由正确的职责消解冲突。**

# SkyLyn RM-006：持续决策、基础发展与人机协作

> **版本说明（2026-12-20）**：本备忘录为 v2.0 形成之前的研究记录，保留原设计语境。现行权责以 [v2.0](../../ARCHITECTURE.md) 与 [最终答复 RM-011](../note/SkyLyn-RM-011-公平性能力优势与最终设计澄清.md) 为准；历史待决事项不再视为现行未决。原 v1.0 规范见 [归档](../archive/v1.0/README.md)。

*Continuous Decision, Baseline Development and Human–AI Cooperation*

- 日期：2026-12-20
- 状态：研究备忘录 / Informative design and engineering guidance
- 基线：[Architecture v1.0](../archive/v1.0/ARCHITECTURE.md)、[CONTRACTS](../archive/v1.0/CONTRACTS.md)、[INVARIANTS](../archive/v1.0/INVARIANTS.md)、[CONFORMANCE](../archive/v1.0/CONFORMANCE.md)
- 设计依据：设计者本轮答复 Q19–Q24、Q27、Q36、Q38–Q39，参照 RM-001–005；[研究索引](../research/RESEARCH-INDEX.md)。
- 证据边界：已确认的设计方向与工程推导分开；伪代码未作为真实宿主实现运行，新增场景均 UNTESTED。若与 v1.0 强制条款冲突，以冻结规范为准，参见 [变更提案](../proposals/post-v1.0-design-clarifications.md)。中文研究稿，英文全文待译。

## 0. 核心命题

L1 是持续思考和选择目的的职责，而非仅在 L2 报错时回答问题的接口。L2 提供可追溯的过程事实，L0 提供规则与分析。人的参与尺度可以独立选择，完整智能的能力可用于部分托管。没有新战略指令时，已授权的基础发展政策应继续产生价值。

## 1. L1 的思想与事实基础（Q19）

设计者明确：决策必须建立在事实之上。L1 可以有自身战略意图、主观判断和记忆；但 LLM 的个人化记忆可能杂揉判断，不应取代 L2 的完整持久过程记录。Jev、LLM、人类等决策者可通过共同的事实接口得出不同答案，L1 可以作出 L0 候选之外的决定。

| 状态 | 所属 | 含义 |
|---|---|---|
| 战略意图、价值、主观判断 | L1 | 可改变，不等于事实 |
| 已下达的决策、修订、明确理由 | L1 决定；L2 记录 | 决策的历史及实际授权 |
| 观察、承诺、进展与预测 | L2 | 有来源与时态的组织认知 |
| 规则、标准分析、经验建议 | L0 | 解释与候选，参见 RM-008 |
| 实际状态及效果 | Host | 最终事实权威 |

L1 有权访问 L2 完整的、当前合法授权范围内的持久化过程记录；不能通过该权限跨越战争迷雾或玩家禁止的观察边界。不要求记录不可观测的模型内部推理。可记录实际下达的决定、给出的理由和所用证据，以便复查。L1 纠正事实沿 RM-003 的授权修订接口进行，不能把猜想直接写成已确认事实。

```python
DecisionContext:
    decision_history
    organization_snapshot
    observed_at, revision
    active_policies, unresolved_questions
    forecasts_with_assumptions

def deliberate(ctx, budget):  # L1-owned
    advice = L0.analyze_situation(ctx, budget)
    decision = choose_goal_or_propose_new_option(ctx, advice)
    return explicit_decision_with_constraints(decision, ctx.revision)
```

若 L1 提出 L0 尚未枚举的新方案，按实际规则、权限与可行性复核；没有必要把 L0 的候选列表作为封闭选项集合。

## 2. L1 Tick（Q20）

设计者明确 L1 有自己的 Tick，反应来自 L2 维护的过程状态。它不需要与 Host 或 L2 同频，也不应等待所有下层处于一致快照。玩家实现的 Tick 可映射为主动输入或观察周期，而非要求人类严格按时钟下令。

```python
def l1_tick():
    view = L2.read_authorized_process_view()
    questions = view.unresolved_questions
    strategic_result = L1.review(view, L0, questions, budget)
    if strategic_result.has_change:
        submit_versioned_decision(strategic_result)
```

实际运行中 L1 可周期复查，也可在重大事件时被唤醒；频率、合并和优先级由项目实现。相同决定重复返回应按身份与修订幂等处理。L2 继续现有承诺，不等待 L1；决策迟到时核对其前提和现行授权，必要时报告重新决策，不把旧战略静默复活。

## 3. 长期及条件式政策（Q21、Q36）

设计者确认长期政策与分支决策均允许。政策是一项持续有效的决定，而非 L2 发明战略。参考表达：

```yaml
policy_id: maintain_iron_supply
revision: 1
objective: sustained_iron_availability
trigger: confirmed_available_iron_below_32
target: confirmed_available_iron_at_least_64
delegated: [eligible_site, eligible_actor, route, authorized_transport]
budget: approved_resource_and_time_scope
on_unknown: reobserve_or_report
on_already_inflight: account_commitments_before_creating_work
termination: [revoked, expired]
```

数值仅为示例。实际可用库存、已预约、已交付、预测产出分别计算。不能因未达目标而每 Tick 重复创建订单。条件分支中需要明确适用优先级、互斥、切换、终止及恢复条件；条件未知不自动当作真或假。

| 决策类型 | 示例 |
|---|---|
| 达成 | 完成十辆指定坦克 |
| 维持 | 保持食物或工具储备 |
| 条件 | 资源低于阈值后补充 |
| 周期 | 定期核实矿区 |
| 分支 | 已授权条件 A 时方案 X，否则 Y |
| 限制 | 不消耗保护资产 |

```python
def evaluate_policy(policy, view):
    if not policy.currently_valid(view.authority):
        return stop_new_work_and_reconcile(policy)
    trigger = L0.evaluate_condition(policy.trigger, view)
    if trigger is UNKNOWN:
        return request_evidence_or_report(policy)
    if trigger:
        deficit = L0.compute_gap(policy.target, view.actual, view.inflight)
        L2.reconcile_policy_tasks(policy, deficit)  # existing commitment keys
```

政策及 Task 生命周期须分开。政策持续有效时可以产生多轮独立 Task；取消政策只停止其后续授权和相应工作，已产生效果保留事实。参见 RM-007。

## 4. AutoPlay v4：已存在的选择性托管实践（Q22–Q24）

以下为设计者对历史实际使用的报告，并非本次重新审计源码或用户研究。`vera20k-autoplay-v4` 是 SkyLyn 前身，具有三个独立功能开关和一个实体范围控制：

| 功能 | 玩家可选择 |
|---|---|
| 生产 | 经济和生产自动托管或手动 |
| 战斗 | 战斗自动托管或手动 |
| 能力 | 超级武器、伞兵、侦察机等自动托管或手动 |
| 编队范围 | 托管编队以内或编队以外 |

设计者报告这些开关工作良好，且快捷键可以随时切换。例如玩家专注战斗而委托生产，或者在超武就绪前关闭能力托管，手动使用后再次开启。玩家也可在生产队列中临时插入自己的需要再恢复托管。另一种方式是系统检测玩家操作，并按现有授权让玩家优先。具体输入事件如何解释由宿主明确规定，不从一次点击猜测永久授权变化。

```python
GrantView:
    enabled_domains
    eligible_entity_scope
    actor_generation
    authority_epoch

def eligible(operation, grant, host):
    return (operation.domain in grant.enabled_domains
            and all_affected_subjects_allowed(operation, grant, host)
            and host.currently_permits(operation))
```

持续接管与瞬时干预需区分；重新启用托管是新有效授权事件，不等同于复活旧命令。对宿主已经接收且不可取消的动作如实核对，而非假设世界回滚。

Q24 的设计者结论：VERA20K 中玩家能直接看到需要的游戏状态，切回手动无需强制交付或弹出报告。接管必须立即有效，不能等待 AI 完成汇报。其他宿主若具有不可见的关键内部状态，可提供按需查询，不能将说明变成强制接管前置条件。玩家主权不因其对局判断质量改变。

### 4.1 完整能力支持部分托管

设计者强调：AutoPlay 的生产单项表现有价值，因为完整托管也能运用生产出的单位；不能把生产做成脱离战斗用途的堆数量算法。SkyLyn 可以拥有完整能力认知，却只在玩家授权的范围实际行动。

这是待验证的研究假设：完整游戏能力可能改善部分托管成果的可用性，但全自动胜率不保证适合每位玩家。玩家可能有不同战术偏好；L0 应解释兼容能力，L2 组织已授权的生产，而非擅自接管战斗。

### 4.2 优势而非胜利（Q38）

玩家作为 L1 有明确需求；辅助系统做好被委托的部分，不必代替玩家制定取胜战略。评价生产可用性、战斗辅助效果、能力反应、资源及操作负担，和全托管整体表现分开。EFFECT-02 仍要求区分实际世界效果与 AI 归因，但不要求为最终胜利强行分摊人机贡献比例。

## 5. 无新决策时的基础发展（Q27、Q39）

设计者指出：唯一预期会暂时不可用的决策职责是 L1；这时 L0+L2 应接续工作。没有专项任务时 L2/L3 不应发呆，应处理基础事务，例如 VERA20K 的稳定采矿、基地建设与箱子探索，或 Minecraft 的耕作、食物和常用资源积累。

这与“完全停止”不同，但也不能直接推导出 L2 拥有无授权的新战略决策权。冻结 DEC-03 禁止 L2 自创战略；ACTOR-03 默认标准警戒。兼容方案是预先授权的基础发展政策（Q21），由 L2 编排实际任务，L3 自主完成。没有政策或无法解决价值取舍时，继续其他有效工作并记录待决事项，不凭空扩权。Q41 已确认基础发展政策由 L1 提供；L2 应具备主动反应能力，不机械等待 L1。设计者同时提出 L1 非 L2 信任对象时 L2 应主动。Q46 已确认尊重 L1 决策，超出权责的意外请示；不能据此擅自扩大 DEC-03 或玩家授权。

```yaml
baseline_policy:
  authority: explicitly_approved_profile
  maintain: [basic_income, food, tools, essential_facilities]
  explore: authorized_scope
  allowed_resource_budget: approved
  yield_to: valid_higher_priority_mission
  on_unresolvable_conflict: report_to_L1
```

```python
def coordinate_without_new_L1_decision(view):
    L2.continue_valid_commitments(view)
    for policy in view.valid_baseline_policies:
        evaluate_policy(policy, view)
    L2.assign_eligible_default_work_or_standard_guard()
```

L0+L2 指认知与组织协调仍工作，L3/L4 执行链并未消失。L1 离线不是取消当前授权，也不是自动把 L1 的权责赋予 L2。其他组件的非正常 panic 另见 RM-007。Q42 已确认 L1 恢复时依 L2 充分的过程状态与历史作出反应；本局成功与失败也是 L1 的经验参考，可转交 L0 归档分析。不默认重启过去的目标。

## 6. 参考验收（UNTESTED）

| 场景 | 事件注入与验收 | 相关不变量 |
|---|---|---|
| R6-S01 L1 自身 Tick | LLM 延迟、两次快照、迟到决定；Host 继续、L2 不重复建任务、有效修订核对 | TASK-01, ASYNC-01/02 |
| R6-S02 长期储备 | 多次阈值触发、并发产出、撤销；没有重复补充、虚报库存、旧政策复活 | DEC-02/03, RES-04 |
| R6-S03 条件分支 | 条件未知、变化、互斥；按合法依据切换 | KNOW-04, DEC-02 |
| R6-S04 托管矩阵 | 三开关×两种编队模式；逐个核对操作者及受影响对象 | AUTH-01–05 |
| R6-S05 快捷键接管 | 关闭、手动操作、重开、旧结果返回；旧命令不复活，接管不等待报告 | AUTH-04, ASYNC-02 |
| R6-S06 无 L1 | 既有政策、L1 离线、专项任务完成；继续合法基础工作，不新增战略 | DEC-03, ACTOR-03 |
| R6-S07 部分托管优势 | 同需求下对比专项生产和完整能力支撑的生产；观察资源、可用性、玩家负担 | EFFECT-01/02；比较研究 |

R6-S06 的默认发展部分依已批准政策实施；不把待修订语义当成 v1.0 强制验收。用户参与研究须尊重实际玩家偏好并遵守伦理要求。

## 7. 研究支撑与后续

部分自动化、灵活委托、混合主动性及 BDI 持续意图与本研究有直接关系，详见 [文献索引](../research/RELATED-WORK.md)。AutoPlay v4 是设计者报告的历史工程证据，后续应记录确切 commit/tag、控制模式、回放与真实玩家评价。不得以此声称已完成无障碍用户试验或正式符合性认证。

工作原则建议 P25（事实支撑的持续决策）、P26（持续政策与基础发展）、P27（完整能力与选择性托管）；均为研究索引，不增添 MUST。

## 8. Q41–Q42 后续确认（2026-12-20）

Q41：基础政策来自 L1。设计者以自动驾驶为例：驾驶者未提供应对时，具有自动驾驶功能的汽车也应当对环境变化作出反应。L2 的管理不是被动的任务转发，而是利用 L0 的分析、维护过程、在有效政策内主动解决问题。设计者提出“当 L1 非 L2 信任对象时”应主动，保留该表述的语义边界，Q46 已确认尊重上级决定，超界意外请示，不取得独立否决合法决定的权力。现行规范的兼容实现不因信任下降而转移战略权威；玩家明确撤权始终有效。

Q42：L2 保持足够充分的本局过程记录供 L1 恢复决策。本局决策与任务的成功、失败、阻塞和真实效果应成为 L1 的经验参考，L2 可将合法记录转交 L0 归档处理；L0 的经验顾问可以服务当前局与未来局，不需要等待对局结束。正式过程账本仍由 L2 管理，经验分析不能反向覆盖事实。见 RM-008。

新增候选验收（UNTESTED）：R6-S08 L1 未及时响应时，L2 依既有政策主动处理环境变化，分别注入 L1 恢复、明确撤权和旧依据；R6-S09 L1 回归时读取充分历史，区分实际成败、预测与归因，向 L0 归档后不重复记账。

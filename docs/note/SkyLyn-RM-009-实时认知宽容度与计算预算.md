# SkyLyn RM-009：实时认知、宽容度与计算预算

> **版本说明（2026-12-20）**：本备忘录为 v2.0 形成之前的研究记录，保留原设计语境。现行权责以 [v2.0](../../ARCHITECTURE.md) 与 [最终答复 RM-011](../note/SkyLyn-RM-011-公平性能力优势与最终设计澄清.md) 为准；历史待决事项不再视为现行未决。原 v1.0 规范见 [归档](../archive/v1.0/README.md)。

*Real-Time Cognition, Tolerance and Computation Budgets*

- 日期：2026-12-20
- 状态：研究备忘录 / Informative design and engineering guidance
- 基线：[Architecture v1.0](../archive/v1.0/ARCHITECTURE.md)、[CONTRACTS](../archive/v1.0/CONTRACTS.md)、[INVARIANTS](../archive/v1.0/INVARIANTS.md)、[CONFORMANCE](../archive/v1.0/CONFORMANCE.md)
- 设计依据：设计者本轮答复 Q31–Q33、Q37（关联 Q20、Q40、Q45），参照 RM-001–005；[研究索引](../research/RESEARCH-INDEX.md)。
- 证据边界：已确认的设计方向与工程推导分开；伪代码未作为真实宿主实现运行，新增场景均 UNTESTED。若与 v1.0 强制条款冲突，以冻结规范为准，参见 [变更提案](../proposals/post-v1.0-design-clarifications.md)。中文研究稿，英文全文待译。

## 0. 研究命题

SkyLyn 的价值不是等待全局最优结果，而是尽可能在更短时间做出有效、高质量的行为，并在新认知到达时有条件地改善。时间造成的信息差是可接受的；当前权限、真实资源和原生同步仍是硬边界。

## 1. 信息价值与责任分配（Q31）

设计者明确 L0 为选择提供支撑，L1 决策、L2 调度、L3 参与、L4 执行。信息获取可成为正式任务，也可成为局部计划的前置条件；不同尺度由相应责任人管理。

例如 Minecraft 的旧矿区记录可能已失效：

| 方法 | 成本与价值 |
|---|---|
| 直接前往 | 较快开始，可能扑空 |
| 自行重新验证 | 占用时间，可能减少无效往返 |
| 请求探索协助 | 占用其他成员，由 L2 编排 |
| 改变组织探索战略 | 需要 L1 决策 |

L0 可估计信息价值、可能后果、获取成本、合法观察范围及不确定性。L3 可选择任务内合法验证；L2 处理其他成员和共享资源；战略是否值得投入由 L1 决定。没有可靠分布时不伪造概率，也不假设每项信息都会改变行动。

```python
InformationAdvice:
    candidate_observation
    legal_scope
    cost_estimate
    potential_decision_effects
    information_age
    uncertainty
    evidence_refs
```

## 2. 宽容度与异步持续优化（Q32）

设计者提出阈值设计（宽容度）：不必等待未知答案，先执行已有可行方案，答案出现后再判断。其例子是已深入挖掘钻石矿时，突然发现另处露天矿洞也有钻石；发现本身是意外，不能要求计算尚未完成时预先准确判断结果价值。

必须区分：
- 等待的计算成本及机会损失；
- 当前方案已完成的真实进展和剩余成本；
- 新方案实际到达后所显示的收益及不确定性；
- 切换成本、风险、承诺、在途不可逆效果和权限；
- 原计划失效或权限撤销，此时不能依宽容度继续错误执行。

```python
def on_available_candidate(result, owner, current_plan):
    if not current_identity_scope_and_assumptions_valid(result):
        return REVALIDATE_OR_DISCARD
    if not legal_and_within_delegation(result):
        return REJECT_OR_ESCALATE
    if not current_plan.still_valid():
        return recover_with_valid_candidate_or_report(result)
    comparison = L0.compare_remaining_plans(
        current_plan, result, actual_progress, switching_cost)
    if owner.tolerance_policy.accepts(comparison):
        owner.adopt_at_safe_boundary(result)
    else:
        owner.keep_current_plan()
```

这只是阈值框架，不冻结统一公式。示意：现有剩余成本 100，新方案 45，切换 10，预计改善 45；若既定阈值 20，考虑切换。不能把已花费的成本机械视为必须继续的理由，也不能遗漏放弃已建立设施、已预约资源或协作者的真实代价。比较可以是多维目标、区间或策略，不一定单一效用值。

若新方案涉及其他 Actor 或组织预约，由 L2 协调；修改 L1 固定条件须由有权主体决定。运行时不能为寻找未知最优而停止 Host。可用解与改进中的搜索并行；若不存在合法可行解，允许反馈或等待相关条件，不强制盲动。

## 3. 信息年龄与局势阶段（Q33）

设计者确认时效必须纳入，指出 VERA20K 不能充分认识前、中、后期局势。二者需要分别研究：

```python
TimedEvidence:
    source, observed_at_host_tick
    received_at_monotonic
    subject, generation
    value, revision, scope

SituationAnalysis:
    economic_state
    military_state
    technology_state
    production_capacity
    threat_and_opportunity
    trend_and_uncertainty
    context_stage_estimates
    evidence_refs, rules_version
```

同一时钟域内信息年龄可表达为 `now - observed_at`。跨时钟应明确映射，不从不同机器的未经校准时间戳直接推断因果。观察时间与接收时间不同；新计算的答案可能依赖很旧的观察。

| 用途 | 时效处理 |
|---|---|
| 战略发展判断 | 可使用历史趋势、当前态势及有依据预测 |
| 矿区或地形 | 允许较旧候选，必要处重新验证 |
| 当前库存与资源排他占用 | 预约及提交时核对权威状态 |
| 近距离原生操作 | 按宿主需要取得当前合法感知 |
| 授权撤回 | 不适用普通信息陈旧容忍 |

局势阶段不应仅以游戏开始后几分钟判断。经济、军力、科技、地图机会可以处在不同阶段，重大损失也可能使阶段逆转。L0 解释和估计这些特征；L2 保存当前过程与历史，L1 依此决定方向。L0 不因为阶段估计变化自动改战略。具体阶段分类和阈值需用实际宿主验证。

## 4. 计算预算是 L0 提供的工具信息（Q37）

设计者明确工具由 L1–L4 消费，L0 可以为每个动作/工具给出预计计算预算。应区分预测工作量、实际 CPU 时间、原生动作耗时和等待时间。

```python
ToolBudgetDescriptor:
    tool_id, version
    estimated_minimum_work?
    typical_work?
    estimated_worst_case?
    supports_partial_results
    supports_cancel
    snapshot_requirements
    budget_unit
```

预算估计依赖输入规模、规则、算法及硬件；未知最坏成本应明确。工具可支持步进式搜索、缓存、提前返回可行结果、取消失效计算。不是每个工具都必须支持 anytime；无法中断的原生函数需按宿主约束限制调用。

| 责任 | 行为 |
|---|---|
| L0 | 提供预算估计、可分段的工具方法与分析 |
| L1–L4 调用者 | 在有效任务/政策内发起、继续或停止计算 |
| Runtime | 实际队列、线程/协程、预算执行、背压和监控 |
| Host | 模拟一致性、合法原生操作与时序 |

Runtime 是工程编排，不是新智能层。Q37 明确预算知识由 L0 提供；Q45 设计者接受当前参考答案：L0 提供成本收益和预算估计，调用者在既有政策内选择，Runtime 执行实际预算；具体调度算法及阈值不冻结。当前参考方案不让 L0 成为负责所有 Actor 过程的中央控制器。

```python
def submit_analysis(owner, query):
    estimate = L0.estimate_compute_budget(query)
    budget = owner.choose_budget_under_policy(estimate)
    Runtime.enqueue_bounded(query, budget, owner.revision_token)

def consume_async_result(owner, result):
    if validate_relevant_authority_and_dependencies(result):
        owner.consider(result)
```

不同职责可使用不同频率；需要保证撤权、重要效果和原生安全推进不会被低价值搜索长期堵塞。缓存按规则、输入、权限、依赖版本和时效隔离。对实际已过期结果取消或重新验证，非相关世界变化不强制全局重算。

## 5. 时间、质量与实际优势

评价不能只看 CPU、搜索深度或行为次数。一个更早完成并产生有效收益的可行方案可能优于较晚返回的高质量理论方案。复杂场景与简单场景分别评价；不预设 SkyLyn 在所有情况下都更强。

| 指标 | 口径 |
|---|---|
| 首个合法可用解延迟 | 计算请求到可采纳候选 |
| 实际成果时间 | 从有效需求/授权开始到 Host 验收 |
| 计算成本 | 各职责 CPU、墙钟、内存、主线程尾延迟 |
| 信息时效 | 按用途统计观察年龄及过期结果比例 |
| 持续优化 | 有益切换、无效切换、切换成本、任务丢失 |
| 质量 | 真实产出、资源消耗、风险及满足需求程度 |

对照使用相同合法信息、需求、随机种子、预算；测量结果质量随复杂度和截止时间变化。见 TR-001。

## 6. 参考场景（UNTESTED）

| ID | 场景与验收 |
|---|---|
| R9-S01 | 旧矿区情报与合法验证候选；L3 自主选择，跨任务探索由 L2 |
| R9-S02 | 已开始深矿开采，意外发现露天矿；比较剩余成本与切换，保留真实进度 |
| R9-S03 | 小幅改善反复到达；阈值抑制振荡，失效约束不被阈值覆盖 |
| R9-S04 | 5/50/500ms 虚构求解延迟；Host 不等待，迟到结果核对 |
| R9-S05 | 经济与军力不同阶段、重大损失；阶段估计不只依时间 |
| R9-S06 | 观察时间不同、权限撤销；用途时效与现行权限分别核对 |
| R9-S07 | 大量寻路并发、工具超预算；保护原生执行和控制事件，记录尾延迟 |
| R9-S08 | 相同质量目标、不同预算和复杂度；比较有效成果而非仅 CPU |

主要相关 KNOW-03/04、DEC-02/03、ASYNC-01–03、AUTH-04/05、EXEC-01/02。Q45 的职责方向已认可，具体预算策略未冻结。

## 7. 理论支撑与工作索引

POMDP、任意时间算法、信息年龄和逻辑时钟提供理论背景，见 [RELATED-WORK](../research/RELATED-WORK.md)。它们是可选研究工具，不要求完整实现 POMDP 或特定调度算法。建议 P35 信息价值与时态、P36 宽容度驱动的持续优化、P37 预算可知与异步消费，均为工作索引。

## 8. Q61 最终时效确认

本文件较早的持续优化示例以新结果合法到达为前提。Q61 最终确认：询问者指定时效则期内返回已得全部有效候选，期外不继续该次请求；未指定则定义范围完成或工具超时返回。不默认继续已过期搜索，不要求流式推送。具体见 [L0-SDK](../../L0-SDK.md)。

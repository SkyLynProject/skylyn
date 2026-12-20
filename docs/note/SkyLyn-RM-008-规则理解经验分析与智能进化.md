# SkyLyn RM-008：规则理解、经验分析与智能进化

> **版本说明（2026-12-20）**：本备忘录为 v2.0 形成之前的研究记录，保留原设计语境。现行权责以 [v2.0](../../ARCHITECTURE.md) 与 [最终答复 RM-011](../note/SkyLyn-RM-011-公平性能力优势与最终设计澄清.md) 为准；历史待决事项不再视为现行未决。原 v1.0 规范见 [归档](../archive/v1.0/README.md)。

*Rule Interpretation, Empirical Advice and Adaptive Intelligence*

- 日期：2026-12-20
- 状态：研究备忘录 / Informative design and engineering guidance
- 基线：[Architecture v1.0](../archive/v1.0/ARCHITECTURE.md)、[CONTRACTS](../archive/v1.0/CONTRACTS.md)、[INVARIANTS](../archive/v1.0/INVARIANTS.md)、[CONFORMANCE](../archive/v1.0/CONFORMANCE.md)
- 设计依据：设计者本轮答复 Q28–Q30（关联 Q16–Q17、Q11、Q44），参照 RM-001–005；[研究索引](../research/RESEARCH-INDEX.md)。
- 证据边界：已确认的设计方向与工程推导分开；伪代码未作为真实宿主实现运行，新增场景均 UNTESTED。若与 v1.0 强制条款冲突，以冻结规范为准，参见 [变更提案](../proposals/post-v1.0-design-clarifications.md)。中文研究稿，英文全文待译。

## 0. 设计者的关键区分

L0 对规则的理解不是记忆单位名称，而是理解、解释与转义实际规则。例如火炮、侦察、多功能 IFV 载具是由识别工具从机制得出的功能概念；从未见过某对象并不等于不能理解它。L0 同时负责持续经验积累，向询问者同时提供标准计算与经验分析答案，由询问者按自己的权责采纳。

本研究扩展 RM-002 的能力注册，不要求 L0 成为过程管理器。v1.0 的经验服务仍是可选扩展（EXT-02）；本轮确认其研究方向，不自动将其变成每个实现的强制功能。

## 1. 规则解释不是回忆攻略

```text
Native rule sources + legal current state
 → parse and normalize with provenance
 → interpret known mechanics
 → recognize semantic capabilities / roles
 → expose constraints, effects and composability
 → consumers L1/L2/L3/L4
```

| 工具类别 | 示例 |
|---|---|
| 规则读取 | 读取原生武器、移动、配方、对象模式与覆盖关系 |
| 语义转义 | 将不同宿主规则表达映射到受支持的条件/效果 |
| 识别器 | 从实际机制推导火炮、侦察、运输等功能特征 |
| 组合工具 | IFV 乘员、模式转换、移动射击互斥 |
| 标准分析 | 对当前合法事实及规则进行计算、预测、比较 |
| 经验分析 | 使用过去的实际结果估计成功、成本、失败原因 |

不假设所有宿主都能提供完整规则或可机器解释的 MOD。规则读取器与识别器是领域适配工作；共享的是能力语义、分析接口和组织契约。不能仅从 `Artillery` 名称断言具备间接火力，也不从历史成功推断本次实际能力。

```python
InterpretedCapability:
    semantic_kind
    subject, native_rule_refs
    preconditions, effects
    composition, exclusions
    current_availability
    support_level
    uncertainty
    applicable_roles
    native_adapter_ref?
    rules_version

def interpret(subject, legal_state, catalog):
    native = catalog.resolve_rules(subject)
    features = normalize_supported_mechanisms(native)
    roles = run_registered_recognizers(features, legal_state)
    return describe_known_and_unknown(features, roles)
```

同一对象可具有多个功能；潜在、当前、授权和可交付能力分别描述。载具搭载后使用宿主实际组合规则，不把其他 Actor 的全部能力赋给自己。新增可表达 MOD 优先注册；全新原生机制仍需适配或保守降级。

## 2. 事实、规则和经验分开存放

| 类别 | 来源/责任 | 能否直接决定动作 |
|---|---|---|
| 规则事实 | Host，L0 解释 | 否，仍需当前授权、状态 |
| 组织过程记录 | L2 管理合法观察、任务、资源、实际效果 | 仅作为权责内判断依据 |
| 战略决定与偏好 | L1；L2 记录已下播内容 | 在有效授权内由相应层落实 |
| 历史经验 | L0 归纳合法过程数据 | 仅为顾问依据 |
| 预测与假设 | L0 等分析工具 | 不能当作实际世界事实 |

L2 保存每局的战斗、生产、任务、决策执行及结果。L0 提供持续经验存储与分析工具，可从多局记录归纳规律。L0 管理经验知识不意味着拥有 L2 账本写权限；可以由合法采集事件或离线导入形成经验，不强制在线训练，也不要求记住模型内部思考。

```python
ExperienceRecord:
    experience_id
    host, rules_identity, strategy_version
    scenario, seed_or_session
    observation_principal, scope
    decision_or_task_ref
    context_features
    selected_method
    predicted_outcomes
    actual_outcomes
    attribution_status
    evidence_refs, time_window
    failure_or_blocker_causes
```

同一事件可能服务多个任务，经验采集要避免重复统计；区分取消、阻塞、未确认、真正失败与部分成功。玩家实际完成的效果不能归因给 AI；未知因果不当作确定结果。跨局资料遵守授权及观察范围，不能把敌方隐藏信息作为当前合法情报。

## 3. 双通道顾问（Q28–Q29）

```python
AdviceResult:
    standard_analysis: Analysis | Unavailable
    empirical_analysis: Analysis | Unavailable
    assumptions, applicable_scope
    evidence_refs
    uncertainty
    disagreement_explanation?
    rules_version, based_on_snapshot
```

```python
def advise(query, view, budget):
    standard = standard_solver(query, view, budget.standard)
    empirical = experience_store.compare(
        semantic_context(query, view),
        scope=view.allowed_observations,
        budget=budget.empirical)
    return AdviceResult(standard, empirical, compare_assumptions(
        standard, empirical))
```

两类结果应可明确区分，不能为接口完整而虚构经验样本。无经验时返回 insufficient_samples / unavailable；标准求解超预算也须明确。两者均可能有误差，经验不是“更加真实的标准答案”。若一个假想方案标准模型估计成功率 72%，历史相似样本为 58%，应附样本量、条件差异、置信区间或适当的不确定说明，而不是强制平均为 65%。这些数字只是接口演示。

调用者按权责选择：L1 战略取舍，L2 管理编排，L3 局部选择，L4 执行方式。L0 可以提供适用性和排序，但不作战略决定、不创建 Task、不改授权。L1 可提出任何合法的候选外方案。

标准与经验计算可异步分别返回，不要求执行热路径等待统计查询。参见 RM-009。

## 4. 经验用于改善表现，不只给 Actor 打分（Q30）

设计者明确：L2 应尝试处理 B 的问题；不能处理则寻求 L0 建议，修改任务并依据 L1 需求请求决定或在既有授权内放行。与 Q16 结合，L0 提供能力、可靠性、失效原因及候选分析，L2 承担实际动态委托。

| 失败原因 | 候选处置 |
|---|---|
| 不具备所需能力 | L2 更换合格 Actor 或分派不同任务 |
| 资源、设施不足 | L2 协调前置条件或后备 |
| 路径或局部方案不佳 | L3 在任务内重新选择，L0 提供工具 |
| 固定约束不可行 | L2 反馈有权修订者 |
| L0 模型与实际机制不符 | 修正规则解释或顾问证据，不责怪 Actor |
| 经验不适用 | 降权或失效旧经验 |
| 风险后果超界 | 在既有政策内调整，必要时交 L1 |

```python
def handle_underperformance(actor, mission, facts):
    assessment = L0.diagnose(facts, actor, mission)
    options = L0.suggest_adjustments(assessment)
    if L2.can_resolve_with_existing_delegation(options):
        L2.revise_or_release_assignment(options)
    else:
        L2.report_required_choice_to_L1(assessment, options)
```

这里“放行”不是放宽玩家权限，而是 L2 在明确委托内选择解除阻塞、释放资源或修改自己的编排。具体可靠性指标、采样窗口、适用环境及自治映射属于工程选择。不要因为某 Actor 在某领域失败就推断它在所有任务上能力较差。重要性与可靠性不同：一个不可靠但不可替代的关键资产仍需特殊风险管理。

## 5. 跨 MOD 和跨游戏经验（Q44 已确认方向）

设计者确认：抽象颗粒度足够精细、语义兼容时可以迁移。以 MOD 枪械为例，射速、伤害、距离、后坐力等已知机制字段可供标准计算和经验匹配；狙击、霰弹等标签也有价值，但应由识别器从实际规则推导或作为有证据的辅助分类，而非唯一的计算入口。仅识别“外星武器”标签、却不了解其实际机制时不能声称会分析。

| 表达颗粒度 | 迁移性质 |
|---|---|
| 物品 ID/具体类型 | 宿主特化，改名或新 MOD 容易失效 |
| 功能类别标签 | 复用已识别类别；不能代表完整机制 |
| 数值和条件语义 | 例如射速、伤害、射程、后坐力，须统一单位、时间基准、约束及测量语义 |
| 组合、前置、效果、副作用 | 支持更复杂的已知规则组合；未知部分保守降级 |

```python
TransferEvidence:
    source_rules, target_rules
    semantic_mechanism_version
    compatible_features
    unit_and_time_normalization
    context_differences
    unsupported_effects
    sample_scope, uncertainty
```

例如同样标为伤害值的字段，可能表示单发伤害、持续伤害或减免前伤害；同样射程也可能有不同阻挡、目标、衰减及射击条件。只有在语义、环境和用途可比时才可使用历史统计，不能只凭字段同名迁移概率。无需强求所有游戏共享唯一机制字典；可以扩展有明确版本的语义注册，并保留原生规则来源。

Q42 补充：L2 本局的成功、失败与过程记录可在合法范围转交 L0 归档，L1 的经验顾问既可消费当前局记录形成的分析，也可参考跨局数据。正式状态与经验仍分别保管。经验服务不得自行改写冻结契约、玩家授权或执行代码。

## 6. 参考场景（UNTESTED）

| ID | 场景与验收 |
|---|---|
| R8-S01 | 未见单位但使用已知机制；正确识别基本能力，不依赖名称表 |
| R8-S02 | 规则覆盖、陌生特殊效果；已知能力可用，未知不主动触发 |
| R8-S03 | IFV 乘员变化；组合语义随实际规则与状态变化 |
| R8-S04 | 标准/经验结果冲突；分别显示依据，L0 不替调用者决定 |
| R8-S05 | 经验缺失、偏差及旧规则；明确未知，不把旧成功当作当前事实 |
| R8-S06 | B 连续失败，分别注入资源、工具、任务、模型问题；先诊断再调整 |
| R8-S07 | 玩家与 AI 共同产出，重复事件；不重复样本、不伪造归因 |
| R8-S08 | 候选跨域经验转移；隔离不适用规则与观察范围，实验而非直接部署 |

主要相关 KNOW-01–06、EXT-01/02、AUTH-05、EFFECT-02、DEC-02/03。R8-S08 的迁移方向已确认，实际语义映射、数据适用性与收益仍待验证。

## 7. 文献与假设

General Game Playing、规则驱动游戏 AI 与案例推理提供背景，见 [RELATED-WORK](../research/RELATED-WORK.md)。候选假设：相同机制的新内容适配成本低于身份特例；双通道顾问在合适证据下提高估计校准及决策质量；诊断式调整比单一信任分数更有效。均需公平对照，记录样本及模型成本、失败反例和实际质量。

研究工作索引建议 P32 规则解释与能力识别、P33 标准计算与经验双通道、P34 经验驱动的诊断改进。不扩大冻结 MUST。

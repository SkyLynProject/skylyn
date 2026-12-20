# SkyLyn v2.0 — L0 Knowledge and Tool Contract

> 规范性语义；本文件不是已实现的 SDK、固定 ABI 或现有库。行为必须满足 [INVARIANTS](INVARIANTS.md)；实际组件在跨项目实证后抽离。示例仅为参考。

## 1. L0 提供理解而非替代决策

L0 通过工具解释实际 Host 规则、条件、效果及组合，识别可用能力、推断时态、计算成本与后果，并返回顾问候选。它不创建实际 Task、不调配 Actor、不写正式组织账本、不提交原生命令、不选择最终目的。L1–L4 可在合法范围直接调用，不必逐级转发。

| 工具语义 | 功能 |
|---|---|
| Interpreter / Recognizer | 从实际规则、实例状态识别机制、能力和功能类别 |
| Calculator | 在声明输入与模型下计算客观结果 |
| Advisor | 候选、成本、风险、收益、条件及不确定性 |
| Resolver | 按共同优先级和规则计算妥协与互斥解法 |
| Predictor | 由合法时序推算可能状态、局势阶段、未来成本 |
| Experience | 可选的合法历史样本、案例及经验分析 |
| Budget estimator | 工具计算与操作耗时、预算、可中止支持 |
| Tool factory | 提供调用者拥有过程的机制组合及执行工具 |

L0 工具可有内部缓存、求解状态、知识与经验存储，但实际任务过程由调用者负责。L0 可返回由调用者策略确定的排序和确定规则结果；不能以主观偏好删除有效候选。事实、推断、建议、经验、规则禁止、授权、可行性分别表达。

## 2. 注册、识别、机制语义

```python
CapabilityDescriptor:
    id, version, provider, rules_identity
    semantic_kind
    native_rule_refs
    subjects, preconditions, effects
    costs, side_effects, composition, exclusions
    support_level, unknown_parts
    available_control_ports
    observation_scope
    applicable_roles

ToolDescriptor:
    id, version, provider
    input_semantics, output_semantics
    supported_mechanisms
    scope, effect_kind
    budget_estimate, cancellation_support
    applicable_roles
```

注册应明确实际机制、可使用职责、输入输出、权限、原生操作和真实效果；角色提示不自动授予权限。不同语言及游戏可扩展领域语义。允许从射速、伤害、距离、后坐力等细粒度机制识别枪械功能，标签（狙击、霰弹等）是识别结果或辅助信息，不能作为唯一理解入口。单位、时间基准、条件、副作用不同须显式映射；真正未知的机制不主动试用。对象可部分支持，不能仅因陌生名称禁用已知能力，也不能据标签虚报支持。

接口支持、规则允许、当前实例能力、获准能力、任务可交付能力与实际效果分别表示。动态搭载、升级等实例变化重新识别；规则更新遵守 §6。

## 3. 查询完整性与共同计算（Q47、Q54）

```python
Query:
    request_id, question, search_scope
    observation_principal, scope
    evidence, snapshot_ref
    active_constraints, policy_revision
    rule_version, experience_version_if_used
    computation_conditions
    deadline?    # caller-defined end time / duration in defined clock
    budget?      # additional declared work bound

QueryResult:
    request_id
    candidates  # all valid candidates obtained in this query
    rejected_or_unavailable_reasons
    evidence, assumptions, uncertainty
    elapsed, completion_status
    explored_scope, unexplored_scope
    rule_version, snapshot_ref, policy_revision
```

L0 MUST 返回本次查询已经获得的全部有效答案/候选，不随机迫选、不隐藏次优方案。允许调用者显式限定范围、条件和排序要求；违反约束的候选不伪装成可用，注明原因。有限预算不承诺穷尽所有理论方案，搜索未完不能宣称无解。自然只有一个合法结果时可返回一个；没有候选时区分未找到、规则禁止、不可行证明、信息不足、缺权限、不支持等。

在相同完整输入、规则版本、经验版本、策略及计算条件下，确定性计算结果一致；随机搜索可以在明确计算条件下使用，记录种子等适用信息，返回已得集合而非随机选择一个方案。不同时间观察、预算、版本及搜索范围可能导致结果差异；不虚称一致。多人妥协以共享的合法上下文、有效优先级、规则和明确控制权为条件。默认妥协可由 L0 提供，L2 适当排列。若既定规则明确唯一合法结果，返回其计算结果与依据；多个有效方案仍须提供给有权者。若仍冲突则报告，不能让 L0 擅自修改任务。

## 4. 调用者主导时效（Q61）

| 模式 | 规范行为 |
|---|---|
| 指定固定时效 | 在调用者给定期限内返回本次已获得的全部有效答案；期限届满后不再处理该请求 |
| 未指定时效 | 在定义的搜索范围内计算完成后返回全部结果；若工具超时，返回已有结果并标明超时和未完成范围 |

指定时效不是承诺一定找到解，也不是等待到截止才允许返回；若提前完成可提前返回。本版不要求分批推送；不允许将过期请求转为未授权的后台搜索或继续产生迟到候选。新查询须由调用者按当前状态发起。未指定时效不是无限阻塞，工具有明确超时边界。实现必须明确时钟、传输与计算预算，使用可终止/有界的工具；不能保证截止的工具应在接受此类请求前报告不支持。计算结束与传输时间分别记录，调用者收到已过期结果不得将其当成及时有效建议。宿主不等待查询完成。

```python
def query(req):
    check_scope_and_versions(req)
    if rules_updating():
        return UNAVAILABLE_UPDATING
    if not supports_requested_deadline(req):
        return UNSUPPORTED
    bound = caller_deadline_or_declared_tool_timeout(req)
    candidates = []
    while search_has_more() and before(bound):
        collect_all_valid_obtained(candidates, bounded_step(bound))
    stop_this_query()
    return result(candidates, completion_or_deadline_or_timeout(),
                  explored_scope(), unexplored_scope(), versions())
```

参考伪代码省略了实际传输、取消与并发控制；真正实现必须证明每一步及返回成本满足契约，不能只在无界调用后检查时间。

结果状态至少区分 COMPLETE、DEADLINE_REACHED、TIMEOUT、UNAVAILABLE_UPDATING、UNSUPPORTED、CANCELLED 及错误。搜索状态与候选可行性分开。L1 可针对下界要塞方向进行较长的大规模规划，L4 即时避让可给短时效；L2 持续工作，不阻塞游戏。较新答案的采纳由有权调用者根据宽容度、真实剩余成本、风险及切换成本决定；撤权和失效不适用普通宽容度。

## 5. 时态、风险、妥协与经验

L2 保存正式合法过程记录（含预测引用而非假事实）；L0 提供空间检索、时效评估、局势阶段、预测、后果、能力可靠性、资产动态重要性、资源关系和共同妥协工具。输入必须携带相关状态、组织约束、权限和版本。估算须明确模型和证据；不得为未知概率编造数值。风险选择和资源分派仍由相应职责决定。

经验服务为可选扩展。启用后，L0 归档 L2 转交的合法当前局/跨局成败及实际效果，向询问者分别提供标准计算与经验分析；任一通道不足须明确返回不可用。不能将经验自动覆盖规则、事实或权限。样本关联规则、语义、策略、观察主体、时间、条件、实际效果、归因及不确定性；防止重复采样和高权限数据泄露。跨 MOD/宿主复用仅在机制语义、单位、上下文及证据兼容时采用。经验可用于诊断并改善表现，不只是给 Actor 打分。L2 根据 L0 分析在有效政策内调整任务、委托，必要时请示 L1。

## 6. 动态规则更新（Q58）

L0 可运行中更新注册、解释及机制知识。规则更新期间 MUST 暂停发布决策相关分析结果，直至一致的新版本完整生效；不以混合旧新规则提供建议。允许提供明确的更新中状态、版本及诊断，不将其伪装成分析结果。更新开始使受影响的旧查询结果需复核；更新完成后恢复新请求，原有请求仍遵守其期限，不复活过期工作。

```text
READY(v) -> UPDATING -> READY(v+1)
                    -> UNAVAILABLE / RECOVERY
```

更新失败隔离错误并报告；只有能够核实仍有效的一致版本才可恢复。原生世界继续运行，已有授权且不依赖失效规则的操作可在当前准入能够确认时继续；依赖无法核实则局部暂停并报告。禁止把 L0 更新实现为暂停整个 Host。外部工具 panic 参见 CONTRACTS §11.5。

## 7. SDK 化与验证

现在统一的是语义，不强制所有宿主先接入同一代码库。VERA20K、Minecraft、SC2 在实际工程验证后提取公共契约、机制注册、顾问工具、预算、缓存及测试。遵守同一 INVARIANTS；明确能力覆盖与证据。具体语言、接口、序列化、数据库、算法、学习方式由验证反哺。相关历史研究：RM-002、005、008、009、010、011；新增验收见 CONFORMANCE。

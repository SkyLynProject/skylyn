# SkyLyn v2.0 — Host Interaction Contract

> 规范性文档；与 [ARCHITECTURE](ARCHITECTURE.md)、[CONTRACTS](CONTRACTS.md)、[INVARIANTS](INVARIANTS.md) 共同构成 v2.0 设计基线。接口名及类型是语义参考，不锁定 ABI。实现和性能待验证。

## 1. 三段交互与五层权责正交

```mermaid
flowchart TB
    S["SkyLyn L0–L4: intelligence and organization"]
    P["Versioned interaction ports"]
    A["Replaceable middleware: Native / WASM / approved RPC / test"]
    H["Game / Host: rules, admission, effects"]
    S <--> P
    P <--> A
    A <--> H
```

SkyLyn MUST 面向封装的交互契约，而不是直接依赖某个游戏的私有对象、内存布局或 SDK。适配器负责忠实传递合法状态、转换原生类型、提交获准动作、观察效果与报告缺口，不取得 L1 战略权、L2 管理权或 L3 自治权。Host 是规则、准入及实际效果权威。中间件不是 L5；各层可按授权直接消费有关端口。物理部署可共址，不强制额外进程或网络层。

运行时、存储与工具库可以独立于游戏端口提供；不把所有平台服务塞进一个上帝接口。规则的语义解释属 L0；原生格式与句柄转换属适配器。复合原生能力（如自动寻路）可直接注册为一个端口；宿主仅提供原子操作时，L4 可利用 L0 的机制工具实现复合技能。不得把 SkyLyn 的任务计划藏进适配器来伪装迁移。

## 2. 版本与能力声明

统一基础契约允许宿主扩展。每个实现 MUST 记录实际使用的协议版本、宿主和规则版本、适配器身份、语义支持及缺失。推荐语义版本及能力协商；不假定同名方法具备同等意义。

| 端口 | 最小语义 | 主要消费者 |
|---|---|---|
| Session/Identity | 世界、存档、会话、实体及控制主体代次 | 各层 |
| Rule/Capability | 实际规则、机制、组合、原生操作入口及可用性 | L0 |
| Observation | 合法观察主体、范围、时间、快照或增量 | L0–L4 |
| Event/Change | 原生生命周期、权限、状态变化或明确的轮询能力 | L2 等 |
| Authority | 玩家委托、控制域、实体和受保护对象、撤权 | 各行动相关层 |
| Command/Effect | 提案、准入、拒绝、取消支持、实际效果证据 | L4、L2 对账 |
| Runtime/Storage | 可用预算、时间、存储及恢复接口（可独立提供） | Runtime、状态所有者 |

```python
HostProfile:
    contract_version
    adapter_version, host_identity, rules_identity, session_id
    legal_observation_scopes
    control_ports
    supported_native_mechanisms
    effect_confirmation_modes
    event_modes, cancellation_support
    runtime_limits
    domain_extensions
```

不能从类型存在推断机制一定能用。接口返回未知、不可用、不支持、权限不足、规则禁止与原生拒绝必须可区分。版本不兼容时报告明确差额；可按能力降级、关闭对应功能，必要时拒绝处理该对象/配置。无效物品不干预，无效单位不为其虚构生产用途；若已知基础能力合法可用，可继续使用。

## 3. 合法事实、时态及控制拓扑

观察携带 `session_id, subject_id, generation, scope, principal, observed_at, revision, evidence_ref, known_values, unknown_fields` 等等价语义。时钟域明确；不能以接收时间替代观察时间。无法直接取得的值不能填零或伪造。不得从不可见推断已死亡。轮询可派生有证据的变化，不虚构漏掉的中间事件或全局因果顺序。L2 维护确认记录及时序，L0 提供推算、预测及兜底分析，预测仍不是实际事实。

Actor 与原生对象不必一一对应。控制拓扑应表达原生主体、独立控制入口、席位、共享容量、可用控制者、脱离条件及组合能力。多人载具驾驶/炮手仍有独立入口则保持各自 L3；战斗要塞型乘员无法独立控制时才作为组合 L4 执行资源。搭载保留任务存根。禁止人为创建游戏原本没有的火力控制或席位划分；共享载具不自动授予对其他乘员的控制权。L0 提供默认优先及妥协规则，L2 在有效委托内编排，原生互斥由 Host 裁定。

## 4. 命令准入与效果

```python
CommandProposal:
    operation_id, session_id
    actor_id, generation, control_port
    task_ref, intent_ref, authority_epoch, relevant_revision
    mechanism_id, parameters, preconditions, affected_subjects

CommandReceipt:
    operation_id, admission_status
    native_reference_if_available
    accepted_at, reason

EffectObservation:
    operation_id_if_provable
    native_effect, observed_at, evidence
    attribution_status
```

准入必须核对当前有效的身份、权限、目的、机制及相关状态，并在符合 Host 的一致性边界内提交；不能只在分析发起时检查。直接控制其他主体、正常世界效果及需额外保护核对的主体不能混淆。玩家最高授权和接管始终有效；重新授权不复活旧工作。Host 已接受而不可撤回的在途效果如实观察、对账，不声称已取消。提案、提交、准入、实际执行、观察、任务验收和 AI 归因分别记录。无原生幂等收据时不得承诺严格 exactly-once；结果不明先核对，不盲目重发。

## 5. 异步与运行位置

游戏逻辑不等待 SkyLyn 的复杂计算或命令规划。适配器只承担必要且有界的读取、转换、提交、反馈及原生同步成本；真实开销可测，不承诺物理零成本。允许合理的毫秒级观察差，不允许失效授权、错误资源账本或模拟失步。

运行位置可为游戏内、独立线程、WASM 沙箱、宿主允许的独立进程等。外部通信与计算必须由宿主合法支持；不以绕过沙箱、反作弊、比赛规则或可见性为解决迁移问题的方式。具体调度由 Runtime 落实，L0 提供预算估计，调用者定义查询时效。高层长计算不得阻塞宿主；旧结果须重新校验。工具不能满足硬截止时报告不支持。

## 6. 公平条件与运行配置（Q63）

标准配置基于对应人类玩家合法信息视角与标准游戏资源；优先代码 IO，不要求用图像或声音识别模拟人类。代码接口不等于透视权限。SkyLyn 可以超越人类反应、精度及并行控制能力；不要求人为限制至人类操作水平。具体宿主、比赛和玩家可另设反应时间、操作预算、合法功能范围。

| 配置示意 | 资源/信息 | 操作能力 |
|---|---|---|
| Assistance | 对应玩家合法资源和视角，功能域/实体选择性授权 | 宿主允许范围内充分发挥 |
| Standard Bot | 标准规则及合法视角 | 不强制人类化 |
| Human-like Opponent（可选） | 标准规则 | 明确配置的人类化限制 |
| Asymmetric PvE（可选） | 宿主公开且授权的额外规则、资源、能力或视角 | 依该模式约束 |
| Research | 明确实验条件、版本、种子、观察与资源权限 | 明确预算及配置 |

非对称模式是 Host 提供的合法条件，不是 SkyLyn 自行创造的权限。可为特殊规则写 L0 识别/解释器，例如原生 AI 工厂额外产出的机制；SkyLyn 本身 MUST NOT 实现凭空复制单位、资源注入或绕过原生规则的作弊逻辑。额外视野是独立观察授权，不是库存。若功能实际硬编码在原生 AI 内、并未暴露给 SkyLyn 或当前主体，记录能力缺口，不能在 SkyLyn 内仿造。标准和非对称结果不得混作公平比较。L0 识别条件；L1–L4 沿相同权责组织行动。

## 7. 接口测试与迁移

迁移分三个验证阶段，详见 CONFORMANCE 与 RM-010：

1. 接口契约：同规则、观察主体、初始状态、权限和操作，比较类型/单位、可见性、身份、准入、实际效果、时序、故障与缺口。
2. 核心差分：相同智能版本，使用同一合法输入/回放及真实宿主比较；允许声明的等价行为、非确定性及容差，不要求所有 tick 完全相同。
3. 性能与实际优势：测量调用/字节/复制、墙钟、CPU、内存、Host Tick 尾延迟、信息年龄、成果及资源损失；记录核心和适配改动范围。

旧适配器行为不是天然正确，预期以原生规则与真实事实确定；mock 通过不能替代实机。接口缺失、运行环境限制、机制语义差异和智能退化分别报告。接口等价及运行条件可比时才谈无损目标；不以 WASM 或其他技术名称推断能力。版本变化需有契约测试及差异清单。计划采用统一基础协议与域扩展，具体 IDL、ABI、传输和测试工具在多个实际项目验证后抽离。

## 8. 实现申报最小记录

```yaml
spec_version: "2.0"
interaction_contract_version: TBD
host_rules_and_session: TBD
adapter_version: TBD
deployment_and_permission: TBD
game_profile: standard
legal_observation_scopes: []
native_control_ports: []
semantic_extensions: []
unsupported_or_unknown: []
runtime_limits: {}
admission_and_effect_contract: TBD
contract_test_evidence: []
differential_and_host_evidence: []
status: UNTESTED
```

本文件以 Q43–Q53、Q57、Q63 为主要设计依据。API 类型是参考表示，实际统一标准由 VERA20K、Minecraft、SC2 等实现验证反哺。

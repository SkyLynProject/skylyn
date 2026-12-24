# SkyLyn RM-010：宿主交互抽象、接口契约与智能迁移

> **后续阅读导航（2026-12-24，不改历史正文）**：本备忘录原撰写时的 Q46 或 Q46–Q53 待确认措辞已由 [RM-011 / Q46–Q63](../research/RESEARCH-INDEX.md) 与 v2.0 回答；如遇“尚未获得答复”，查阅 [决策索引](../../skills/skylyn-development/references/DECISION-INDEX.md) 的最新语义与限定。不将历史未答状态重新列为待决。

> **版本说明（2026-12-20）**：本备忘录为 v2.0 形成之前的研究记录，保留原设计语境。现行权责以 [v2.0](../../ARCHITECTURE.md) 与 [最终答复 RM-011](../note/SkyLyn-RM-011-公平性能力优势与最终设计澄清.md) 为准；历史待决事项不再视为现行未决。原 v1.0 规范见 [归档](../archive/v1.0/README.md)。

*Host Interaction Abstraction, Interface Contracts and Intelligence Portability*

- 日期：2026-12-20
- 状态：研究备忘录 / Informative design and engineering guidance
- 基线：[Architecture v1.0](../archive/v1.0/ARCHITECTURE.md)、[CONTRACTS](../archive/v1.0/CONTRACTS.md)、[INVARIANTS](../archive/v1.0/INVARIANTS.md)、[CONFORMANCE](../archive/v1.0/CONFORMANCE.md)
- 设计依据：设计者 Q41–Q45 答复与 VERA20K AutoPlay 的原生接口 → WASM 迁移经历；延续 RM-002、RM-004、RM-007–009。
- 证据边界：AutoPlay 迁移困难为设计者报告，本轮未重审相关源码、WASM 接口、编译配置或性能数据；不能据此断言 WASM 技术本身不能实现复杂 AI。下述接口、部署及测试为工程参考，尚未冻结或实现，所有新增宿主场景 UNTESTED。中文研究稿，英文全文待译。

## 0. 核心命题

SkyLyn 是智能组织架构，不应直接依赖某个游戏的 SDK、原生对象布局、特定运行时或某种访问技术。设计者明确提出 SkyLyn、交互中间件、游戏三者之间的分离：SkyLyn 面向封装好的交互层；更换交互环境时，优先适配该层并验证其接口行为，保留已经取得的智能成果。

这个方向不同于单纯的跨游戏泛化。即使游戏完全相同，原生接口换成 WASM 插件接口，也可能因为 API、观察、事件、执行、预算及运行时能力差异而损失既有智能。研究目标是尽可能把迁移成本限制在交互适配与必要机制解释上，并能够区分**接口能力缺失、运行环境限制、领域语义差异、智能实现回归**。

“接口重新适配即可继续运行”是语义及能力等价条件下的目标，不是承诺在宿主不提供原能力时仍能无损运行。接口测试是验证迁移的第一道关卡，不能替代实际宿主与性能比较。

## 1. 两个正交的架构维度

```text
SkyLyn intelligence organization
  L0: rules, interpretation, advisors, mechanisms
  L1: decisions
  L2: organization, OA, commitments
  L3: actor autonomy
  L4: execution of valid intentions
                ↕
        Interaction contract (ports)
                ↕
   Interaction middleware / host adapters
   native plugin | WASM bridge | approved RPC | test host
                ↕
          Game / Host authority
```

图中的交互中间件不是 SkyLyn 的 L5 或新的决策层。L0–L4 仍按责任、权力与后果划分；三段交互结构是软件依赖、原生边界与运行部署维度。

读取、规则获取及合法事实事件不要求逐级通过 L4。L0 可查询规则来源，L2 可接收组织事件，L3 可读合法局部事实，L4 消费原生操作及效果。实际原生提交始终通过统一准入语义；若固定操作不需要独立 L3，可按原规范映射，不能因此绕开权限。

| 对象 | 拥有的责任 | 不应拥有 |
|---|---|---|
| 游戏/Host | 原生机制、真实状态、模拟时序、最终准入及效果 | 不要求知道 SkyLyn 私有任务账本 |
| 交互中间件 | 连接、类型与单位转换、合法观察、事件/命令适配、身份映射、协议版本、实际能力及错误报告 | 不擅自决策、编排 Task、改变玩家授权或伪造能力 |
| SkyLyn | L0–L4 的组织智能、语义解释、权限内选择与实际执行过程 | 不假定任意宿主都暴露原生内部状态或功能 |

原生准入可以部分由交互边界实现，但 Host 仍是最终权威；中间件不可替游戏批准非法操作。领域机制知识属于 L0；API 事实转换属于适配。一个物理库可同时容纳两部分，仍应区分其权限、语义与依赖。

## 2. 三类迁移及其可复用范围

| 迁移 | 示例 | 优先保留 | 必须验证 |
|---|---|---|---|
| 同游戏换接口 | VERA20K 原生 → WASM | 同一智能策略、组织契约及领域语义 | 观察、命令、权限、效果、事件、时序 |
| 同游戏换规则/MOD | 新武器、单位、配方 | 组织核心及已知机制 | L0 注册、特殊效果、兼容颗粒度 |
| 跨游戏 | VERA20K → Minecraft → SC2 | 职责、任务/资源契约、适用的通用语义及算法 | 宿主适配、新领域语义、实际能力 |
| 同接口换运行环境 | 本地进程、沙箱或宿主许可的进程间服务 | 逻辑语义及工具接口 | CPU、内存、持久化、并发与调用开销 |

不能把跨游戏的机制适配误当作重新写全部智能，也不能因为 API 名称相同就宣布行为等价。更换运行环境还可能涉及语言、ABI、依赖库及运行时能力，逻辑可复用不等于二进制可直接复用。

## 3. 交互契约的建议组成

建议采用窄而可组合的端口（Ports），而非让每个职责都拿到完整可变引擎对象。接口应具有明确的输入、输出、权限、实际语义、失败情况及时效。

| 端口 | 能力 | 主要消费者 |
|---|---|---|
| Session / Identity | 世界、存档、主体代次、规则与会话身份 | 全部相关职责 |
| Rule / Capability | 原生规则描述、机制支持、资源/单位类型与控制入口 | L0 |
| Observation | 合法状态快照、局部感知、分页/增量查询 | L0–L4 按授权 |
| Event / Change | 死亡、生成、搭载、物品变化、接管等合法变化 | L2 等有权职责 |
| Authority | 当前玩家委托、作用域、可用控制及撤销 | 所有执行和分派相关职责 |
| Command / Effect | 原生操作提案、准入收据、状态/效果、取消能力 | 执行职责、L2 对账 |
| Runtime / Storage（可独立部署端口） | 计时、预算、可用调度与存储能力 | Runtime、状态拥有者 |

并非所有游戏支持所有端口。缺失或不能证明的机制必须能表达，不伪造观察或成功。运行时/存储服务不一定由游戏提供；可以由宿主允许的 SkyLyn 部署环境提供。不要把所有平台服务塞进游戏接口，制造新的 God Interface。

### 3.1 能力与限制协商

```python
HostProfile:
    contract_version
    host_identity, rules_identity
    session_identity
    supported_observation_scopes
    supported_control_ports
    supported_native_mechanisms
    effect_confirmation_modes
    available_event_modes
    supports_cancellation
    runtime_constraints
    adapter_version

def attach(port):
    profile = port.describe()
    compatibility = verify_required_semantics(profile, requested_features)
    L0.register_supported_mechanisms(compatibility.confirmed)
    record_missing_or_unknown(compatibility)
    enable_only_compatible_and_authorized_work()
```

接口“存在”不等于实现完整能力。支持发出移动命令但无法确认到达、只能读取有限单位、不能取消操作、每 tick 只能调用有限次等差异，都应通过契约表达。具体需求与能力按用途比较，不允许静默假成功。

### 3.2 状态、身份与合法观察

```python
Observation:
    session_id, host_tick
    subject_id, generation
    principal, scope
    observed_at, revision
    known_values, unknown_fields
    evidence_ref

ChangeEvent:
    event_id, session_id
    subject_id, generation
    event_kind
    observed_at, causal_order_if_available
    evidence_ref
```

适配器不得把不可见或未获得授权的对象提供给 SkyLyn。实体暂不可见、实际消失、ID 被复用必须区分。Host 不提供可靠全局序号时，不能伪造全局因果顺序；可使用受支持的游标、快照及重新核对。轮询接口可转换为有明确证据的变化事件，但无法观察到的短暂中间状态仍应标记未知，不虚构完整事件流。

L2 是组织过程记录的所有者；中间件可以缓存原生映射、事件游标及传输状态，却不形成平行的 Task/OA 权威。缓存应带会话、观察主体、规则版本与时间。

### 3.3 操作提案与真实效果

```python
CommandProposal:
    operation_id
    session_id
    actor_id, actor_generation
    control_port
    task_ref, intent_ref
    authority_epoch, relevant_revision
    mechanism_id
    parameters
    preconditions, affected_subjects

CommandReceipt:
    operation_id
    admission_status
    native_reference_if_available
    accepted_at
    failure_reason

EffectObservation:
    operation_id_if_provable
    native_effect
    evidence, observed_at
    attribution_status
```

```python
def submit(proposal):
    actual = port.read_current_admission_context(proposal)
    if not valid_current_authority_and_identity(proposal, actual):
        return REJECTED
    if not valid_current_mechanism_and_scope(proposal, actual):
        return REJECTED
    return port.native_admit(proposal)  # current host boundary
```

准入的最终检查与实际提交之间必须有符合 Host 的一致性保护，不能只在生成提案时检查一次。`accepted` 表示 Host 接受，不等于效果已发生。异步回执、已提交无法撤销动作、请求重试、结果未知应明确区分；没有原生幂等支持时不能承诺 exactly-once。重复投递应按真实协议核对而非盲目重试。

L4 的复合技能（例如到达位置、完成采集准备）可以利用 L0 提供的组合工具，但不应为了迁移把自主规划、任务目标、全部运行过程隐藏在一个交互层 `do_everything()` 内。若游戏原生已有完整路径或行为操作，可作为明确声明的原生能力接入；其语义与实际限制需记录。

## 4. 交互层与 L0 的分工

设计者 Q44 的机制颗粒度为接口设计提供基础：适配器负责可靠取得数据并转换原生格式，L0 根据实际机制解释行为意义。

例如枪械 MOD：交互层返回 Host 规定的射速、伤害表达、距离、后坐及相关机制信息，明确单位与来源；L0 解释这些特征、识别合适的语义与已知类别、提供计算与经验比较。若原生单位字段本身表示不同机制，适配器须保留差异，不能简单改字段名就说相同。

```text
Host-specific representation
    -> loss-aware native data mapping (interaction adapter)
    -> supported semantic capabilities (L0)
    -> reusable decision / task / autonomy / execution contracts
```

跨宿主可共享语义不意味着所有对象都必须使用同一份巨大类型枚举。建议最小稳定通用契约 + 可版本化的领域扩展 + 显式未知机制。扩展不应自动进入所有层的专项分支；适用职责、需要的原生操作和可验证效果按 RM-004 注册。接口层不能无声丢弃可能影响动作后果的字段。

## 5. WASM 与运行位置

据设计者报告，早期 VERA20K AutoPlay 原生实现耦合较强，后来提供 WASM 助手/AI 接口时，复杂 AI 的迁移和旧成果保留困难。当前尚无完整接口清单、预算或实机性能证据，不能将这一问题归因于 WASM 指令集本身。

需要分开检查：

- **接口能力**：原生规则、观察、命令、身份、事件及效果是否仍可合法取得。
- **执行环境**：计算预算、并发、内存、持久化、可用依赖及宿主调用时序是否支持现有算法。
- **协议成本**：跨边界调用、序列化、数据复制、事件丢失、通信延迟。
- **组织耦合**：智能是否在内部直接读取宿主指针、使用平台类型、调用原生函数或依赖引擎 tick。
- **部署权限**：能否合法地将部分计算放到宿主外；游戏及多人规则是否允许相关接口。

可能的部署形式（工程候选）：

```text
A. Native:    Host <-> Native adapter <-> SkyLyn
B. In-WASM:   Host <-> WASM adapter   <-> SkyLyn (inside sandbox)
C. Split:     Host <-> approved bridge <-> SkyLyn service
D. Test:      Deterministic mock/replay <-> same SkyLyn contract
```

C 仅在宿主明确支持并允许外部通信与计算时可采用；不以绕过沙箱、反作弊、观察或权限限制为迁移方案。若 Host 不支持必要功能，应如实降级、报告或要求新增公开接口，不能用假适配证明“无损”。是否将 SkyLyn 整体部署在 WASM 内，还是交互端在宿主、计算在外部，仍需 Q49 确认设计偏好及各领域宿主条件。

WIT / WebAssembly Component Model 可作为类型化导入、导出和资源句柄的参考，不要求当前 VERA20K WASM 已实现该规范，也不冻结 WIT、Rust ABI、RPC 或任何传输技术。关键是契约语义，而非接口生成工具的名字。

## 6. 迁移验收：先证明接口，再证明智能

设计者提出迁移时可直接测试交互层接口作对比。这适合形成两阶段研究协议，再加实际性能验收：

### 6.1 第一阶段：接口契约测试

在相同宿主规则、初始场景、观察主体和权限下，对旧原生适配与新适配执行相同合法测试操作，分别收集：

| 测试维度 | 比较内容 |
|---|---|
| 类型及字段 | 含义、单位、精度、未知值、缺省值 |
| 合法观察 | 可见集合、快照、增量与合法范围 |
| 身份及生命周期 | 生成、死亡、ID 复用、搭载、世界切换 |
| 权限 | 开关、实体范围、受影响主体、撤权及重新授权 |
| 操作 | 规则、前置、目标、接受/拒绝、取消能力 |
| 真实效果 | 宿主实际改变、证据及不确定归因 |
| 时间 | 观察年龄、提交延迟、反馈、事件顺序及预算 |
| 故障 | 超时、乱序、重复、接口不可用、重启 |

```python
def check_adapter(adapter, fixture):
    profile = adapter.describe()
    expected = fixture.required_semantics
    assert_or_report_missing(profile, expected)
    state = adapter.observe(fixture.authorized_request)
    compare_semantics(state, fixture.expected_observation)
    receipt = adapter.submit(fixture.valid_proposal)
    effect = observe_actual_effect_under_host_rules(adapter, receipt)
    compare_admission_and_effect(receipt, effect, fixture)
    verify_revocation_and_identity_boundary(adapter, fixture)
```

不能因为旧适配实现错误而把旧行为当作正确规范。预期以合法原生规则和可观测事实确定。对相同语义允许合法数值容差、事件时效范围、非确定性和可比较分布；权限与实际效果的硬约束不能被容差抵消。测试替身可快速覆盖契约，但不能认证真实宿主。

### 6.2 第二阶段：保持核心不变的差分测试

```text
SkyLyn core version C
    + adapter A (native)  -> result A
    + adapter B (WASM)    -> result B
```

优先使用固定规则、种子、需求、授权、初始状态及相同计算条件。同一合法观察序列可通过回放送入两个适配入口，比较智能的任务、意图和操作提案；真实 Host 的反馈闭环则比较可验收结果、实际资源、效率与质量。

严格逐 tick 相同不总是目标：异步信息、等价动作、随机性可能产生不同但同样有效的行为。应预先定义接口等价要求和任务质量允许差异，并将权限违例单列。若同样输入给核心得出不同策略，核对输入规范、随机种子、状态和时序，不能只凭最终胜负猜测原因。

### 6.3 第三阶段：实际运行成本及适配差额

同样功能的 API 可能因边界调用成本而使实际表现退化。记录 Host Tick/帧、调用次数及字节、复制成本、CPU/内存、队列等待、信息年龄、首个可用结果时间、最终有效产出。

| 差异来源 | 处理方向 |
|---|---|
| 新接口缺少机制 | 明确 capability gap，补充获准接口或降级 |
| 接口类型/时序差异 | 修复适配、契约映射、缓存/事件处理 |
| 预算不足或桥接成本 | 在授权范围内优化批处理、增量、计算部署 |
| 核心仍依赖具体宿主 API | 解耦并验证智能结果 |
| 同等能力下行为/质量下降 | 定位回归，不用架构名称掩盖问题 |

“不退化”应成为迁移验收目标，而不是设计先验。只有在完整能力及相当运行条件下才有可比较的无损要求。允许部分兼容模式但必须公开缺失及受影响的任务。核心代码改动范围、适配代码改动及 L0 规则扩展分开统计。

## 7. 防止交互中间件成为新的上帝文件

```text
skylyn-core/       logical responsibility contracts, reusable organization
domain-l0/         native rule interpretations and supported mechanics
interaction-api/   semantic ports, types, versioned contracts
adapters/          native / wasm / test implementations
runtime/           actual scheduling, transport, storage implementations
tests/             port conformance, replay, integration, performance
```

只是建议目录；主仓库仍保存研究资料，实际代码在独立实现仓库。逻辑职责不等于物理目录。依赖原则：核心依赖交互契约，而不是具体适配器；运行时装配选择实际适配器。核心不能通过所谓通用 Context 取得未经约束的原生指针、调用宿主私有 API 或修改所有组织状态。适配器不得引入矿工、战斗、生产等实际任务规划逻辑。

合理的领域特化不应被视为错误。原生技能适配、L0 解释、特定算法及已有 Host 服务都可以存在，但不因适配方式变化重写无关管理逻辑。

建议开发 Agent 先交付如下映射（不要求所有字段成为最终 ABI）：

```yaml
interface_migration:
  source_adapter: TBD
  target_adapter: TBD
  core_version: TBD
  native_rules_identity: TBD
  supported_observations: []
  supported_control_ports: []
  native_effect_semantics: []
  unsupported_or_unknown: []
  runtime_limits: []
  authority_and_identity: TBD
  mapping_and_unit_conversions: TBD
  source_core_dependencies_on_host: []
  contract_tests: []
  differential_replay: []
  host_integration: []
  measured_cost_and_quality: []
  evidence_status: UNTESTED
```

## 8. 参考场景（全部 UNTESTED）

| ID | 研究场景与验收 |
|---|---|
| R10-S01 | 同一 Host 原生接口和 WASM 接口映射；相同合法输入的观察/操作/效果语义可比较 |
| R10-S02 | 同名字段单位、缺省及未知语义变化；不会将未知伪装为零或成功 |
| R10-S03 | 两种接口可见范围不同；不泄露受限信息，报告能力差额 |
| R10-S04 | 关闭/重开托管、旧异步回执；两适配均遵守当前授权、主体代次和任务身份 |
| R10-S05 | 多人载具与战斗要塞；独立控制端口和组合资源正确映射，避免错误能力并集 |
| R10-S06 | 原生接受、迟到效果、重启、重复请求；效果与因果分别记录，不盲目重发 |
| R10-S07 | 新 MOD 使用已知机制及陌生标签；以机制识别而非身份专项分支 |
| R10-S08 | 接口缺少必要原生操作；明确不足、选择已支持方案或反馈，不能虚构等价 |
| R10-S09 | WASM 预算、调用开销与合法部署变化；独立记录运行限制与智能质量 |
| R10-S10 | 同版本核心使用两个适配器的回放与实机比较；报告差异、失败、复杂度和成果 |
| R10-S11 | 跨游戏迁移；核心契约保留，统计必要 L0 和原生适配及智能修改范围 |
| R10-S12 | 交互服务异常、玩家干预及恢复；隔离故障，基于实际事实重新建立有效关系 |

主要对应 LAYER-01/02、KNOW-01–06、AUTH-01–05、EFFECT-01/02、RES-03、ASYNC-01–03、EXT-01/02。以上不新增 MUST，不认证任何原生/WASM 实现。

## 9. 相关研究及待讨论事项

- Alistair Cockburn, [Hexagonal Architecture / Ports and Adapters](https://alistair.cockburn.us/hexagonal-architecture)：在应用边界定义有语义的端口，用不同适配及测试替身隔离外部技术。与本轮交互层设计直接相关，但不替代 SkyLyn 的五层权责。
- WebAssembly Component Model, [WIT reference](https://component-model.bytecodealliance.org/design/wit.html)、[Worlds](https://component-model.bytecodealliance.org/design/worlds.html)：接口导入导出、资源及运行环境契约可作工程参考。是否采用取决于实际宿主支持。
- 相关文献主页及文档本轮检索于 2026-12-20，未进行系统性全文综述，未据此断言 SkyLyn 首创或 WASM 迁移已验证。

工作原则候选 P38 宿主交互与智能组织解耦、P39 机制语义与能力差额显式化、P40 接口契约优先的可迁移性验证。

进一步问题 Q46–Q53 见 [RESEARCH-INDEX](../research/RESEARCH-INDEX.md)。特别是 L1 信任与权威、共享载具控制、复合原生操作边界、可许可的部署位置、能力缺失、事件/时态、交互契约演进及跨域适配的颗粒度。它们尚未获得设计者答复；本文件不将参考方案冻结为 ABI。

## 10. Q46–Q53 收口

Q46–Q53 已获答复：上级权威、共同妥协、原子/复合操作、异步非阻塞、分级兼容、L2 时态/L0 推算、版本化接口及统一基础协议/领域扩展。当前规范见 [INTERACTION](../../INTERACTION.md) 与 [L0-SDK](../../L0-SDK.md)，研究来源见 RM-011。运行位置服从 Host 合法能力；原生/WASM 迁移尚未实测。

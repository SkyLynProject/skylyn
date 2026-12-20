# Related Work / 相关研究文献索引

更新：2026-12-20。汇总此前研究讨论及 RESEARCH、RM-005 中的相关工作入口。文献用于理论支撑、研究问题与比较设计，不是对 SkyLyn 的有效性、原创性或优越性的证明。此次整理沿用先前检索资料；未重新核验全部全文、出版细节或链接。未给出确定 DOI 的条目保留题名/作者检索入口，正式投稿前逐项核对。

## A. 人机协作、无障碍与部分托管

| 文献或入口 | 研究关系 |
|---|---|
| *The Role of Partial Automation in Increasing the Accessibility of Digital Games* (2021), [DOI](https://doi.org/10.1145/3474693) | RM-001/006：选择性输入与辅助；比较 SkyLyn 的任务及功能域委托 |
| *Shared Control for Game Accessibility: Understanding Current Human Cooperation Practices to Inform the Design of Partial Automation Solutions*, [arXiv:2509.02132](https://arxiv.org/abs/2509.02132) | 玩家与协助者之间的行动分工、沟通和领导权；预印本入口 |
| *Game Accessibility Through Shared Control for People With Upper-Limb Impairments*, [arXiv:2601.11218](https://arxiv.org/abs/2601.11218) | 人类协助、部分自动化、真实用户评价；预印本入口 |
| *GamePals: A Shared Control Framework for Video Game Accessibility*, [DOI](https://doi.org/10.1145/3797867.3841212) | 对比共享控制框架、游戏集成和委托粒度 |
| Parasuraman, Sheridan & Wickens (2000), *A Model for Types and Levels of Human Interaction with Automation*, [DOI](https://doi.org/10.1109/3468.844354) | 自动化信息获取、分析、决定、实施；职责分离 |
| Horvitz (1999), [*Principles of Mixed-Initiative User Interfaces*](https://www.microsoft.com/en-us/research/publication/principles-mixed-initiative-user-interfaces/) | 混合主动性与交互 |
| Miller & Parasuraman (2007), *Designing for Flexible Interaction Between Humans and Automation* | 监督控制与灵活委托；RM-005/006 |
| Scerri et al., *Towards Adjustable Autonomy for the Real World* | 条件式控制权转移、动态自治 |
| Amershi et al. (2019), *Guidelines for Human-AI Interaction*, [DOI](https://doi.org/10.1145/3290605.3300233) | 玩家理解、纠正与配置 |
| Endsley & Kiris (1995), *The Out-of-the-Loop Performance Problem and Level of Control in Automation* | 接管、态势理解风险；不推导强制交接界面 |
| Lee & See (2004), *Trust in Automation: Designing for Appropriate Reliance* | 适当信任；避免盲目扩大权限 |

研究问题：完整托管能力是否提高部分辅助质量？输入、技能、任务、功能域和组织级辅助如何比较？应使用实际玩家需求、可用性、操作负担及参与感，而非只比较胜率。AutoPlay v4 功能来自设计者报告，尚无本轮独立复测或用户研究数据。

## B. 持续意图、组织与多智能体规划

| 文献或入口 | 研究关系 |
|---|---|
| Levesque, Cohen & Nunes (1990), [*On Acting Together*](https://www.sri.com/publication/on-acting-together/) | 联合意图、协作终止、相关成员获知 |
| Grosz & Kraus (1996), *Collaborative Plans for Complex Group Action*, [DOI](https://doi.org/10.1016/0004-3702(95)00103-4) | SharedPlans、部分知识与共享承诺 |
| Tambe (1997), *Towards Flexible Teamwork*, [DOI](https://doi.org/10.1613/jair.433) | STEAM、协作修复、选择性通信 |
| Smith (1980), *The Contract Net Protocol: High-Level Communication and Control in a Distributed Problem Solver* | 任务分派与协商；SkyLyn 保留 L2 编排权 |
| Gerkey & Matarić (2004), *A Formal Analysis and Taxonomy of Task Allocation in Multi-Robot Systems*, [DOI](https://doi.org/10.1177/0278364904045564) | 任务匹配、成员与资源调度 |
| *BDI Agent Architectures: A Survey*（先前检索入口） | L1 与 L3 持续意图、主观判断与事实 |
| Erol, Hendler & Nau (1994), [*HTN Planning: Complexity and Expressivity*](https://aaai.org/papers/01123-aaai94-173-htn-planning-complexity-and-expressivity/) | 任务分解、方法和前置条件 |
| Fox & Long (2003), *PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains*, [DOI](https://doi.org/10.1613/jair.1129) | 持续条件、时态效果与互斥 |
| *Cooperative Multi-Agent Planning: A Survey*；*Domain-Independent Multi-Agent Plan Repair* | 任务效果冲突、依赖、局部修复；后续核对版本 |
| Orkin (2006), *Three States and a Plan: The AI of F.E.A.R.* | 游戏实时规划、机制复用 |
| van den Berg et al. (2011), *Reciprocal n-body Collision Avoidance*, [ORCA 项目](https://gamma-web.iacs.umd.edu/ORCA/) | 局部避碰；不可直接移植数学保证 |
| *Why Do Multi-Agent LLM Systems Fail?*（MAST 研究） | 系统设计、协作不一致与结果验证；后续核对正式版本 |

相关 RM-003–007。重点比较任务持续意图、组织协作、成员生命周期和授权，而非将相似术语当作架构等价。

## C. 规则理解、经验与实时计算

| 文献或入口 | 研究关系 |
|---|---|
| Genesereth, Love & Pell (2005), *General Game Playing: Overview of the AAAI Competition* | 规则表达及未见游戏/机制 |
| General Video Game AI (GVGAI) 研究及基准 | 未见环境、规则解释与泛化 |
| Aamodt & Plaza (1994), *Case-Based Reasoning: Foundational Issues, Methodological Variations, and System Approaches*, [DOI](https://doi.org/10.3233/AIC-1994-7104) | 案例检索、复用、修订、保留；经验不代替事实 |
| Kaelbling, Littman & Cassandra (1998), *Planning and Acting in Partially Observable Stochastic Domains*, [DOI](https://doi.org/10.1016/S0004-3702(98)00023-X) | 不完全观察、信息价值 |
| Dean & Boddy (1988), *An Analysis of Time-Dependent Planning* | 实时求解、任意时间算法 |
| Yates et al. (2021), *Age of Information: An Introduction and Survey*, [DOI](https://doi.org/10.1109/JSAC.2021.3065072) | 信息新鲜度、时效与用途 |
| Lamport (1978), *Time, Clocks, and the Ordering of Events in a Distributed System*, [DOI](https://doi.org/10.1145/359545.359563) | 事件顺序、跨时态关系 |

相关 RM-002/008/009。标准模型与经验应分别记录误差与适用条件。不能假设概率可知，也不要求完整 POMDP 或机器学习。

## D. 生命周期、验证与研究环境

| 文献或入口 | 研究关系 |
|---|---|
| Garcia-Molina & Salem (1987), *Sagas*, [DOI](https://doi.org/10.1145/38713.38742) | 长期任务的部分效果与补偿；游戏世界不一定可逆 |
| Newcombe et al. (2015), *How Amazon Web Services Uses Formal Methods*, [DOI](https://doi.org/10.1145/2699417) | 工业状态模型与反例 |
| [TLA+ 工具](https://lamport.org/tla/tools.html)、[示例库](https://github.com/tlaplus/Examples) | 有限状态模型、TLC |
| Claessen & Hughes (2000), *QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs* | 属性测试、随机化与反例 |
| *Shield Synthesis: Runtime Enforcement for Reactive Systems* | 运行时约束；不能据此赋予准入模块战略权 |
| microRTS 研究环境 | 简化宿主、可重复比较；研究用途不同于 SkyLyn 契约参考环境 |

相关 RM-007/009/TR-001。本文不新增依赖、不下载外部代码，不复制论文全文。正式文献综述应记录检索日期、数据库、关键词、纳入标准、准确书目及全文差异分析。

## E. 下一步阅读优先级

1. 部分自动化与灵活委托（A）：厘清 SkyLyn 起源及可测贡献。
2. SharedPlans / STEAM / 多智能体任务分配（B）：对比协作与分域管理。
3. 案例推理、规则理解及 Anytime（C）：支持双顾问与实时优势。
4. TLA+、长期事务、属性测试（D）：将已有契约转化为可执行的反例研究。

文献条目只提供研究路线，需以实际宿主验证和公平对照建立证据。研究主仓库的现有引用及许可见 [CITATION](CITATION.md)。

## F. 宿主接口与迁移（RM-010）

本轮核对公开来源（2026-12-20）：Alistair Cockburn 的 [Hexagonal Architecture / Ports and Adapters](https://alistaircockburn.us/hexagonal-architecture)，以及 WebAssembly Component Model 的 [WIT Reference](https://component-model.bytecodealliance.org/design/wit.html) 和 [Worlds](https://component-model.bytecodealliance.org/design/worlds.html)。前者支持通过语义端口、适配器与测试替身隔离外部技术；后者为类型化组件接口和运行环境能力契约提供工程参考。它们不保证特定游戏 WASM 接口的功能或性能，也不证明 SkyLyn 的智能迁移已经实现。

# 天翎 · SkyLyn

<img src="assets/skylyn-logo.svg" alt="SkyLyn · 天翎 标志" width="160">

*Independent minds, shared purpose. — 各自思考，共同行动。*

**面向无障碍与人机协作的、基于规则的分层自主行动架构**  
*A rule-grounded hierarchical agency architecture for accessible and cooperative game AI.*

研究纲领 v0.1 · 2026-12-16 · 工作稿

## 宗旨

游戏中的决策能力不应受限于玩家的操作能力。天翎起源于 AutoPlay
无障碍项目，希望让行动不便的玩家能够按照自己的意愿参与游戏，
也让操作资源有限的移动端玩家减少重复操作。它不是以替代玩家为唯一目标，
而是把执行意图所需的行动能力提供给玩家及其他合法的决策者。

SkyLyn 的核心主张是：**让规则解释产生知识，让宏观决策组织任务，
让个体保有局部自主权，让游戏以真实结果约束行动。**

完整系统应当具备独立托管能力；玩家可在授权范围内选择由系统承担哪些职责。
LLM 可以参与高层决策，却不是低层实时操作的必需依赖。
这里研究的是行动能力的组织，而非某个游戏的固定打法。

## 五层架构

| 层 | 职责 |
|---|---|
| L0 · Interpretation | 从实际规则、可见状态与环境解释能力，提供评估和候选 |
| L1 · Decision | 选择全局目标、优先级和战略方向 |
| L2 · Coordination | 拥有全局任务、资源承诺、跨实体计划与协作 |
| L3 · Actor Autonomy | 单实体依据自己的能力完成任务，自主选择局部方法 |
| L4 · Execution | 执行获准行动，经过唯一的宿主命令边界 |

L2 不决定每个实体的微观路线；L3 不把队友的能力当作自己的能力。
游戏机制、可见性和玩家授权是硬约束，不是可由策略得分抵消的偏好。

**完整文档导航见 [docs/README.md](docs/README.md)。**

**开发 Agent：先查既有决定，再提出新问题。** [决策检索流程](docs/research/DECISION-WORKFLOW.zh.md) · [决策索引](skills/skylyn-development/references/DECISION-INDEX.md) · [Skill](skills/skylyn-development/SKILL.md)。

**当前开发基线：SkyLyn v2.0（2026-12-20）**  
Q01–Q63 为冻结设计基线；Q64–Q72 及后续资源、许可与治理讨论已形成研究补充。请首先阅读 [统一规范](ARCHITECTURE.md)、[工程参考](REFERENCE.md) 与 [版本迁移](docs/research/V2-MIGRATION.md)。  
研究资料：[RM-001–023 与问题索引](docs/research/RESEARCH-INDEX.md) · [相关文献](docs/research/RELATED-WORK.md) · [TR-001](docs/research/TR-001-形式化验证与实证研究体系.md)。v2.0 是设计基线，不是实测认证。

**2026-12-22 研究更新**：[后续设计补充](docs/research/POST-V2-DESIGN.md) · [行动经济性与外部资源（RM-013）](docs/note/SkyLyn-RM-013-行动经济性场景资源与机会保留.md) · [Rust 公共工具](crates/skylyn-tools/README.md)。冻结规范未改，新增工程研究待实证。

**2026-12-23 共享机制 v1.1**：[SHARING 中文](SHARING.zh.md) / [English](SHARING.md) · [主仓库共享目录](sharing/README.md)。新增/更新贡献统一在主仓库登记，原 Reference 保留历史来源。CAP-001 已收录安全摘要，RG 保留历史指针；不改变 v2.0。

## 研究主仓库

本仓库维护跨游戏设计、研究论证、论文准备、项目关联及独立可复用的 Rust 公共工具。
各领域独立拥有实现代码、CI、测试、历史对局、实验数据与开发记录。
领域实现之间通过仓库链接关联，不将具体游戏实现并入主仓库；
**完整清单与远端地址见 [PROJECTS.md](PROJECTS.md)**。

**研究纲领 v0.1（工作稿）** — 回答「为什么这样设计」：

- [MANIFESTO.md](docs/research/MANIFESTO.md)：正式设计纲领、概念定义、五层权责与必要约束。
- [RESEARCH.md](docs/research/RESEARCH.md)：论文方向、待检验的研究假设、评价协议和相关工作。
- [CITATION.md](docs/research/CITATION.md)：引用方法与学术署名约定。
- [LICENSE](LICENSE)：Apache-2.0 软件许可；[LICENSE-DOCS](LICENSE-DOCS)：研究材料许可范围。
- [TRADEMARKS.md](docs/policy/TRADEMARKS.md)：项目名称与标识使用政策。

**架构规范 v2.0（当前统一开发基线）** — 回答「工程上必须遵守什么、如何验收」：

| 文档 | 作用 |
|---|---|
| [ARCHITECTURE](ARCHITECTURE.md) | 宗旨、五层权责、持续发展与异步 |
| [CONTRACTS](CONTRACTS.md) | 委托、任务、OA、协作、生命周期 |
| [INVARIANTS](INVARIANTS.md) | 强制行为不变量 |
| [INTERACTION](INTERACTION.md) | 宿主交互、迁移、标准公平及非对称配置 |
| [L0-SDK](L0-SDK.md) | 规则解释、候选、妥协、时效及经验契约 |
| [REFERENCE](REFERENCE.md) | 非强制工程参考、数据类型与场景 |
| [CONFORMANCE](CONFORMANCE.md) | 验收、形式化及实证评价 |

[历史 v1.0](docs/archive/v1.0/README.md) 四份原文完整归档，哈希见 [PROVENANCE](PROVENANCE.md)；[版本迁移说明](docs/research/V2-MIGRATION.md) 记录语义变化。当前规范为中文权威文本，英文完整译文待制作。研究纲领 v0.1 仍是历史动机，不替代 v2.0。

> VERA20K、Minecraft、SC2 继续依据统一语义验证，成熟的通用框架从实证抽离；独立的基础 Rust 工具可先行试验。不要求立即使用同一实现。新增验收尚未运行。

**实现项目（独立仓库，通过链接关联）**：

- `skylyn-vera20k`：第一个实现项目，红色警戒 2 / VERA20K。
- `skylyn-sc2`：StarCraft II 方向的实现项目。
- `skylyn-minecraft`：Minecraft 方向的实现项目，目前仅有本地仓库。
- `vera20k-autoplay`：SkyLyn 之前的 AutoPlay 工作，早期设计证据来源。

各实现是独立仓库，主仓库不使用 Git submodule，也不记录 gitlink。
新增项目时在 [PROJECTS.md](PROJECTS.md) 登记项目名、定位与仓库地址，
不要把具体游戏实现提交到主仓库；主仓库维护 Cargo workspace 下的公共工具，领域项目可以按需调用。
具体行为与复现版本以各实现仓库的 commit/tag 为准。

## 命名、许可与引用

中文名称为 **天翎**，英文展示为 **SkyLyn**，技术标识统一使用 `skylyn`。

### 已发布技术报告与 DOI

Yang, Haojun; Chen, Botao (2026). *SkyLyn: A Rule-Grounded Architecture for Delegated Autonomy and Cooperative Game Intelligence*. Technical Report, version `1.0-RC3`, Zenodo, 2026-12-23. DOI: **[10.5281/zenodo.25557639](https://doi.org/10.5281/zenodo.25557639)** · [Zenodo 记录](https://zenodo.org/records/25557639) · CC BY 4.0。

报告包含英文技术报告、中文阅读版、可编辑 LaTeX 与 Markdown 源码、架构插图、选定实验数据与统计复现脚本；**未经正式同行评审**，不宣称完整架构符合性或经实验确立的无障碍收益。可编译源码与发布镜像见 [SkyLynProject/skylyn-paper](https://github.com/SkyLynProject/skylyn-paper)（标签 `1.0-RC3`）；规范与引用入口见 [CITATION.cff](CITATION.cff) 与 [学术引用](docs/research/CITATION.md)。
名称表达获得行动能力后如翼展于天空的自由感。
历史代号 Starweave / 星织 已停止用于新工作。
领域实现采用 `skylyn-<domain>` 的命名约定。

## 开放许可与研究信用

软件（本次新增 Rust 工具）采用原版 [Apache-2.0](LICENSE)，允许商业化、修改、闭源二进制发行及独立创新，保留标准许可规定的归属信息。新原创研究资料采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；历史文稿与冻结规范保留原 CC BY-SA 4.0，具体范围与重新授权边界见 [LICENSE-DOCS](LICENSE-DOCS)。[NOTICE](NOTICE) 记录项目来源。独立领域仓库许可不自动变更。

官方标志 `assets/skylyn-logo.svg` 不在上述软件或研究文稿授权范围内；名称及标识见 [TRADEMARKS](docs/policy/TRADEMARKS.md)。不开源限制性参赛条款、不在 NOTICE 增加限制，保护研究信用与真实身份不妨碍独立使用。

- [GOVERNANCE](GOVERNANCE.md)：创始人主导的开放治理，尊重各贡献者的实际权利。
- [CONTRIBUTING](CONTRIBUTING.md)、[DCO](DCO.md)：开放贡献、来源确认、不默认要求版权转让。
- [RESEARCH-INTEGRITY](RESEARCH-INTEGRITY.md)：引用真实原始作者、来源及版本，区分原始工作、复现和独立贡献；没有 DOI 也应准确引用。
- [REPRESENTATION-POLICY](REPRESENTATION-POLICY.md)、[COMPETITION-POLICY](COMPETITION-POLICY.md)：代表 SkyLyn 及其贡献者需相应明确授权；独立研究、复用、合法参赛和正常引用无需官方代表授权。
- [PATENT-POLICY](PATENT-POLICY.md)、[THIRD-PARTY-NOTICES](THIRD-PARTY-NOTICES.md)：保护公共成果，尊重独立发明，核对第三方许可。
- [CITATION.cff](CITATION.cff)、[学术引用](docs/research/CITATION.md)、[CONTRIBUTORS](CONTRIBUTORS.md)：科研信用与实际署名。

技术报告 DOI 与报告作者署名已按 Zenodo 记录核实（见上节）；其余权属、历史重新授权与完整贡献清单仍待维护者确认；不虚构姓名、注册、出版或学术元数据。当前新 Rust 工具已在本机通过离线单元测试（非宿主验证），新增研究场景未执行。

## 2026-12-23 · DR-001 后续工程研究

[中文开发入口](docs/research/DR-001-ENGINEERING-SUPPLEMENT.zh.md) · [English navigation](docs/research/DR-001-ENGINEERING-SUPPLEMENT.md)。新增 RM-016–019，覆盖 DR-Q01–45 及 S01：显式约束/默认自治、L0 能力成熟度及条件经验、线程池式资源与协作服务、公共模板及基准防退化。其他实现项目可按需采用，48项候选场景均 UNTESTED；冻结 v2.0 和历史研究基线不变。

## AI 开发速查 / Agent development skill

[SkyLyn Development Skill](skills/skylyn-development/SKILL.md) · [速查表](skills/skylyn-development/references/QUICK-REFERENCE.md) · [维护手册](skills/skylyn-development/references/maintenance.md) · [公共 Rust 工具维护](skills/skylyn-development/references/tools.md)。

研发入口 0.5.0，覆盖现有 RM-001–023 的主题索引、工程化参考主题及原始问答/场景表行导航。AI 按任务查表、精读源文、验证真实路径，再贡献新发现。无需每次加载全部研究文稿。独立项目由本地 AGENTS.md 接入；可使用固定版本便携 Skill。未修改冻结 v2.0 或任何领域实现。

## CAP-001 · AP120 失败经验
[RM-020](docs/note/SkyLyn-RM-020-机会生命周期动态前置条件与跨任务连续性.md) · [共享成果索引](sharing/INDEX.md)。新增机会生命周期、动态依赖重验证、共同目的进展与测量有效性；CAP-S01–07 均 UNTESTED。Skill v0.2.0 已增加相应查询入口。

## 2026-12-23 · 工程化参考（Reference 研究成果融合）

[工程化参考](docs/research/工程化参考.md) 按 16 个主题（T01–T16）记录对参考库工程研究的目的、来源、认识、适用条件、自主实现与验证限制，并说明审查取舍和权利边界；[离线复现记录](docs/research/verification/engineering-reference-repro.txt) 保留本轮实际运行结果。Skill 0.3.1 延续 ENG-05–ENG-14 与 C13–C16；本次增加独立编写的工坊教学实例（7 项单测 PASS），并修正 `skylyn-tools` 0.2.0 未发布候选的回归判定（原候选报告 24 项单测 PASS；修订源码的 Rust 检查 BLOCKED）。上传 Reference 包的 824 项教学模型与 36 项 RG 离线测试重新运行通过，但全部真实宿主、阈值校准与规范验收仍 UNTESTED；冻结 v2.0 未修改。

## 2026-12-24 · DR-002: 五层自主组织与 L0 模块化
[中文详细开发约定](docs/research/DR-002-ENGINEERING-SUPPLEMENT.zh.md) · [English](docs/research/DR-002-ENGINEERING-SUPPLEMENT.md) · [研究与验证索引](docs/research/RESEARCH-INDEX.md)。维护者确认五层互信自治、可选 L1→L4 精细控制、干预成本、由 L0 工具支持的灵活 L1→L2 政策，以及 L0 可注册和可组合模块。RM-021–023 和 Skill 0.4.1 将这些方向及后续 D06–D08 澄清（按真实场景选控制颗粒度、同一对象多维多精度工具、L1 自由安排持久 Task）转成候选工程契约与29项 UNTESTED 真实 Host 场景；独立教学模型17项单测 PASS，不是实际游戏验收。冻结 v2.0、领域实现和公共 Rust API 未改。

## 开发知识复用（Skill 0.5.0）
[中文流程](docs/research/DECISION-WORKFLOW.zh.md) / [English](docs/research/DECISION-WORKFLOW.md)。134条已知决定、限定与明确待研究问题的来源导航；先查原文、修正关系及项目版本，只有真实新增差额才提问，未命中不等于未决定。领域项目显式接入 [adoption](skills/skylyn-development/assets/adoption.md)，本轮不修改独立领域项目或 v2.0。

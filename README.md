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

**当前开发基线：SkyLyn v2.0（2026-12-20）**  
Q01–Q63 的设计方向已收口。请首先阅读 [统一规范](ARCHITECTURE.md)、[工程参考](REFERENCE.md) 与 [版本迁移](docs/research/V2-MIGRATION.md)。  
研究资料：[RM-001–011 与问题索引](docs/research/RESEARCH-INDEX.md) · [相关文献](docs/research/RELATED-WORK.md) · [TR-001](docs/research/TR-001-形式化验证与实证研究体系.md)。v2.0 是设计基线，不是实测认证。

## 研究主仓库

本仓库只保存跨游戏设计、研究论证、论文准备和项目关联。
各领域独立拥有实现代码、CI、测试、历史对局、实验数据与开发记录。
项目之间通过仓库链接关联，而不把实现文件提交到主仓库；
**完整清单与远端地址见 [PROJECTS.md](PROJECTS.md)**。

**研究纲领 v0.1（工作稿）** — 回答「为什么这样设计」：

- [MANIFESTO.md](docs/research/MANIFESTO.md)：正式设计纲领、概念定义、五层权责与必要约束。
- [RESEARCH.md](docs/research/RESEARCH.md)：论文方向、待检验的研究假设、评价协议和相关工作。
- [CITATION.md](docs/research/CITATION.md)：引用方法与学术署名约定。
- [LICENSE](LICENSE)：研究文本许可。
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

> VERA20K、Minecraft、SC2 先依据统一语义完成真实工程验证，再提取公共库反哺各项目；不要求立即使用同一实现。新增验收尚未运行。

**实现项目（独立仓库，通过链接关联）**：

- `skylyn-vera20k`：第一个实现项目，红色警戒 2 / VERA20K。
- `skylyn-sc2`：StarCraft II 方向的实现项目。
- `skylyn-minecraft`：Minecraft 方向的实现项目，目前仅有本地仓库。
- `vera20k-autoplay`：SkyLyn 之前的 AutoPlay 工作，早期设计证据来源。

各实现是独立仓库，主仓库不使用 Git submodule，也不记录 gitlink。
新增项目时在 [PROJECTS.md](PROJECTS.md) 登记项目名、定位与仓库地址，
不要把实现文件提交到主仓库；研究主仓库本身不承担 Rust workspace 或 SDK 构建。
具体行为与复现版本以各实现仓库的 commit/tag 为准。

## 命名、许可与引用

中文名称为 **天翎**，英文展示为 **SkyLyn**，技术标识统一使用 `skylyn`。
名称表达获得行动能力后如翼展于天空的自由感。
历史代号 Starweave / 星织 已停止用于新工作。
领域实现采用 `skylyn-<domain>` 的命名约定。

原创研究材料采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；
具体权利范围与例外见 LICENSE。名称及标识使用与文稿许可分开管理。
官方标志图形 `assets/skylyn-logo.svg` 由作者本人原创，著作权归作者所有、不可冒用，
不在 CC 授权范围内；使用边界见 [TRADEMARKS.md](docs/policy/TRADEMARKS.md)。
关联实现仓库的许可证独立，不受主仓库文稿许可自动变更。

引用设计时请保留原作者、标题、版本或提交、来源地址和许可信息。
当前是架构研究工作稿，并非已经发表的论文、跨游戏有效性证明或商标注册声明。

在首次公开发布前，维护者应确认署名、许可授权范围及商标可用性；
如考虑专利，应先评估已有公开内容及新披露对申请的影响。

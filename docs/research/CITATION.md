# 学术引用 / Citation

SkyLyn 研究纲领：v0.1（2026-12-16，工作稿）；当前统一架构规范：v2.0（2026-12-20）。
本仓库早期工作稿未提供正式论文 DOI；2026-12-23 已在 Zenodo 发布技术报告 `1.0-RC3` 并取得 DOI `10.5281/zenodo.25557639`（见文末专节）。该 DOI 标识技术报告，不表示已通过同行评审的论文。
引用时优先使用所引用版本的实际作者/署名、准确标题、稳定地址与 Git commit 或 release。
本仓库不根据 GitHub 账号猜测作者真实姓名，也不把维护团队名称当作法律权利主体证明。

维护者可在正式发布前补充真实姓名或本人确认的学术笔名、合作者署名、
实际发布地址和永久标识。未获确认的个人身份不写入正式元数据。

## 当前工作稿的临时项目级引用

SkyLyn Project（临时项目署名）. (2026).
*SkyLyn: Rule-Grounded Hierarchical Agency for Accessible and Cooperative Game AI*.
Research manifesto, version 0.1 (working draft).
[引用时填写该版本实际仓库地址与提交标识].

中文引用：

SkyLyn 项目（临时项目署名）．天翎：面向无障碍与人机协作的规则驱动分层自主行动架构
[研究纲领，v0.1 工作稿]．2026．[实际版本地址及 commit]．

该格式仅用于指向研究工作稿，不能冒充已发表论文。
若作者信息已经确认，应以确认的作者署名替换临时项目署名。

## 复用与成果引用

- 复用原创文本或图示：依据 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
  保留应有的署名、来源、许可及改动说明；本次新原创文稿采用 CC BY 4.0，具体范围见 [LICENSE-DOCS](../../LICENSE-DOCS)，历史材料不自动重新许可。
- 讨论架构思想：按学术惯例引用实际来源，并区分思想继承与独立贡献。
- 引用具体游戏实现或实验：同时引用相应领域仓库的版本、实验协议和结果，
  而不是仅引用本研究纲领。

建议将正式版本以可归档的 release 或适合的学术存档发布，并保留精确提交。
如计划申请专利，应在公开归档前处理相关新颖性问题。

正式投稿时应核对期刊/会议的作者协议及开放获取政策。
未来单独的论文可明确标注不同许可，但不能追溯撤销已经向合规使用者
授予的 CC 许可；复用他人贡献时仍须取得必要授权。

## 引用 v2.0 设计规范

SkyLyn Project（临时项目署名）. (2026). *SkyLyn Architecture Specification, v2.0*. Design specification, 2026-12-20. [填写实际仓库与版本/提交]。历史 v1.0 见 [归档](../archive/v1.0/README.md)。引用具体实现时另附其实际版本、实验与证据；本交付尚未创建发布标签或 DOI。

## 2026-12-22：引用、开放许可与研究诚信

官方仓库：https://github.com/SkyLynProject/skylyn 。新增根目录 [CITATION.cff](../../CITATION.cff) 提供暂时项目级引文入口。仓库命名空间并非已经核实的作者姓名；维护者需以创始人本人确认的公开学术署名和相应版本实际贡献者完善作者列表。引用具体版本可使用仓库、标题、准确 commit/release 和实际日期，不需等待 DOI。

引用原始研究不等于合著：独立研究者应注明 SkyLyn 及原始作者的实际来源，不强制邀请创始人或贡献者成为论文作者。既有结论、数据、表达及实现不得改名后冒充原创；新贡献独立归属。正常引用无需官方授权；代表项目或贡献者投稿、列名、声明须取得相应授权。见 [RESEARCH-INTEGRITY](../../RESEARCH-INTEGRITY.md) 与 [REPRESENTATION-POLICY](../../REPRESENTATION-POLICY.md)。

2026-12-23 已发布的技术报告 DOI 见下节；未来版本应继续通过真实版本 Release 归档到 Zenodo 等科研平台，不要提前填写虚构标识。引用 DOI 能提高可追溯性，但不证明论文已发表、原创性已审查或专利无效。操作入口：https://zenodo.org/ ；GitHub 引用说明：https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files 。

## 2026-12-23：已发布技术报告 DOI

Yang, Haojun; Chen, Botao. (2026). *SkyLyn: A Rule-Grounded Architecture for Delegated Autonomy and Cooperative Game Intelligence*. Technical Report, version `1.0-RC3`. Zenodo. https://doi.org/10.5281/zenodo.25557639 （记录页：https://zenodo.org/records/25557639 ；概念 DOI：https://doi.org/10.5281/zenodo.25557638 ；许可 CC BY 4.0；发布日期 2026-12-23）。

作者 ORCID：Yang, Haojun `0000-0002-2285-0503`；Chen, Botao `0009-0003-8314-3807`。报告含英文技术报告、中文阅读版、LaTeX/Markdown 源码、架构插图、选定实验数据与统计复现脚本；**未经正式同行评审**，不宣称完整架构符合性或经实验确立的无障碍收益。仓库级 [CITATION.cff](../../CITATION.cff) 以 `preferred-citation` 指向该报告；可编译源码与逐字节发布镜像见 https://github.com/SkyLynProject/skylyn-paper （标签 `1.0-RC3`）。历史研究纲领与设计规范的引用方式仍按上节执行，具体实现的版本与证据另附。

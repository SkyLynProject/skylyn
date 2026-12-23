# SkyLyn 项目关联索引

主仓库保存跨游戏设计、研究论证、论文准备、项目关联及独立 Rust 公共工具；实现代码、CI、测试、历史对局与实验数据由各仓库独立拥有。

本文件用**仓库链接**替代原先的 Git submodule 关联方式。主仓库不再包含任何子模块或 gitlink，`projects/` 目录已移除。

## 关联仓库一览

| 项目 | 定位与状态 | 远端仓库 | 本地目录（相对） |
|---|---|---|---|
| **skylyn** | 研究主仓库：v0.1 研究纲领、v2.0 冻结规范、后续研究及 Rust 公共工具 | [GitHub](https://github.com/SkyLynProject/skylyn) | 当前仓库 |
| **skylyn-paper** | 技术报告仓库：TR-001 `1.0-RC3` 发布镜像、可编译源码与证据边界 | [GitHub](https://github.com/SkyLynProject/skylyn-paper) | `../skylyn-paper` |
| **skylyn-vera20k** | 第一个实现项目：红色警戒 2 / VERA20K | [GitHub](https://github.com/SkyLynProject/skylyn-vera20k) | `../skylyn-vera20k` |
| **skylyn-sc2** | 实现项目：StarCraft II | [GitHub](https://github.com/SkyLynProject/skylyn-sc2) | `../skylyn-sc2` |
| **vera20k-autoplay** | VERA20K AutoPlay 原始项目，早期架构与对局数据来源 | [GitHub](https://github.com/HaoJun0823/vera20k-autoplay) | `../vera20k-autoplay` |
| **skylyn-minecraft** | 实现项目：Minecraft（Java 17 / NeoForge 1.21.1） | [GitHub](https://github.com/SkyLynProject/skylyn-minecraft) | `../skylyn-minecraft` |
| **skylyn-reference** | 参考研究库：外部工程资料、经验与跨项目共享成果目录（本地，未上传远端） | 无公开远端（本地仓库） | `../skylyn-reference` |

> `../vera20k-replay-config` 是配套回放配置目录，不是 Git 仓库，故不列入上表。

### 逐项说明

- **skylyn**：本仓库。五层 v2.0 冻结基线、后续研究与引用入口、[公共工具 crate](crates/skylyn-tools/README.md) 均在此维护。
- **skylyn-paper**：技术报告 TR-001 `1.0-RC3` 的独立发布仓库，以 Zenodo DOI `10.5281/zenodo.25557639` 为永久锚点；`release-1.0-RC3/` 与 Zenodo 发布 ZIP 逐字节一致，标签 `1.0-RC3` 固定该版本，不改写历史版本。
- **skylyn-vera20k**：五层架构的第一个落地实现，针对红色警戒 2 / VERA20K。曾以子模块形式固定在父仓库，现独立维护。
- **skylyn-sc2**：StarCraft II 方向的实现项目，按领域独立拥有源码与实验记录。
- **vera20k-autoplay**：SkyLyn 之前的 VERA20K AutoPlay 工作，是早期设计证据与历史对局数据的来源；保留其独立历史，不并入主仓库。
- **skylyn-minecraft**：Minecraft 方向的实现项目，远端为 `SkyLynProject/skylyn-minecraft`，本地独立维护。
- **skylyn-reference**：设计者创建的参考研究仓库，当前仅本地存在，未上传远端；不猜测其公开 URL，完整源码和许可证各自审查。

### 新增研究与复用关系

`skylyn-reference`：设计者创建的参考研究仓库，用于分析其他项目并抽象工程资料。Reference 提供研究证据，主仓库维护规范及实验性工具，领域项目负责实际实现与验证。公共工具不要求领域项目全部迁移 Rust。

### 跨项目成果共享机制

已批准的 [SHARING.zh.md](SHARING.zh.md) / [SHARING.md](SHARING.md)（v1.0，2026-12-23）规定贡献登记、验证分级、选择性采用与反馈流程；唯一成果目录为 `../skylyn-reference/sharing/`，包含贡献记录、验证事件、采用与缺陷通知入口。首个登记成果为 `skylyn-reference:regression-governance@1`（RG 退化检测与治理）：离线验证 PASS，三个实现项目的真实宿主验证均为 UNTESTED。共享约定不新增游戏内权限、不强制抽离公共 SDK、不要求三个项目立即采用同一代码。

## 已移除的子模块

父仓库曾在 `projects/skylyn-vera20k` 登记一个 gitlink，固定到提交 `dfcf61c807456b1841c74caf7cdb8bd541fe2a13`。该提交在 `skylyn-vera20k` 独立仓库中仍是 HEAD 的祖先，代码与历史完整保留，没有删除任何实现数据。2026-12-19 移除 gitlink 与 `.gitmodules`，改由本文件链接关联。

## 链接方式与子模块的区别

- **子模块**：父仓库记录一个精确 commit，检出时锁定该版本，利于复现；但版本升级需要显式更新 gitlink，且工作树关联较紧密。
- **链接**：指向仓库默认分支，始终能看到最新 HEAD，维护更灵活；但不自带版本锁定。

因此，引用某个实现的具体行为时，仍应记录该仓库的 commit、tag 或发布日期，才能复现实验。CONFORMANCE.md 对实验记录的要求（commit、宿主/规则版本、场景、种子、配置、基线、指标与原始证据）在此依然适用。

## 维护约定

- 新增实现仓库时，在本文件登记项目名、定位、远端 URL 与本地目录；不要把具体游戏实现文件提交到主仓库；通用 Rust 工具例外。
- 尚无远端的本地仓库如实标注「尚未发布远端」，不要臆造 URL。
- 领域实现统一采用 `skylyn-<domain>` 命名；历史项目保留原名。
- 本文件只记录关联与状态，不宣称任何实现已通过符合性验证。验证结论以 CONFORMANCE.md 与各仓库实测记录为准。

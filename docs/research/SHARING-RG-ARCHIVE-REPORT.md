# SkyLyn 跨项目成果共享与 RG 归档报告 / Sharing & RG Archive Report

归档日期：2026-12-23 · 状态：已批准流程，完成本地归档与提交（未推送远端）
范围：`SHARING.zh.md` / `SHARING.md` 约定落地、`skylyn-reference` 统一成果登记目录、
`REF-RG-regression-governance.zip` 完整归档、RG 首个跨项目成果登记、三个实现项目 Agent 指引入口。

**本阶段边界**：暂停新的技术研究与功能开发；未修改 v2.0 七份冻结规范、`docs/archive/v1.0/` 归档、
`PROVENANCE.md` 哈希、游戏策略或第三方子模块；未强制抽离公共 SDK，未要求三个项目立即采用同一代码；
未运行真实宿主实验、未重跑历史 824 项复测，未重跑 RG 离线测试。

## 1. 来源与哈希

来源包：`G:/Downloads/SkyLyn-sharing-agreement-and-RG-archive.zip`，
SHA256 `6e79b1a4d000c7240e188a81242f06842045e4ab8155a3dbf77bb8bdc85fe9d7`（99 KB）。
包内共 12 个文件，其中 `MANIFEST.json` 登记的 11 个文件的 SHA256 与字节数已逐一校验通过。

| 包内文件 | SHA256 | 处置 |
|---|---|---|
| `START-HERE.md` | `3f4403f5ee28c2b69dee0602b14a71b1c9689547bd59c6604373816984858717` | 原件存 `sharing/archives/START-HERE.md` |
| `archive-index.json` | `a2824ba329d53ab9b9f0c61ed37c1c45ff3b3261f856fed6be9fcfdc5fa84cb9` | 原件存 `sharing/archives/archive-index.json` |
| `MANIFEST.json` | `5a27acf639edc75c8533df5ab9cf413f1a9a2dff6b11771a3513f43aca8b2f32` | 原件存 `sharing/archives/SOURCE-MANIFEST.json` |
| `archives/REF-RG-regression-governance.zip` | `f0b1b354709493665781c262d02f381ab956b6bd8fd2b76e1f7966a1e7e61e46` | 不可变原件 + 38 文件完整增量合入 |
| `archives/SkyLyn-architecture-research-handoff.md` | `a400d3e0dbe520bdb64561e805ff2948221d6e354918bcbf74fe5403cedb8c49` | 受限原件，不公开传播 |
| `proposal/SHARING.zh.md` | `aedf69640c519603db3038923c8620da55b5ef847e07252acd87f72c67a8b9ed` | 批准 v1.0 后存主仓库 `SHARING.zh.md` |
| `proposal/SHARING.md` | `58a5488f1e88d52ebd0684e334339d21b940d023f516903c477781099ae12933` | 批准 v1.0 后存主仓库 `SHARING.md` |
| `proposal/AGENT-INTEGRATION.zh.md` | `bc0d091393e7cd49b82b05f7e67e6da078e042b27c965325fa0ac7b9602a50e0` | 仅作执行工作单，未纳入正式文档 |
| `proposal/AGENT-INTEGRATION.md` | `acfc681565c5b659334f9f822b175cb1eb9f551d361a9b1de1e1e9b1326e85fa` | 同上 |
| `proposal/CONTRIBUTION-SCHEMA.md` | `c12df10ebba23eb6a446ca812a79104dff5c791b10491c2345ee9b87f7a798f7` | 存 `sharing/CONTRIBUTION-SCHEMA.md` |
| `proposal/examples/rg-contribution.json` | `423931a27ad2eaa2f81c7e4c5f481e814b9887f35f9413b66903d3eed9641856` | 作为 `records/...json` 登记起点 |
| `proposal/examples/rg-validation.json` | `2786cfbc269416749e60d27b1678cc21044a980e155f8d187f140c8ce9fef56b` | 作为 `validations/rg-validation.json` 起点 |

RG 归档：`REF-RG-regression-governance.zip` CRC 与 `RG-MANIFEST.json` 登记的 37 个文件哈希全部匹配；
38 个文件与 `skylyn-reference` 现有路径零冲突，按原相对路径增量合入。
`archive-index.json` 中另外两份输入（`SkyLyn-spec.zip`、`skylyn-reference-digest.zip`）已在既有归档，按说明不重复打包。

## 2. 实际变更与提交

| 仓库 | 本地提交 | 变更 |
|---|---|---|
| `skylyn` | `8b4f1ba`（归档提交） | 新增 `SHARING.zh.md`、`SHARING.md`（状态 PROPOSED → APPROVED v1.0，2026-12-23）；`AGENTS.md`、`README.md`、`REFERENCE.md`、`PROJECTS.md`、`docs/research/RESEARCH-INDEX.md` 补导航与项目关联；新增本报告 |
| `skylyn-reference` | `99f039f` + `7864077` | 54 文件 / +4901：完整 RG 归档 38 文件；建立 `sharing/`（schema、INDEX、贡献记录、验证事件、采用/通知目录、不可变归档及受限原件）；更新 `AGENTS.md`、`INDEX.md`、`START-HERE.md` 入口；`7864077` 修正 `sharing/` 内指向主仓库的相对链接 |
| `skylyn-vera20k` | `e5fe9d4` | `AGENTS.md` 追加双语「跨项目成果共享」一节（+24 行） |
| `skylyn-sc2` | `6e087f9` | `AGENTS.md` 追加「跨项目成果共享入口」（+18 行） |
| `skylyn-minecraft` | `4f0cea4` | 新建 `AGENTS.md`（+29 行），只提供共享流程入口 |

各仓库提交均采用路径限定方式，未纳入无关的用户未提交修改：
- `skylyn-reference` 原有 39 个已暂存条目（`.gitmodules` 与 38 个子模块 gitlink）与其余未跟踪资料保留；
- `skylyn-sc2` 原有 64 项未提交修改（含 RC85 文档与工具改动）保留在工作区；
- `skylyn-vera20k` 原有 `scripts/make-handoff-zip.*` 与未跟踪对局/归档目录保留；
- `skylyn` 上一轮 URL 迁移的 6 个文件（`CITATION.cff`、`CONTRIBUTORS.md`、`GOVERNANCE.md`、`NOTICE`、`crates/skylyn-tools/Cargo.toml`、`docs/research/CITATION.md`）保留未提交；`PROJECTS.md` 因本轮需改项目关联，已连同其新地址一并提交。

## 3. 共享机制入口

| 用途 | 入口 |
|---|---|
| 权威共享约定（双语） | `skylyn/SHARING.zh.md` · `skylyn/SHARING.md` |
| 统一成果目录与登记格式 | `skylyn-reference/sharing/README.md` · `INDEX.md` · `CONTRIBUTION-SCHEMA.md` |
| 贡献记录 | `sharing/records/skylyn-reference-regression-governance@1.json` |
| 验证事件 | `sharing/validations/rg-validation.json` |
| 采用与反馈 / 缺陷通知 | `sharing/adoptions/README.md` · `sharing/notices/README.md` |
| 不可变来源原件 | `sharing/archives/REF-RG-regression-governance.zip` · `SOURCE-MANIFEST.json` · `archive-index.json` |
| 三个实现项目入口 | 各自 `AGENTS.md` 的跨项目成果共享章节 |

身份格式 `project:slug@revision`；消费者锁定精确修订及来源 commit / artifact SHA256；
`AVAILABLE` 仅供评估，`COMMON` 需两个独立实现的真实通过且经维护者审阅（当前 0 项）。

## 4. 验证状态与证据分离

首个登记成果 `skylyn-reference:regression-governance@1` 状态 `AVAILABLE`（许可待审、访问 `authorized`）：

| 验证事件 | 项目 | 等级 | 状态 | 说明 |
|---|---|---|---|---|
| `rg-offline-1` | `skylyn-reference` | REFERENCE | PASS | 36 项离线测试、625 代数子例、两种合成模式各 15 对；继承 RG 归档已记录执行，本轮未重跑，非真实宿主证据 |
| `rg-vera20k-pending` | `skylyn-vera20k` | LOCAL | UNTESTED | 无实际采用或执行 |
| `rg-sc2-pending` | `skylyn-sc2` | TRANSFER | UNTESTED | 无实际采用或执行 |
| `rg-minecraft-pending` | `skylyn-minecraft` | TRANSFER | UNTESTED | 无实际采用或执行 |

计数分离：既有 244 条工程经验与 824 项历史复测记录原样保留；新增 14 条 RG 候选经验
（`experiences/regression/RG101.md`–`RG114.md`）与 36 项离线测试单独登记，**不合并为 860 项复测**。
27 项真实宿主待测场景、25 项机器可读指标、15 处来源定位及全部原始数据原样保留。

## 5. 披露权限与许可核查

- `SkyLyn-architecture-research-handoff.md` 含未公开工程证据（历史对局统计、源码审计线索、实现讨论），
  来源包 `START-HERE.md` 明确要求公开前审查。已作为受限原件存于
  `sharing/archives/restricted/` 并附 `RESTRICTED-NOTICE.md`；**未发布、未向公开仓库传播**，披露权限待维护者确认。
- RG 成果许可状态 `PENDING_REVIEW` / `UNCONFIRMED`，`access: authorized`；核验前不向公开仓库传播其源码或完整证据包。
  归档与登记事实不等同于再分发授权。
- `skylyn-reference` 38 个子模块及其第三方源码许可各自审查，本轮未改动、未打包、未发布。
- 主仓库 `SHARING.zh.md` / `SHARING.md` 与本报告为批准后的工程协作文档，不适用 RG 源码再分发限制。

## 6. 尚未确认的问题

1. **维护责任与正式署名**：`reference maintainer (assignment pending)` 尚未指派；`CITATION.cff`、`CONTRIBUTORS.md`、`NOTICE` 的正式作者与贡献者信息仍待维护者确认。
2. **RG 许可核验**：需确定 `REF-RG-regression-governance.zip` 内原创代码与证据的适用许可及再分发权限，方可公开源码或完整证据包。
3. **handoff 披露权限**：需维护者审批 `SkyLyn-architecture-research-handoff.md` 是否可公开及公开范围。
4. **参考库远端与公开策略**：`skylyn-reference` 目前无公开远端，本地相对路径 `../skylyn-reference/sharing/` 在远端网页中不可点击；是否发布及如何发布需单独决定。
5. **推送范围**：本轮仅本地提交，未执行 `git push`；主仓库另有上一轮 URL 迁移的 6 个未提交文件，各实现项目另有既有未提交工作。
6. **三个宿主真实验证**：Vera20k、SC2、Minecraft 的 RG 实际采用、适配器、阈值与因果定位均 UNTESTED，需后续单独委托，不在本轮执行。

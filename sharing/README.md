# SkyLyn 共享成果目录（主仓库）

2026-12-23｜维护者决定统一维护，不为新经验、案例或公共工具额外建立仓库。现行 [SHARING 中文](../SHARING.zh.md) / [English](../SHARING.md) v1.1 管理本目录；不修改架构 v2.0。

**从这里开始：[贡献索引](INDEX.md) · [贡献字段与维护](../CONTRIBUTION-SCHEMA.md) · [开发 Skill](../skills/skylyn-development/SKILL.md)。**

- `contributions/<origin>/<slug>@<revision>.json`：贡献登记/安全摘要索引，保留原贡献身份与修订。
- `docs/note/`：共同研究解释与语义案例的权威正文；Skill 仅生成导航。
- 领域仓库：实际运行代码、日志、构建、原生测试与证据原件；这里只引用固定版本。
- 公共小工具：`crates/skylyn-tools`，经验证的其他共享组件或小型复现附件按许可、实际需求登记在本仓库；不强制抽离。
- 新验证、采用、失效通知按贡献 ID 与 revision 追加到独立记录，来源和证据范围不得覆盖旧结果。建议 `sharing/events/<origin>/<slug>/`，需要时创建文件。无需为每类内容预建目录或另建仓库。

历史 skylyn-reference 资料保持原件与历史身份；本次只登记可核实的历史摘要及迁移入口，不宣称已完整搬迁原库。以后统一在主仓库登记新成果或修订；如需旧原件，由维护者核对许可和固定来源后迁移，不建立双向同步或双重权威。原始受限 CAP-001 不入公开工作树；保留来源指纹及安全摘要。可访问不等于有再分发权。

## CAP-001
[RM-020](../docs/note/SkyLyn-RM-020-机会生命周期动态前置条件与跨任务连续性.md) · [贡献记录 @1](contributions/skylyn-vera20k/capital-opportunity-continuity@1.json)。PROPOSED，未进行真实候选/跨宿主验证。

## 工程化参考融合（仓库自研）
[工程化参考](../docs/research/工程化参考.md) · [贡献记录 @1](contributions/skylyn/engineering-reference-fusion@1.json)。状态 PROPOSED：参考库离线模型与 `skylyn-tools` 单元测试为本地 PASS，真实宿主与跨项目采用 UNTESTED；RG 原仍为历史指针。

# SkyLyn 文档索引 / Documentation

当前统一开发基线：**v2.0 · 2026-12-20**。Q01–Q63 已整理，旧 v1.0 保留原文。Q64–Q72 与后续案例见研究补充，不修改冻结 v2.0。规范不是实际实现认证。

## 现行规范 / Current specification

| 文档 | 定位 |
|---|---|
| [ARCHITECTURE](../ARCHITECTURE.md) | 总体架构与五层权责（规范性） |
| [CONTRACTS](../CONTRACTS.md) | 行为与运行契约（规范性） |
| [INVARIANTS](../INVARIANTS.md) | MUST 检查表（规范性） |
| [INTERACTION](../INTERACTION.md) | 交互接口、宿主、迁移及公平（规范性） |
| [L0-SDK](../L0-SDK.md) | L0 工具、候选、时效及规则更新（规范性） |
| [REFERENCE](../REFERENCE.md) | 工程参考与场景（informative） |
| [CONFORMANCE](../CONFORMANCE.md) | 验收及研究证据（验收要求与计划） |

## 研究、版本与治理

- [POST-V2-DESIGN](research/POST-V2-DESIGN.md)：默认完整 L0 依据、行动经济性、场景与外部资源、过去时、退化控制与库计划。
- [Rust 公共工具](../crates/skylyn-tools/README.md)：独立试验 crate；0.2.0 原候选报告 24 项单测通过；修订后的 Rust 检查 BLOCKED，真实宿主未验证。
- [工程化参考](research/工程化参考.md)：对参考库工程研究的审查、主题融合、本地复现与自主实现记录（非规范）。
- [V2-MIGRATION](research/V2-MIGRATION.md)：v1.0 → v2.0 语义及不变量映射。
- [研究索引](research/RESEARCH-INDEX.md)：RM-001–015、Q01–Q72、原则及场景。
- [TR-001](research/TR-001-形式化验证与实证研究体系.md)：有限状态模型、随机化及真实宿主研究。
- [相关文献](research/RELATED-WORK.md)、[研究纲领](research/MANIFESTO.md)、[RESEARCH](research/RESEARCH.md)、[引用](research/CITATION.md)。
- [v1.0 原始归档](archive/v1.0/README.md)：冻结四件套，逐字节保存。
- [历史后续设计提案](proposals/post-v1.0-design-clarifications.md)：已被 v2.0 取代；保留来源。
- [README](../README.md)、[AGENTS](../AGENTS.md)、[PROJECTS](../PROJECTS.md)、[PROVENANCE](../PROVENANCE.md)、[软件许可](../LICENSE)、[文稿许可范围](../LICENSE-DOCS)、[商标及标识](policy/TRADEMARKS.md)。

开发者先阅读七份根目录规范、迁移说明，再查相关 RM。按实际运行路径映射、修复与验证；不要求逐份重读历史问答或提前实现全部扩展。当前中文为权威文本，英文全文待译。

## 开放许可与研究治理

[NOTICE](../NOTICE) · [GOVERNANCE](../GOVERNANCE.md) · [CONTRIBUTING](../CONTRIBUTING.md) · [DCO](../DCO.md) · [RESEARCH-INTEGRITY](../RESEARCH-INTEGRITY.md) · [REPRESENTATION-POLICY](../REPRESENTATION-POLICY.md) · [COMPETITION-POLICY](../COMPETITION-POLICY.md) · [PATENT-POLICY](../PATENT-POLICY.md) · [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES.md) · [CITATION.cff](../CITATION.cff) · [CONTRIBUTORS](../CONTRIBUTORS.md)。

软件与文稿分开许可；不追溯撤销历史许可，不在开源许可证增加用途限制。正常引用和独立研究不需要代表授权。

## DR-001 后续工程资料（2026-12-23）

[统一开发入口](research/DR-001-ENGINEERING-SUPPLEMENT.zh.md) · [English navigation](research/DR-001-ENGINEERING-SUPPLEMENT.md)。以下研究备忘录不替代冻结规范：
- [RM-016](note/SkyLyn-RM-016-默认自治显式授权与组织可信性.md)
- [RM-017](note/SkyLyn-RM-017-实现能力认知成熟度与条件化经验.md)
- [RM-018](note/SkyLyn-RM-018-线程池式组织管理与通用协作服务.md)
- [RM-019](note/SkyLyn-RM-019-公共模板量化场景与工程防退化.md)

## AI 开发知识入口（非规范）

[Skill](../skills/skylyn-development/SKILL.md) · [速查](../skills/skylyn-development/references/QUICK-REFERENCE.md) · [维护](../skills/skylyn-development/references/maintenance.md)。原规范、RM 与证据依然是权威；索引仅为派生导航。

## 主仓库统一共享目录
[共享成果与维护](../sharing/README.md) · [RM-020](note/SkyLyn-RM-020-机会生命周期动态前置条件与跨任务连续性.md)。旧 Reference 仅作历史来源，不再新增双重登记。

## 工程化参考（非规范）
[工程化参考](research/工程化参考.md) · [离线复现记录](research/verification/engineering-reference-repro.txt)。主题化整理参考库研究成果、审查取舍与自主实现；Skill 0.3.1 路由 ENG-05–ENG-14 可检索。真实宿主与跨项目采用 UNTESTED。

## DR-002 修订 0.2（2026-12-24）
[中文详细开发约定](research/DR-002-ENGINEERING-SUPPLEMENT.zh.md) · [English](research/DR-002-ENGINEERING-SUPPLEMENT.md) · [RM-021 权责与干预经济性](note/SkyLyn-RM-021-五层权责解耦持续委托与干预经济性.md) · [RM-022 组织政策和资源池](note/SkyLyn-RM-022-政策编排与通用资源池.md) · [RM-023 L0 模块化](note/SkyLyn-RM-023-L0模块注册能力发现与组合.md) · [验证回执](research/verification/dr002-verification.md)。当前研究与开发评审入口（D01–D08）；v2.0 冻结不变。

## 已确认决定复用 / Decision reuse
[中文开发流程](research/DECISION-WORKFLOW.zh.md) · [English](research/DECISION-WORKFLOW.md) · [生成决策索引](../skills/skylyn-development/references/DECISION-INDEX.md)。面向新会话及独立领域项目，先查已有答案、范围和修正关系，再询问新增差额。

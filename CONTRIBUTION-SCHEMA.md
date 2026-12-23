# 共享贡献记录字段（主仓库 v1.1）

本文件补齐现行共享约定引用的本地入口，基于 [SHARING.zh.md](SHARING.zh.md) §§2–6。它是登记指南，不是强制运行时数据模型，也不声称与未迁入的历史 Reference schema 字节相同。

登记位置 `sharing/contributions/<origin>/<slug>@<revision>.json`。来源记录已有字段应保留语义与原贡献 ID；迁入不自动新增修订。许可不明时只生成标记 `record_kind: safe-summary-index` 的安全摘要，指纹引用原件，不能将摘要称作原始登记。

必要字段：id、revision、supersedes、title、kind、origin、维护责任（未知明确待定）、spec_version、publication_status、source/source_identity（固定 commit+路径或 archive hash）、scope、exclusions、dependencies、license、access、evidence 或明确标记的 reported_validation、known_issues、消费者/采用记录入口、正文或场景引用。源报告状态与本次独立复验状态分开。摘要记录应明确未取得/未验证项。

新增事件建议放 `sharing/events/<origin>/<slug>/`，各自唯一 event_id，记录 contribution_id、revision、project、kind（REFERENCE/LOCAL/TRANSFER 或明确采用/通知事件）、status、scope、环境、固定源/构建身份、程序/输入、实际结果、证据位置、限制及许可。未执行 UNTESTED、缺依赖 BLOCKED、N/A 需理由。采用记录另有精确版本、方式、消费者 commit、差额、验证和许可。撤回、修复、语义变更追加修订，不覆盖原记录。不要手填 PASS 却无真实证据。

更新 `sharing/INDEX.md` 与相关 Skill 路由，使用其 refresh/validate；新增共享资料先审查披露范围。主仓库维护登记和共同裁决，领域维护实际实现。不得将跨宿主历史数据当作当前事实，不因登记而升级 COMMON。

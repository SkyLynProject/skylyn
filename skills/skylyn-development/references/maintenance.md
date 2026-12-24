# 维护 Skill 与知识库

原则：**追加证据、更新导航、保留历史、单一权威**。Skill 是派生研发入口，不是原始设计文献或另一套规范。主仓库 sharing/ 是唯一活跃贡献登记点，实际项目拥有原件，旧 Reference 仅作历史来源；遵循 SHARING.zh.md v1.1。

| 新成果 | 写到哪里 | Skill 如何更新 |
|---|---|---|
| 已有问题的新反例/修复 | 领域项目的本地证据、失败记录；共享候选按 SHARING | 关联已有 route/case，增加反例或来源，不新造同义条目 |
| 未解的设计问题 | 设计提案（实际冲突、反例、候选、影响） | 暂标 research/clarification，不冒充已批准 |
| 新的设计者答复 | 规范变更或新 RM（保留明确来源和编号） | 添加/修订 route，记录变更前后与来源 |
| 新通用代码模板 | 实现仓库真实版本；符合共享许可后主仓库 sharing/ 登记 | 链接精确贡献 revision、commit/hash、适用差额；不抄成第二份权威源码 |
| 新测试/场景 | 领域项目或主仓库的权威共享测试；本 Skill 的 cases 只存最小语义和导航 | 关联 case ID，登记验证证据及 scope |
| 公共工具成熟 | skylyn-tools（独立小工具）或经批准的共享组件 | 更新工具导航、版本、实际消费者与限制 |
| 过时/错误内容 | 保留原版本并标 superseded/withdrawn | 新 revision 或替代 ID；不删除反例和历史证据 |

## 条目维护流程
- 搜索关键词、已有 ID、规范与共享目录，先消重。稳定 ID 不复用给不同问题；同主题修订保留 Git 历史，语义替代记录 supersedes。新增 route 填中英同义词、职责、短答案、authority、真实源路径和定位、相关 invariant/case；新增 case 填最小输入、可观察 oracle、变体、状态和证据范围。
- 不要在 route 文本里复制长规范。原文更改后核对摘要与 locator；使用脚本更新生成表与快照。源链接不存在则 BLOCKED，不能凭记忆补。
- 证据状态独立于设计权威：设计者确认不等于代码通过；SOURCE-REVIEW/REFERENCE 与 HOST 证据不能互相升级。真实结果需项目、commit/构建、Host/规则版本、配置/seed、命令、原始输出、oracle、范围、限制、许可、贡献修订。不能只将 UNTESTED 改 PASS 而无证据。领域证据以所属仓库为权威。
- `routes.json` 与 `cases.json` 为导航记录；QUICK-REFERENCE.md 由脚本生成，不直接手改。改完执行 `python scripts/knowledge.py --repo <root> refresh --reviewed`、`python scripts/knowledge.py --repo <root> validate`，再执行 `python -m unittest discover -s tests -v`（在 Skill 目录）。若只改 route 不改来源可用 render，但 refresh 会同时生成源表指针与内容哈希；--reviewed 是人工/Agent 已复核原文的声明，不是自动批准。更新 metadata.version、CHANGELOG.md；审查路由覆盖、源版本、失败案例。生成表和结构测试通过不代表语义正确，仍需人工/Agent 对照原文审查。
- 跨项目按 SHARING 的 `project:slug@revision` 在主仓库 sharing/ 登记。无权写其他仓库时，只生成本地候选交给维护者。AVAILABLE 不等于 COMMON；COMMON 按现行约定，不能自动宣布。
- 正式规则变更必须由维护者独立批准；新 AI 可以改进索引、案例和模板，不能以 Skill 更新代替规范批准。
- 每次真实功能里程碑做一次影响检查，不要求每个琐碎 commit 更新全库。不设置每日强制报告。旧 Skill 仍锁定其来源版本，采用更新须显式比较。

使用 `assets/finding-template.md`、`assets/case-template.json`、`assets/route-template.json`、`assets/verification-template.md`、`assets/tool-proposal.md`。模板是候选记录，不是已通过测试或正式贡献 schema 的替代品。

主仓库单一登记：以 `sharing/README.md` 和 `CONTRIBUTION-SCHEMA.md` 为入口，登记原始贡献 ID/修订及真实来源；不要另造 Reference 仓库或独立索引。历史 Reference 的原件按需受控迁移，身份与证据不升级。CAP-001 是负面经验登记示例，原件限制不因摘要录入解除。

## 决策知识维护（0.5.0 起）
从实际已确认的权威来源更新单一原文，`decision-map.json` 只登记来源分组/ID、限定状态/说明、同义词和 route 关联；`decision-index.json` 与 `DECISION-INDEX.md` 由脚本生成，禁止手填第二份答案。既有源分组新增编号须显式更新映射，状态、历史关联及部分未决须核对；新来源可以追加分组或明确行。不把候选 A/P/M、实验 PASS 或助手提出的问题当成维护者确答。源变化先复核，再 refresh --reviewed、validate、测试；真实新回复写回所属原文，无法写主仓库则提出带来源与 scope 的候选变更。开发流程见 [Decision Workflow](../../../docs/research/DECISION-WORKFLOW.zh.md)。

真正提交、需跨会话裁决的新增请求在 `docs/proposals/DECISION-REQUESTS.md` 使用稳定 REQ ID；登记状态及实际出处，不为已委托工程选择建立待批事项。ANSWERED 只链接已进入权威来源的决策 ID；拒绝、暂停、取消须有实际用户证据。刷新索引使请求可被其他项目发现。

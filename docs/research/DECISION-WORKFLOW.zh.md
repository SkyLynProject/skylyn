# SkyLyn 研发知识复用流程：先查决定，再问维护者

2026-12-24｜开发工作约定（不改变运行时架构或冻结 v2.0）｜[English](DECISION-WORKFLOW.md)

**目的**：不要求维护者在每个项目、每个 AI 会话中重复已经给出的设计答案；不要求为日常工程选择逐项批准。新的会话、模型或实现项目不假定拥有上次会话的记忆，已确认的公共设计以可访问、固定来源的仓库为准。

## 1. 每次相关任务的最小入口

- 先读当前项目 AGENTS.md，确认主仓库实际路径、版本/提交或归档哈希、Skill 版本。主仓库是独立 Git 仓库；领域项目需要明确接入，不假定客户端会自动读取兄弟目录。若当前项目没有接入，主动定位用户已经提供的仓库/skill；没有合法可访问的版本才请求一次路径或附件。
- 查相关条目（不要求每次通读全部索引和备忘录）：[SkyLyn Development Skill](../../skills/skylyn-development/SKILL.md)、[速查表](../../skills/skylyn-development/references/QUICK-REFERENCE.md) 与 [决策索引](../../skills/skylyn-development/references/DECISION-INDEX.md)。有明确 ID 就直接定位；没有 ID 时使用主题词、术语及同义句。
- 推荐命令（从 **主仓库** 根目录，或以实际绝对路径调用脚本）：

```sh
python skills/skylyn-development/scripts/knowledge.py --repo . validate
python skills/skylyn-development/scripts/knowledge.py --repo . decision "L1没有明确指示，L3可以自己决定吗"
python skills/skylyn-development/scripts/knowledge.py --repo . decision "DR-002:DR2-D07"
python skills/skylyn-development/scripts/knowledge.py --repo . decision --open
python skills/skylyn-development/scripts/knowledge.py --repo . decision --requests
python skills/skylyn-development/scripts/knowledge.py --repo . show AUTH-02
```

索引是词法/主题导航，不是自然语言裁决。先审阅返回的 source/line、status、authority、note、related、routes；如结果被 limit 截断，缩小主题或增加 limit。不能只看摘要就宣称已查阅原文，不能把同一主题的所有候选答案套到具体问题。在没有 Python 时，用生成的 DECISION-INDEX.md、QUICK-REFERENCE.md、RESEARCH-INDEX 和原文搜索完成同样的检查。若主仓库源与索引版本不一致，脚本报 BLOCKED；不要用过时决定填补未知。需要兼容旧项目时读取它实际批准采用的基线与当前最新研究，明确差异。

## 2. 决策状态与权威，防止把旧问题重新打开

| 状态 | 如何处理 |
|---|---|
| BASELINE_DIRECTION | 设计者已回答的 v2.0 方向；读规范确定具体 MUST/SHOULD/MAY，不把摘要升级为规范。 |
| CONFIRMED_DIRECTION | 维护者已确认研究方向。沿该方向开发；具体候选协议未批准冻结，版本冲突单独处理。 |
| GOVERNANCE_DECISION | 读取实际治理政策；不变成游戏运行时权限。 |
| QUALIFIED | 方向有明确条件、历史修正、证据或版本限制。读取 note 和 related 以及原文，不能按初始问法重新提问。 |
| PARTIAL_OR_OPEN | 已确认部分可复用；剩余未定部分才可能需要新研究或裁决。 |
| CONTEXT_ONLY | 动机、访谈观察或作者报告；不是工程批准、真实宿主证明或性能承诺。 |
| ENGINEERING_OPEN | 明确待研究的工程问题；先检查真实项目、试验、选取可逆实现，不能自动转为问维护者。 |

GO/NO-GO、批准/拒绝、暂停/取消、实验/实现 PASS 与设计方向是不同维度。未答、暂定、作者建议均不等于批准或拒绝，不擅自关闭未解决问题。后续真实用户更正优先于旧语义摘要；旧版原文仍保留追溯。若与冻结规范冲突，记录实验或版本变更边界，而不是用后续方向静默覆盖 MUST。

特例：历史 RM-004 的 Q46 待确认、RM-010 末尾 Q46–Q53 未获答复，是原撰写时状态；现已由 RM-011 与 v2.0 确认。历史 Q34 的角色判断由 Q43/Q57 澄清。DR-001 的问答与 Q01–72 属不同编号空间。DR-002 的 D06–D08 已关闭 0.1 中关于控制颗粒度、机制理解与编排使用方式的问题；0.2 §7 保留的是工程问题。不要依据历史文句把已答问题重新标为 OPEN。详见 [研究索引](RESEARCH-INDEX.md)。

## 3. 何时询问维护者

| 当前情况 | 下一步 |
|---|---|
| 已确认答案适用；没有新证据冲突 | 直接复用；说明实际引用的决定，继续工作。 |
| 已确认原则，具体参数、数据结构、算法、语言或模块边界未冻结 | 先读现有代码和测试；在授权范围内选择最小、可逆且可验证方案。记录为本次工程选择，不冒充设计者决定。 |
| 答案有历史更正、范围或版本差异 | 读更正、确定实际项目版本/场景；若仍存在实质冲突，只问新增差额。 |
| 检索无命中或仓库缺失 | 换关键词、搜索原七份规范、相关 memo、后续决策及本地代码；确认访问问题时请求路径/版本，而非让维护者重新回答理论。 |
| 真正未决且会实质改变设计权威、授权、不可逆成本或验收标准；或当前可逆路径全被阻塞 | 提供最小真实反例、已查决定、余下差异、推荐方案与后果，仅询问这一点。 |
| 之前已有问题待裁决 | 查 [统一裁决请求登记](../proposals/DECISION-REQUESTS.md)（或 decision --requests），复用既有 REQ/提案 ID/位置；不因新会话重开同一问题，不因未回复擅自当作拒绝、批准或取消。必要时说明为什么现在必须获得该答复。 |

不以禁止提问为目标：合理的新问题、真实冲突和缺失权限应该报告。不能为减少提问跳过确认、猜测 Host 事实、扩大授权、隐瞒风险或作无证据的重大决策。

## 4. 简短回执与问答续写

对于相关研发任务，在当前工作记录/交付中写一句实际检索回执即可（不是新审批器，不为琐碎排版任务制造报告）：
- 使用的 SkyLyn 来源版本；实际读取的 Route ID、Decision ID 及原文位置；
- 复用了哪些结论，当前任务中新增的工程选择/证据是什么；
- 如确需询问，见 [问题模板](../../skills/skylyn-development/assets/decision-question-template.md)。

用户给出了真正新的决定或更正时，在授权范围内更新其权威位置（对应 RM、当前 DR 或独立批准的规范版本）；稳定 ID、范围、明确限定、来源、后续替代关系和证据状态。旧记录保留，链接新结论，不同项目不复制一份可独立编辑的公共答案。若暂无法修改主仓库，在实际领域项目的既有工作记录/issue 或交接中留下**候选**更新和精确来源，再交有权者合并，不把本地推测写成公共已确认决定。不得复制未经授权的私有对话、原始报告或代码。

确实向维护者提交、具有跨会话意义的问题登记为稳定 REQ ID；实际用户回答后更新其状态及所属权威原文，已答 REQ 只链接决定 ID。维护者明确回复后，应更新相关索引映射与同义词，并运行 refresh --reviewed + validate + 测试；未回复的仍是待决，不删除、改名或重新提交另一个等价问题。用户授权结束或暂停时遵守原决定。详见 Skill maintenance.md。

## 5. 跨项目接入与验收

[接入模板](../../skills/skylyn-development/assets/adoption.md) 供 Minecraft、VERA20K、SC2 等独立仓库在本地 AGENTS.md 中合入；保留各自 Git/构建、许可、Host 约束，不替换它们的本地开发规则。运行前显式确定主仓库路径/来源版本；如使用安装包，把它的固定来源快照与 Skill 一致性列出；不要独自宣称最新。

建议对真的新会话设置 3 个检查点：①能否定位实际主仓库；②用不同表达检索到已有决策及限制；③面对缺失或冲突能否正确标出待决差额并继续未受影响的工作。主仓库提供 [本地检索回归和原文一致性自检](verification/decision-reuse-validation.txt)，不代表任意客户端已自动加载或所有 AI 都遵守。“减少重复提问”需在领域项目实际采用后的新会话观察，当前未执行跨客户端行为实测。

本次上传静态观察（非远程状态）：Minecraft M62 的根 AGENTS.md 已链接主仓库但仍指向旧 Reference 共享路径，没有显式 Skill/decision 入口；VERA20K current 的根 AGENTS.md 有严格本地工程规则但没有 SkyLyn 知识检索入口。建议按采用模板合入各自当前版本。未修改这两个独立实现仓库。

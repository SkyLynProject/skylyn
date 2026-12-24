# 测试、样例及证据

| 级别 | 适合验证 | 禁止误称 |
|---|---|---|
| Skill 自检 | 路由、引用、索引、案例覆盖、生成表一致性、错误输入 | 架构或 BOT 正确 |
| 公共工具单测 | 输入输出、边界、错误、整数/单位、确定性、属性 | 完整宿主通过 |
| 契约模型 | 状态转移、不重复占用、过期、反例 | 实际项目采用 |
| 领域原生测试 | 实际适配、合法操作、真实效果、撤权与回归 | 其他游戏也通过 |
| Benchmark/消融 | 固定条件、合理对照、作用与代价 | 单项成绩证明总体优越 |

每个新场景应有：真实问题、目标、不变量、最小合法初始状态、动作/事件、可观察 oracle、失败反例、重试/并发/撤权/版本等适用变体。真实运行先固定 commit、构建身份、Host、规则、配置、seed、时钟、预算。明确 N/A 的理由；BLOCKED 标缺失依赖；未执行为 UNTESTED。测试通过范围只限实际执行内容。
样例须有短 README 或注释，说明输入、输出、先决条件、运行命令、预期结果、不适用范围及是否可用于生产。用小例子说明接口；用失败例子说明边界。测试不要依赖不可见世界数据供运行智能使用。对照需公平，不为了消融故意写坏其他组。
新增功能前保留能力和完整闭环基线；单项、组合、组织、完整游戏分开评估；行动成本与计算成本分开。覆盖正常路径之外的失效和旧版本。新增/修复 case 后补防复发测试，能复现旧缺陷的测试才有诊断价值。
本 Skill 自带 `assets/reservation_example.py` 是**教学模型**，示范 oracle 如何覆盖排他预约、旧版本与释放，非真实池代码；`tests/test_knowledge.py` 只验证索引与教学模型，不替代真实 Host 测试。

`source-catalog.json` 收录可识别的原始场景/问答表行，不宣称覆盖全部散文案例。行号仅属固定源版本，范围与重复条目保留。查到旧 Q 与 DR-Q 时注意命名空间；无需把历史案例逐一复制为新测试。

## CAP-001 的测试治理
有效采集、功能恢复、强度通过分别记账。预先批准的观察模式可记录弱于历史强度的完整运行，但不允许缺测、越权、无效构建或虚构效果被当作通过。真实零值与缺测、解析失败、拒绝、未执行分开。CAP-S01–07 尚未执行；源报告的 Python PASS 不是本次独立验证。

## DR-002
Check R21-S01–10, R22-S01–08, R23-S01–11. Synthetic teaching tests do not upgrade UNTESTED real-host designs. Require coupled/independent real control topology, direct vs tool-authored persistent Task, partial semantic compatibility and multi-view identity, scoped interference, stale command/effect separation, resource-contention tests, known-object registration without consumer changes, unknown mechanics, real effects and regression. See [verification](../../../docs/research/verification/dr002-verification.md).

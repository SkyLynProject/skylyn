# skylyn-tools 维护手册

实际主仓库 `crates/skylyn-tools` v0.2.0 是试验性、无外部 Cargo 依赖的小型 Rust crate；现有 `knowledge`（Knowledge<T> / UnknownReason）、`quantity`（Unit / Quantity / QuantityError）、`advice`（Advice / ResponseDetail / QueryMetadata / Completion / Empirical）及 0.2.0 新增 `regression`（ComparisonContext / GateSpec / PairedObservation / evaluate_gate / CostObservation / decompose_costs）。以源文件、Cargo.toml 和 README 为准，不能按导航假定 API 或成熟度。2026-12-23 本地工具链（rustc 1.99.1）下 fmt/check/test/clippy 通过，原候选报告 24 项单元测试 PASS，记录见 `docs/research/verification/engineering-reference-repro.txt`；这仅是离线单测，不是宿主集成、阈值校准或跨项目采用证据，当前修订增加预期 seed 集合及方向性硬界限，修订源码的 Rust 检查 BLOCKED，不得沿用旧 PASS。

`regression` 的判定语义：上下文不同为不可比；预期配对必须事前冻结，缺失项不可通过；候选违反绝对 `candidate_limit`（最小化上界、最大化下界）时即使无基线也报退化；相对界零基线、非有限输入/中间数值及重复或未经计划的配对均不可作为 PASS；成本分解只做精确算术归因，结构性新增/消失路径不虚构每次成本。采样设计、置信区间、多重比较、行为 trace、权限与规则检查均由调用方负责。

## 进入库的条件
有真实消费者或具体领域需求；语义可独立描述；输入输出、错误与边界明确；不依赖整个 SkyLyn 运行时；可独立测试；许可和维护责任清楚。一般先在领域项目验证，再从实际案例抽离；小型基础工具允许先试验。跨项目 COMMON 仍遵守 SHARING。不是把各游戏代码集中复制进公共库。
L0 工具可以提供池、预约、条件求值、账本等通用运算，但不主动控制 Actor、写入独立正式组织状态或执行 Host 命令。实际 L2 manager、领域适配、游戏专用策略留在所属项目，除非已有证据支持提炼独立组件并获准。保持语言无关契约。

## 新增工具/修改 API 的最小交付
- 实际需求/调用者、相关 route/invariant、版本与适用差额；
- 类型及输入输出、错误、时间/单位、并发和时效边界（适用才写）；明确未知，不吞掉错误；
- 独立单元测试：正常、边界、错误；视需要加属性、并发、回归与 benchmark；
- 可编译文档样例或 `examples/`，不能只提供伪代码；README API 入口及限制，版本/迁移说明；
- 依赖、许可、安全、性能影响；不擅自扩大依赖或发布包；
- 消费者本地真实验证、实际版本及证据，按 SHARING 记录。

候选执行命令（从真实 workspace 根目录，检查锁文件和工具链，失败照实报告）：
```sh
cargo fmt --all -- --check
cargo check --workspace --locked
cargo test --workspace --locked
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo test --workspace --doc --locked
cargo check --workspace --examples --locked
```
需要性能测试时先定义数据量、预算、机器与基线；不能编造实际运行数字。锁文件确需更新时单独审查并记录，不通过删 --locked 掩盖依赖变化。无工具链标 BLOCKED。公共工具单测 PASS 不等于宿主符合性，另以消费者路径验证。

建议版本政策：遵循项目实际版本约定；兼容新增、修复与破坏性变更分别记录，0.x 不意味着可以无说明破坏消费者；锁定修订，保留旧 API 的迁移期/说明。更新工具导航与调用例子，保留真实失败。

RM-020 候选工具：机会有效性与期限、依赖检查、进展证据关联、观测状态。先验证实际消费者再提炼，暂未新增公共 Rust API。机会账本与任务状态仍归 L2。

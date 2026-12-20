# SkyLyn RM-007：生命周期、状态转换与鲁棒性

> **版本说明（2026-12-20）**：本备忘录为 v2.0 形成之前的研究记录，保留原设计语境。现行权责以 [v2.0](../../ARCHITECTURE.md) 与 [最终答复 RM-011](../note/SkyLyn-RM-011-公平性能力优势与最终设计澄清.md) 为准；历史待决事项不再视为现行未决。原 v1.0 规范见 [归档](../archive/v1.0/README.md)。

*Lifecycle, Actor Transformation and Resilience*

- 日期：2026-12-20
- 状态：研究备忘录 / Informative design and engineering guidance
- 基线：[Architecture v1.0](../archive/v1.0/ARCHITECTURE.md)、[CONTRACTS](../archive/v1.0/CONTRACTS.md)、[INVARIANTS](../archive/v1.0/INVARIANTS.md)、[CONFORMANCE](../archive/v1.0/CONFORMANCE.md)
- 设计依据：设计者本轮答复 Q25–Q26、Q34–Q35（关联 Q18、Q23、Q27），参照 RM-001–005；[研究索引](../research/RESEARCH-INDEX.md)。
- 证据边界：已确认的设计方向与工程推导分开；伪代码未作为真实宿主实现运行，新增场景均 UNTESTED。若与 v1.0 强制条款冲突，以冻结规范为准，参见 [变更提案](../proposals/post-v1.0-design-clarifications.md)。中文研究稿，英文全文待译。

## 0. 设计方向

L2 必须记住组织已经承诺和实际完成了什么。任务不因局部失败或系统重启而消失，Actor 的身体、能力和控制关系也可能因游戏机制发生改变。外部工具、玩家干预和未知事件均可能令原有认知失效。SkyLyn 应能隔离无效控制、根据实际世界重建有效工作，而不是重启一个全知中央控制器。

## 1. 任务存根与结算（Q25）

设计者明确：L2 保存任务存根，只有 L1 显式移除才能彻底抛弃。存根表示决定、承诺和过程历史；执行权、资源预约和存根是三种不同的状态。

| 对象 | 生命周期 |
|---|---|
| Task 记录 | 持久保留，含部分成果、终止原因、修订和证据 |
| 执行权 | 暂停、撤权、完成或取消后停止不再有效的新操作 |
| 资源预约 | 按实际使用、取消、释放、移交和当前授权结算 |
| 在途原生操作 | 记录准入及实际效果；不能回滚时如实保留 |
| 历史经验 | L0 根据合法记录归纳，不替代 L2 正式账本 |

玩家的最高权威保持不变；玩家可显式取消或修订，无须经过模型同意。L1 显式移除任务存根的具体归档/清理语义尚待设计（例如是否保留必要审计记录）。不把取消执行解释为立即物理删除历史，也不因保存存根而继续持有资源或保留旧行动权。

```python
TaskRecord:
    identity, decision_ref, revisions
    status
    accepted_effects, pending_effects
    allocation_refs
    termination_reason
    settlement_state
    history_refs

def terminate(task, cause):
    invalidate_new_work(task, cause)
    mark_settlement_pending(task)
    record_or_reconcile_inflight_effects(task)
    release_or_transfer_current_reservations(task)
    preserve_task_record(task)
```

结算可能异步持续；无需等待所有历史结果即可在无冲突且有效授权下分配新任务，但不得重复预约或重新提交不明结果的操作。

## 2. 善后与补偿

建设道路被取消时可能留下半成品、临时垫脚、材料和已准入未完成动作。L2 利用 L0 分析其世界影响，决定在现有委托内归还资源、移交或安排明确授权的清理工作。不能用已经撤销的权限善后；不可逆效果没有普遍的回滚保证。

```python
def settle(task, current_view):
    outstanding = L0.analyze_remaining_effects(task, current_view)
    for effect in outstanding:
        record_actual_or_unknown(effect)
    options = L0.suggest_cleanup(outstanding, current_view)
    if authorized_options_exist(options):
        L2.assign_separate_valid_cleanup_if_needed(options)
    else:
        report_unresolved_cleanup(task)
```

若任务有明确取消后处置政策，则依现行权限实施，否则等待具备权责的决策者。Q25 确认的是存根保留，不等于已批准任意补偿动作或永久保留所有日志。

## 3. 跨会话恢复（Q26）

设计者认可重启后应保存并重建状态。VERA20K 的接管及原生 AI 接管已有快速重新利用资源的历史经验描述；Minecraft 等长期世界更需要区分持久记录和即时执行。

| 状态 | 建议恢复方式 |
|---|---|
| L1 决策与有效政策 | 加载记录、核对当前授权与版本 |
| L2 Task、OA、资源/协作账本 | 加载后与合法宿主状态调和 |
| L3 局部计划 | 作为恢复候选，重新验证前置条件 |
| L4 运行实例 | 旧过程不可盲目续发原生命令 |
| 身份、原生规则、MOD | 核对会话、代次及当前机制 |
| 未确认效果 | 核对宿主收据、观察和因果，不能直接重发 |

```python
RecoveryCheckpoint:
    host_identity, save_identity, rules_version
    recorded_event_cursor
    authority_epoch
    task_and_policy_records
    reservations, actor_generations
    pending_operation_ids
    evidence_refs

def recover(checkpoint):
    isolate_new_submissions_until_valid()
    actual = Host.capture_legal_current_state()
    current_grants = Host.read_current_authority()
    catalog = L0.interpret_current_rules()
    L2.reconcile(checkpoint, actual, current_grants, catalog)
    for task in L2.recoverable_commitments():
        if valid_resume_policy(task, actual, current_grants):
            L2.rebuild_assignment(task)
        else:
            L2.pause_and_report(task)
```

恢复不要求全局停机：受损状态域未核对前不作新的不安全提交，未受影响且可独立验证的有效工作可继续。若原生 Host 没有稳定操作 ID 或事务性收据，无法普遍保证严格 exactly-once；记录不确定性并重新观察，必要时上报。不能依据相同库存数量推断某次合成一定成功。若玩家读取旧存档，世界版本变化需要区分时间线，不将另一世界的历史当作当前效果。

## 4. Actor 组合与转换（Q34、Q43）

Q43 已确认搭载期间保留原任务存根。设计者进一步区分两类载具：判断依据不是“进入载具”，而是原成员是否仍具备独立原生控制能力。Actor 是逻辑自治主体，不等同于引擎对象或一个可见模型。

| 宿主机制 | 运行角色 | L2 管理 |
|---|---|---|
| 多人载具、各席位独立操作 | 载具可成为受 L3 操作的控制对象；乘员各自拥有合法开火、上下车等控制入口时仍为独立 L3 | 成员身份、原任务、席位、共享资源及控制权 |
| VERA20K 战斗要塞式搭载 | 要塞本身是 Actor；按设计者描述，五名乘员随要塞开火，脱离须由要塞执行，无独立控制入口；其贡献表现为要塞的 L4 执行资源 | 保留乘员身份及任务存根，暂停其独立执行，管理组合能力 |
| 脱离 | 重新取得独立控制能力时，可恢复 L3 | 核对当前身份、能力、授权及任务可恢复条件 |
| 合成新单位 | 原 Actor 已消失时旧操作为空；新单位能力依原生规则解释 | 结算原资源、登记新身份及效果 |
| 死亡/消耗 | 无有效操作，不再可分派 | 生命周期及协作修复 |
| 暂不可见/未知 | 不等于确认消失 | 依法观察核实，标记不确定性 |

战地类比和战斗要塞机制来自设计者提供的场景描述，不是本轮重新测试的游戏接口。多人载具中的驾驶、炮塔和乘员席位可能独立控制，也可能共享排他控制资源。L0 应依据原生规则解释这些入口与互斥；L2 管理席位及实际分派；局部协商依据 RM-005。共享一个载具不等于共享所有乘员能力，不因一个受托乘员自动取得其他席位或玩家的控制权。

```python
ControlTopology:
    native_subjects
    autonomous_principals
    control_ports        # native command domains / seats / mechanisms
    allowed_controller_per_port
    exclusive_capacity
    capability_contributions
    exit_authority
    evidence, rules_version, revision

def on_native_actor_transition(event):
    topology = L0.interpret_control_topology(event.legal_state)
    L2.reconcile_native_identity(event)
    L2.preserve_original_task_records(event)
    L2.reconcile_control_ports_and_reservations(topology)
    invalidate_only_lost_independent_control(topology)
    publish_verified_combined_capabilities(topology)
```

`invalidate_only_lost_independent_control` 必须在实际准入边界生效，不得错误撤销仍合法独立的乘员操作。任务存根保留不代表所有旧任务继续执行；原生控制暂停时独立操作不可用，脱离后重新核对当前有效任务。no-op 不算成功。涉及未托管乘员仍核对 AUTH-03。Q47 已确认 L0 共同妥协及默认优先级、L2 在委托内排列；Q57 尊重宿主实际控制入口。见 RM-011。

## 5. 外部工具与 Panic（Q35）

设计者明确第三方工具是外部状态，应有 panic 兜底和灾难重建能力。合法玩家干预不是故障，但与异常工具、MOD 状态变化共享“实际事实不再符合既有计划”的调和需求。

```python
ExternalToolRecord:
    provider_id, version
    declared_semantics
    applicable_roles
    verified_support
    failure_domain
    observation_scope, command_scope
    budget_and_timeout
    status  # usable / unknown / quarantined / unavailable
```

| 事件 | 处理 |
|---|---|
| 玩家接管 | 立即使旧授权不再有效；核对在途效果 |
| 外部规则改变 | L0 更新能力目录；失效相关缓存和技能 |
| 外部工具 panic/超时 | 隔离相应实例，返回类型化失败或未知 |
| 局部 Actor runtime 异常 | L2 对账、重建合法分派，避免重复独立控制 |
| 持久化状态损坏 | 保留可恢复日志；重新观察，无法验证的记录标为未知 |
| Host 断连 | 不提交不能核对的原生动作；恢复后重建 |

```python
def on_disruption(event):
    affected = identify_affected_scope(event)
    quarantine_invalid_operations(affected)
    actual = observe_legally(affected)
    L0.invalidate_affected_analysis(affected)
    L2.reconcile_owned_state(actual)
    rebuild_only_valid_work(affected)
```

调用者必须限制外部工具的权限、计算预算及错误传播范围。注册声明不等于验证事实，更不等于授权。若第三方工具绕过统一准入，单纯捕获异常不能保证正确性；须利用宿主提供的隔离/受控适配机制。不能保证从任意不可恢复的数据损坏中完整还原历史。Q27 的“唯一不可用的是 L1”描述正常运行设计中允许主动缺席的决策者；本节讨论非正常故障，不将其他职责缺失视为合法新运行模式。

## 6. 验收场景（UNTESTED）

| ID | 注入与验收 | 对应 |
|---|---|---|
| R7-S01 | 建造半途取消：旧权限失效、部分成果保留、无重复占用；善后使用新有效授权 | TASK-01–03, AUTH-04 |
| R7-S02 | L1 显式移除前，失败/完成记录仍可查；任务存在不等于活动控制 | TASK-01–03 |
| R7-S03 | 宿主动作准入后、账本提交前崩溃；重启核对而非盲目重发 | EFFECT-01/02 |
| R7-S04 | 读旧档、规则改变、旧消息迟到；代次和世界身份核对 | ASYNC-02, KNOW-03 |
| R7-S05 | 搭载、脱离、未托管乘员；独立控制暂停、组合能力合法、无能力并集错误 | ACTOR-01/02, AUTH-03 |
| R7-S06 | 单位合成及死亡；旧控制为空、资源结算、新身份独立确认 | RES-03, EFFECT-01 |
| R7-S07 | 外部工具抛错、超时、返回旧结果；局部隔离，其他独立工作继续 | KNOW-04/06, ASYNC |
| R7-S08 | 玩家切换托管、MOD 状态变化、服务重启；重建受影响范围，当前授权优先 | AUTH-01/04, RES-03 |

补充 R7-S09（UNTESTED）：同一组人员分别进入独立席位载具和受组合实体控制的载具，验证前者保有各自授权的 L3 入口，后者停止独立执行但保留任务存根；注入多人控制冲突、乘员撤权及脱离，不错误合并控制权限。

## 7. 研究支撑及工作索引

Sagas 的长期事务/补偿思想、Lamport 事件顺序及形式化状态模型可供参考，见 [RELATED-WORK](../research/RELATED-WORK.md)；世界操作不保证可逆，补偿不是事务回滚的机械复制。建议 P28 任务存根与执行权分离、P29 恢复基于事实重建、P30 Actor 身份与执行角色分离、P31 外部状态鲁棒性。编号与具体机制均为研究工作索引。

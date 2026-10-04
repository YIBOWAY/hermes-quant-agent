# Grok Bot 复盘与链路状态核实（下午场）

核验时间：2026-09-11 下午，49-agent 审计（上午）之后的第二轮；39 个子 agent（7 维度 + 对抗复核）。
方式：grok-bot CLI 拉取全部 9 个 bot 各 60 条 transcript，与本地账本/部署实况交叉对账；只读，未改任何产品代码。

## 一、链路健康度：三个真修复已上线且在跑

正在运行的服务（frontend :3001 / backend :8765）执行的就是源码仓 HEAD `36fb08eb`（部署镜像非陈旧），LaunchAgents 指向镜像，intake worker 存活（300s 轮询）。

| 昨日审计缺陷 | 当前状态 |
| --- | --- |
| hung_sleeve_effect 把新仓本金 seed 当盈利 | **已修**（70d414b5，allocated-cash 记账 + 回归测试通过） |
| Futu/OpenD 瞬时断连丢整天 | **已修**（e38c5c4e 在 main；b 分支 3423a5c3 内容字节级相同；503 + 2s×2 重试） |
| 自动启用无增量要求 | **已修**：compare_increment 要求预先声明 increment_objective，formula-only 提案不能再自动启用 |
| 冬令时执行槽 22:25 早于开盘 | **部分修**：槽位移到 22:35 + XNYS session_open+5min 门 |

## 二、仍开着的问题（按深度排序）

1. **DSR n_trials 仍统计错对象**（经对抗复核确认）：`trials.py` 的 family = 本地账本同 universe_digest 的行数，云端考虑过但未落账的假设完全不计；真实账本里甚至有同一假设重跑被计成 2 个 trial。gate 判定不具定义级可复现性的问题原样存在。
2. **BLOCKED 执行计划永不自愈**：瞬时取价失败 → plan 永久 BLOCKED → 次日 `execution_already_exists`，那一天观察永远丢失；`MISSED_WINDOW` 状态定义了但全代码无人赋值；且 EST 下窗口恰在 22:35 开启、调度零余量。
3. **`forward_status='not_started'` 仍是写死常量**：在跑的 sleeve 也显示 not_started。消费方（界面/报告）不得把它当作前瞻状态证据。
4. **无降级/退役路径**：`quarantine_sleeve → complete_demote` 生产代码零调用者——坏 sleeve 会无限期挂账。
5. **静态 24 股 2026-09-07 快照回测到 2015**：幸存者偏差仅在 profile/capabilities 里披露，未修复。但注意：dea3426 + 36fb08eb 已让 intake 接受 strategy_spec（≤60 股、日/周/月频、top_n、权重、exposure），"固定 24 股月度 Top5 协议"的说法已过时，应退休。
6. **provenance_verification 恒为 `submitted_not_independently_fetchonly`**：引用文献从不实际抓取核验。
7. **新路径零收据**：strategy_spec/increment_objective 自部署后没有任何一张真实提案走过；第一张带这两个字段的投递是真正的验证证据。

## 三、Grok 侧路由审计

方向大体正确：总监 prompt 维护双队列并做可表达性预筛；角色 prompt 明确禁止把不可表达假设硬改写成 OHLCV 代理。仍开着：

- **结果回传只有散文约定**：`reconcile <job_id>` 只读端点存在（external_intake.py:915，wrapper allowlist 也放行），但 TEAM.md 把 bot 限制在 4 条命令、从未告知 reconcile——这就是云↔账漂移的结构性根因。
- **云日结与本机账本已演示过漂移**：09-10 日结把 HQA-20260910-01 的终态写成 `intake_daily_budget_exhausted`（那是当天 08:18 一次更早的独立事件），真实终态是 10:12 ran-and-failed、blocker=`correlated_duplicate` ρ=0.766。
- **capabilities 只枚举 24 只默认股**，而文档让 bot 在 ≤60 股池里选：合规的 bot 可能选到无 Futu 数据的票，验证期才失败。
- **StrategySpec.selection=bottom 无文档**：照文档取反表达式 + 又设 bottom = 双重取反，静默产出反向组合。

## 四、9 个 bot transcript 复盘（每项成果的下游去向）

**被真正用起来的（5 项 intake + 若干证据件）**：
- `HQA-20260909-01`（near_high_252，论文机构卡→总监→因子工程 JSON→本地）：唯一 completed，唯一在跑 sleeve（865107383db9，仍 [私有金额省略] 空仓）。注意：增强版相对基线收益/Sharpe 更差（20.91%/0.913 vs 23.16%/0.936），它是旧规则下自动挂的，新 compare_increment 规则下不会再发生。
- `HQA-NIGHT-20260910-01/02/03`（Amihud126 / Bali MAX / TSMOM 趋势质量）：全部投递、全部终态 failed（dsr_failed，03 另有 correlated_duplicate 0.792）。
- `HQA-20260910-01`（隔夜 Mean21）：投递，**本地 DSR 通过**，死于 correlated_duplicate ρ=0.766>0.70。这是 QA 唯一 retain 的方向，也是最有价值的待办。
- 证据件落盘：paper-phase2-audit.md、market-wave1.md、market-phase2.md、Grok Bot 用法调研；MISSING_SHOW_FIELDS 升级为 ISSUES.md ISS-A005。

**滞留/断掉的**：
- 云端 OSAP 大批量筛查：09-10 批 15 项 + 09-11 批 55 项，全部标「非 Hermes/不投递」——设计内归档，但**零收敛动作**（没有任何一项被选出深入）。
- 开源社区登记簿 M01–M14：仅 M11 出过卡且已被夜班覆盖，其余全部止于登记。
- 仅云端落盘、本机无文件：TugOfWar 边界清单、Novy-Marx GP/A 卡（DN-GP-01）、两张隔夜卡（qf-lib close_open_gap、OHLC-Vol log，总监声称已入库 oss-wave1.md 但文件无此内容）。
- DelLTI 审批卡 05:34 过期未批（但 CLOUD-OSAP-DELLTI 研究本身已完成并归档）。
- Amihud 窗口 21（因子工程交付锁定）→126（实际投递）在 transcript 里无变更记录。
- card-paper-01 卡面写取负、实际投递未取负——卡与提案自相矛盾。
- 「Hermes 已同步」在群消息里只表示「进度发到了群」，**不代表进了本机账本**——这个措辞有误导性。
- grok（通用 bot）：内容为 bilibili APK、海力士 ADR 溢价闲聊，与本管线无关。

**QA 层有效性**：独立质检 5 批全部 pass/可提交，本地拒绝 4 批——但这不构成 QA 失职：QA 的「可提交」仅声明材料合格、明确不含 alpha 有效性；两侧职责分明。真正值得注意的是隔夜因子两侧结论的张力（QA retain + 本地 DSR 通过 vs 相关性门拒绝），根因是相关性对比未剥离市场暴露。

## 五、本仓未提交 WIP（codex 硬化批）

54 文件 +1533/−162，是一批正交的防御性硬化（loopback 代理绕过、fail-closed 校验、陈旧 artifact 不再正常渲染、自更新 promote/rollback 安全、安装治理），**不是** A0–A7 修复（那些在 Platform 仓已提交）。23 个代码文件全部有配对测试改动，目标子集 74 测通过；尚未提交、未部署到 runtime worktree。

## 六、今日下午的动作

- 修复 `~/.claude/skills/grok-bot/scripts/grokbot.py`：token 新嵌套位置（cursor-accounts）+ CLIENT_VERSION 0.18→0.47（详见 memory）。
- 向研究总监发出带修正的恢复令（strategy_spec/increment_objective/converge/reconcile/隔夜因子边际增量/滞留件带回/观测运维待办）。

## 建议优先级（未执行，待主人定）

1. P0：BLOCKED 计划自愈 + MISSED_WINDOW 赋值 + 执行槽留余量（观察层仍在静默丢天）。
2. P1：DSR 的 trial family 改按假设身份（proposal/digest）统计，而非账本行数。
3. P1：能力面列出 strategy_spec 可选股票池（或给出数据可得性查询），堵「合规但无数据」的坑。
4. P2：退役路径接线（quarantine→demote）；forward_status 改由真实观测状态推导或删除该字段。
5. P2：云端日结改由本机账本事实生成清单（对账而非记忆）。

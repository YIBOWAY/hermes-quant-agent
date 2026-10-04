# Phase 0 对抗复核与 v2 计划转正收据

日期：2026-09-16。复核线：本机 Claude，16 agent workflow（wf_c8e33284-559，8 维核查 + 高风险结论逐条对抗证伪；核查全程只读——未 commit/push、未部署/重启、未手工触发周期、未调 Futu/外网、未改任何账本/缓存）。本文是准入级摘要；各维度的命令级证据在会话临时证据目录，结论以本文为准。

## 一、总结论

alpha-reset v2 计划的 Phase 0 完成声称**主体真实**：T0.0/T0.1/T0.2/T0.3/T0.4（代码）/T0.5 的关键事实全部经独立重算或亲手重跑确认。Kimi 线文书另有六处数字失实或夸大，见第四节；其中审计文档的两处数字错误已在本提交就地更正。

| 项 | 判定 | 要点 |
|---|---|---|
| T0.1 代码（Platform `284f4bd7`） | 成立 | `ret_code`/`ret_msg` 只在 FutuProviderError 边界透传（isinstance 守门），仅 3 处 provider 边界落账，重试/信号判定零改动；5 个新测试中 4 个在父提交上确红，第 5 个是有意的负向守护 |
| T0.1 部署 | 成立 | 镜像 reflog 2026-09-15 17:32:58 fast-forward 至 `284f4bd7`（与源码 main 同点）；09-15 22:35 自然周期记录含 `provider_error_codes`（空列表）、status=ok |
| T0.2 账本映射 | 实质成立 | n_trials=39 按 `trial_sharpes()` 独立重算成立；09-11 09:53–09:54 UTC 恰 6 份投递；correlated_duplicate=10、cost_sensitivity_failed=1、工程重放=0 全部 UPHELD |
| T0.3 auto_enable | 成立 | 镜像 policy.json `auto_enable=false`（0600），policy-changes.jsonl 末行 09-15 17:12 留痕，authorization 字段对齐 |
| T0.4 补丁（worktree 3 提交） | 语义成立、文书有失实 | 详见第二节 |
| 自然周期 | 字面成立、一处夸大 | 6 连 data_unavailable 与 3 连 ok 的字面状态与排班槽全部对上；但 09-14 22:46 的 ok 是空转周期（无可评估信号集），数据承载的 ok 实为 2 个（09-15 06:15、22:35，后者以 futu_snapshot 价成交 1 笔）。「数据断流自 09-14 22:46 恢复」的说法不成立；G7 连续 10 周期计数按数据承载口径 |

## 二、T0.4 补丁复核（feat/phase0-observation-recovery）

执行安全语义经评审与独立复跑两个维度确认：

- **有界重试**：实测上限 = 3 次调用 + 2×30s sleep；重试路径全程零写入（唯一写点在 break 之后），不可能重复成交；计次用固定次数而非墙钟 deadline，时钟回拨/夏令时不影响。
- **MISSED_WINDOW**：private-identifier-001 的 08-31 计划数据事实已核（blocked / next_open / target 2026-08-31），部署后首个自然运行将转 MISSED_WINDOW——这是诚实终态，不是故障。
- **非取价 BLOCKED 永不重试**；**过期计划无任何重新激活路径**（含对 recovery 扫描顺序的排查）；**绝不迟到成交**靠的是既有的 target_date 精确等值过滤 + 无重激活路径（补丁不新增成交保护，属既有性质的保留）。
- **diff 无夹带**：`284f4bd7..HEAD` 恰 12 文件 786+/47-，全部在声称范围内。
- **测试**：收据的「322 = 313 通过 + 9 跳过」被独立精确复现（实为 **11 个**测试文件，收据写 12 口径差 1）；worktree 改动文件在补丁下真实全绿；复现前提取决于 `PYTHONPATH=<worktree>/src`——venv 的 editable .pth 指向主 checkout，在 worktree 直接跑会把代码解析到主仓源码并产生 28 个假失败——此前提收据未写。「独立复跑 205 项」无任何可复现命令，未成立。

发现的缺陷（分级，均不阻塞部署，已记入计划 T0.6）：

- **P1**：30s 退避的 sleep 在持有账户/sleeve fcntl 跨进程锁期间执行；Futu 断供期并发的 API/CLI 变更请求会在 30s 锁超时后 500。当前暴露面 ≈ 22:35 launchd 槽 × 1 个 running sleeve × ≤60s/计划，随计划数线性放大。必须在扩 sleeve 数或 Phase 2 之前修复。
- **P2×3**：确定性取价证据失败（`strategy_definition_open_evidence_invalid`、provenance 拒绝）被包进瞬时重试集，白等 60s 且误导归因；重试留痕只写内存 metadata、不落盘，崩溃即丢 attempts；「有界」仅按次按计划成立，恢复预算实为 60s/次/计划——断供超 60s 仍丢交易（但多了诚实终态）。
- **P3×4**：ops_status 与 execute-pending API 不含 missed_window 计数（诚实化只在 d34 收据与 CLI 可见）；重试期间不复检窗口；Runner 构造期不校验新参数；`sleeve_id=None` 时会扫描全部 sleeve（含 stopped / 非 d34 管理），越过 D34 周期作用域。

## 三、决策（主人 2026-09-16 委托本线决策）

1. **T0.4 补丁：批准合入并部署。** 合入 Platform main（与 Claude 线 `284f4bd7..8ef4b1a9` 的 8 个修复提交并行合流；分支上 b519d113 与 main 上 b099b94a 是同义 d34 断言修复，merge 时自解）后 ff 部署镜像，按 A7 窗口避开 21:00–23:30 与 06:15 槽。部署注意：此前备份镜像 323MB options_cache.duckdb（8ef4b1a9 批首次真实读取会做幂等 ALTER 补列）；部署后预期 private-identifier-001 的 08-31 计划转 MISSED_WINDOW（诚实终态）。缺陷修复立 T0.6，P1 为扩 sleeve 数 / Phase 2 的前置。
2. **本计划转正**：`docs/README.md` 已改，2026-08-19 计划冻结为历史；§8 授权清单随之生效——A2 闸门 v2 的切换正式准入按 §8 与原则 2 仍由主人审阅；安全红线（kill_switch=true、live_trading_enabled=false、release_authorized=false）不在任何授权范围内。
3. **auto_enable**：维持 false 至 Phase 2 闸门 v2 评审通过；届时执行线 agent 按收据条件重开并留痕，不再要求主人亲手（2026-09-16 主人指令：项目目标是完完全全的自动化）。
4. **Phase 1：有条件开工**（缺口在「输入」而非「人力」）。开工前置清单：T1.3 阈值与产物路径补齐（本提交已写入提案值 v1）；开工第一件工程 = Futu `RequestHistoryKLQuota` 只读查询脚本 + 一条可复算的 used/remain 记录（09-11 一次性快照 used=163/remain=837，60 只 ≈ 余量 7%，风险低但必须实测）；provider 逐标的失败隔离（T1.2 前置，`_fetch_ohlcv` 无 per-symbol try/except、1 只退市标的令整批失败）；退市/改名样本外部来源由 T1.1 选型（库内 security_catalog 剔除退市、FinanceDatabase 标志不可靠，均不可用）；跨源价差以最近共同 K 线段替代（Longbridge 历史区间额度 0/0 已两次证实）。T0.4 部署不硬阻塞 T1.1/T1.2 数据工作，但阻塞 G7/KPI 与 Phase 2 闸门评审。

## 四、文书更正记录（本提交涉及的四处文件改动）

- `docs/audits/2026-09-15-trial-ledger-mapping.md`：两处数字就地更正（共享 baseline 13→14；baseline dsr_failed 16→15），行号口径（0-based）已在更正块说明。
- `docs/plans/2026-09-14-alpha-research-reset.md`：状态说明由「候选计划」改为「现行计划」；头部补 T0.4 复核通过与空转周期口径；T0.1 验收列改为已留证口径；Phase 1 表补 T1.4、T1.1/T1.2 产物路径与复核已证事实、T1.3 预设阈值提案值；Phase 0 表新增 T0.6。
- T0.1 收据的「147 项全绿」仅在 HEAD 成立：`284f4bd7` 提交粒度上留有一个红断言（signal_outcomes 精确断言缺 provider_error_codes），由 Claude 线 `b099b94a` 与 T0.4 分支 `b519d113` 同义修复。
- 「两仓 git status 均为 0」仅覆盖源码两仓；Platform 部署镜像另有 2 个服务自写 CSV（earnings_calendar/sp500_nasdaq100）的 M 与 2 个历史 stash，属运行态事实、非失实。

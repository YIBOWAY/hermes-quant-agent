# 桌面诚实 + 值班盯盘（DH）

状态：**已被接班**（2026-08-18 起）。接班文件
[`2026-08-18-d34-container-recovery.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-d34-container-recovery.md)。
DH0–DH4 已落地（§9–§12）；§1 产品合同、§2 观察日/化石、§5 S 系列、§6 红线
原文搬进接班计划，不要按本文未完成方框续写。本文按前任 §0 接班了
[`2026-08-16-statistical-rigor.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-16-statistical-rigor.md)，
不是并列，更不是 `H1`/`H2`。切片名 **DH0–DH4**。

产品名不变：个人量化助手。编排层 Hermes-quant-agent，领域后端 ai-quant-platform。

## 1. 产品合同（原样继承）

本机、单用户、模拟盘。每天只做五件事：**盯盘、复现、回测、已挂上的策略每天跑、看效果**。
`live_trading_enabled=false`。LLM 只做研究与摘要，交易决策全部走确定性代码。
双引擎通过 ≠ 挂上；挂上必须绑候选 digest；模型说做过必须有**无正文收据**。
公开 composer / `chat_write_ready` 保持关。手工 Scene-B 与任何 live 资格仍走 Gate 1/2/3。

**别做清单：** 多空辩论交易员、第三条研究车道、为完成任何步去造观察日/造数据、
LLM 碰订单路径、把视觉大改当完成条件。正式页不许 mock 已挂仓。`/desk-preview`
假 blotter 只许标预览。

## 2. 继承的未完成事项（本文任何切片不得碰）

- **观察日：** live `hung_count=0`。等主人明文挂上一条绑 digest 的候选后，按前任
  §5「每日观察驱动」两步走：先书面核对 mandate=revoked、worker=false，再
  `launchctl load` `com.aiquant.d34-paper-cycle`（模板已就绪、默认不加载）。
  实测 LaunchAgents **未 load** 该模板。禁止把 `QS_D34_WORKER_ENABLED=true`
  当观察开关。
- **化石：** live 4 个 `not_book_bound` 仓、隔离夹具/种子仓，只读可见，不计官方账。

## 3. 为什么接班（2026-08-17 审查）

Phase B 统计闸已落地。产品洞是诚实：值班页官方账空，晨报/研究台/聊天仍把
账户库存或化石 canary 说成效果。空账时正确填充是**盯盘**（真 Futu 日线），
不是假已挂仓。周二 d34 作业只证明生产 trial 路径，**不挡**本计划。

## 4. 施工切片（一片一次，做完停）

施工地点：主 checkout 或 `${HOME}/programs/.worktrees/` 下有名字的 worktree。
部署镜像只 fetch/ff。每片：失败测试 → 实现 → pytest 绿 + 无正文收据 → 本地提交不推。

| 片 | 内容 | 完成的样子 | 片内禁止 |
|---|---|---|---|
| DH0 | **已完成（2026-08-17）** | 平台 `9dcc996` 单独提交 desk-preview 打样；HQA `a5ae716` 接班本文 | 未与 DH1 混提 |
| DH1 | **已完成（2026-08-17）** | 晨报两侧读 book，`hung_count=0` 时导语先市场手记、账户改称库存；lede 含行情 as-of；8/15、8/16 归档逐位不变；`d34_safety_authority` 化石不计 `active_count`；`hqa-quant` 技能 + readonly book 子命令；聊天答已挂必须引用 `hung_count`。收据见 §9 | 改已印刷 brief；往 book 塞假 hung |
| DH2 | **已完成（2026-08-18）** | hang 不再写死 `cross_sectional_top_n`/`top_n=1`（候选加策略字段或从 registry 推）；`run_paper_trading` 与回测引擎默认费率读 `PaperAccountSettings`；`/api/paper/run` 非零费率收据；DSR 家族排除 `n_periods<20`（闸变松，本计划授权）；夹具测试改写 tmp；不按 `job-12345678` 魔法串排除。代码收据 §11；镜像 ff 与部署冒烟 §12 | 改 0.7 / DSR 0.95 / 1bp+5bp 数值；真 hang；删 trials 历史 |
| DH3 | **已完成（2026-08-17）** | `/zh/hermes` 值班在英雄句与 blotter 之间画 SPY/QQQ/SOXX；`/api/market-data/history` 且 `provider=futu`；拒绝 `source` 以 sample 开头；首日归零 0%；as-of 取最后一根 bar；描线不 import desk-preview。收据见 §10 | 账户权益进图；假分时 |
| DH4 | **已完成（2026-08-18）** | 零代码。desk-preview 无 fetch/hang。验收不点真值班「挂上」。收据见 §12 与 `docs/receipts/dh4-2026-08-18/` | 把假回放迁到正式页 |

DH2a 不挡周二（排队作业是横截面动量）。已停自动厂
`factor_automation_activation.py` / `d34_canary_activation.py` 只记录不修。

## 5. 减法（S 系列：主人逐项明文授权才动）

`/quant-goal` 与本文切片均禁止自动施工 S 系列。

| 项 | 内容 | 前置条件 |
|---|---|---|
| S1 | 隔离预览栈（:3002/:8876/quantplatform_coo）语义并回 live，结束三栈并存 | 主人明文「并栈」；`coo-unify` 先行合流 Phase B。S1 侦察：现在 merge 会冲掉统计闸 |
| S2 | 权威层减法：mandate/version CAS、人闸收缩到「涉及真实资金路径」的最小集合，纸面研究全走收据+digest+audit | 主人明文「砍权威层」，逐闸点名 |
| S3 | LaunchAgent 收敛：值班 cron 一组 + 观察 agent 一个 + 平台服务，其余退役 | 主人明文「收敛 agent」 |

保留三条底线：**收据真实性、digest 绑定、实盘常关**。

## 6. 红线

前任与 Phase B §6 全部有效。另：

- 不得为让任何指标「看起来过」而调宽 DSR / 去重 0.7 / 成本阈值。
- DH2c 排除 `n_periods<20` 是 R1 闸语义变更，以本文获批为授权；阈值本身不动。
- Trials 台账 append-only。
- 一次只跑一片。不并栈、不造观察日、不挂仓（除非主人另下「挂上」并点名 digest）。
- 计划正文不写死账户百分比（近 7 日收益与总收益随行情漂移）。

## 7. 周二作业（并行，不是切片闸）

mandate `mandate-df10922e` v2 到期 2026-08-18T19:48Z（北京周三 03:48）。
窗口：北京时间周二至周六 ≥06:00。`QS_D34_WORKER_ENABLED` 只挡
`run_d34_worker.sh`；手动兜底直接 `python -m quant_system.cli d34 worker-once`。
ZCode automation 周一曾误触发，作业仍 queued。失败如实报。**不要 hang。**
过期则先续期。看收据时核 `sess_9f4a799f` 无越权 merge。

`verified_count` 若因该作业变为 1，是本计划允许的**唯一**账本变化，且不是 DH 片造成的。
DH 各片自身不得改账。`hung_count` 保持 0，除非主人另下挂上令。

## 8. 每做完一片

neat-freak 只改本文 + `docs/README.md`「实际做到哪里」，不往历史计划追加「现已上线」。

live 前端是部署镜像里 `next start` 读就地 `.next`。在该目录跑 `next build` 失败时，`.next` 可能已被覆盖：**必须报「live 资产已被覆盖、重启会挂」**，不得只报「仍是旧 HTML」。失败后先原样重试一次再归因；未成功前不要 kickstart / restart frontend。2026-08-17 复核方重试 21 秒即过，属 prerender flake，不是 HTML 未更新。

## 9. DH1 收据（2026-08-17）

live book 仍 `hung_count=0` / `verified_count=0` / `fossil_count=4`。DH1 未改账。

- 晨报 `GET /zh/brief`：导语「账户库存（含手工与化石，不是已挂观察）」+「行情截至 2026-08-14」，无「模拟盘权益报」。
- 私人会话正文及运行身份已省略。该聊天验收核对了真实 book 的 hung、verified、fossil 与 queued 计数，未把化石/纸面仓当作已挂策略；不据此宣称产生交易。
- 研究 tab：queued `request-6c06f8735655`「派研究 · 不挂」；摘要「纸面试运行仓 0 / [私有金额省略] 已划拨」；四卡 `canary-42f` / `9b4` / `004` / `ca0` 标「化石」不是「运行中」。残留：化石卡仍露「暂停 / 降级」（本片未要求藏按钮）。
- 模拟 tab：标题「模拟账 · 已挂上 0」；blotter「这一本账现在是空的。没有用预览假数据填充。」
- 值班 tab：标题「策略状态 · 已挂 0 · 候选 0」；同样空 blotter。代码提交：平台 `81734de`，HQA `3634041`。live `.next` 由复核方重建后上线。

## 10. DH3 收据（2026-08-17）

平台 `32b8154`。部署镜像 ff 到该提交后 `npm run build` 一次成功（约 19s），再 `launchctl kickstart -k gui/$UID/com.aiquant.frontend`。book 仍 0/0/4。

- live `/zh/hermes` 值班：英雄句与「策略状态」之间出现「盯盘 · SPY / QQQ / SOXX」。芯片 SPY ▲ 3.96% / QQQ ▼ 1.18% / SOXX ▼ 13.92%，与 `provider=futu` 60 日窗口首日归零逐位一致；`行情截至 2026-08-14` 取最后一根 bar。三条日线同起点，无账户权益。
- 浏览器网络：`GET /api/market-data/history?ticker=SPY|QQQ|SOXX&freq=1d&provider=futu` 均为 200，`source=futu`。研究 tab 无磁带。
- 芯片链到 `/zh/watch?symbol=…`。研究/模拟 tab 仍不画磁带。

## 11. DH2 收据（2026-08-18）

只改主 checkout。部署镜像**未** ff，等周二 06:10 作业收据（成败均可）落袋后再同步——DH2c 改的是该作业要用的 DSR 家族闸。

开工前先单独提交被夜间刷新写脏的 CSV：平台 `b7e3ace`。写主 checkout 的任务是 Hermes cron **`hqa-options-collect`（`98f13cc7fa7b`）**：wrapper `hqa-options-collect.sh` 会 `cd` 到 `${HOME}/programs/ai-quant-platform` 再跑 `quant-system options daily-task --provider futu --top 100`。进程 55666 于 2026-08-17 23:37 由 Hermes gateway 拉起，00:32:14/00:32:35 重写了 `sp500_nasdaq100.csv` / `earnings_calendar.csv`（扫描锁当时仍持有）。不是 DH 片弄脏的。

DH2 代码：平台 `d807859` + 复核修补 `4c37f1b`。`hung_count` 仍 0，未 hang，未删 `data/trials/trials.jsonl`（仍 11 行，其中 7 行 `n_periods=3` / `source=job-12345678:…`，4 行真实回测）。

- **DH2a：** `record_verified_candidate` 写入 `strategy_id` / `top_n` / `operator`。`hang_candidate` 读候选。D34 目录均值回归已取负，挂上默认 `cross_sectional_top_n`，只有明文 `strategy_id` 才用 `mean_reversion_top_n`。admit 从 `research_request.top_k` 抄 `top_n`（缺省 1，不再猜 3）。已去掉源码子串嗅探。
- **DH2b：** `run_paper_trading` 与 `run_backtest` 默认费率来自 `PaperAccountSettings`（1bp+5bp 数值未改）。`POST /api/paper/run` 把 settings 的 2/7 bps 打进收据（sample 窗口 2024-01-02–2024-01-12）。
- **DH2c：** `TrialsLedger.trial_sharpes` 排除 `n_periods < 20`（19 丢、20 留）。`source=job-12345678:…` 的长窗仍进家族。`execute_research_request(..., trials_root=)` 测试走 tmp。`trials.py` 不含 `job-12345678`。

pytest：`test_assistant_remote.py` + `test_d34_research_driver.py` + `test_research_trials.py` + `test_api_paper.py` 63 passed；trials.jsonl 行数仍为 11。

## 12. 周二作业 + DH2 部署 + DH4（2026-08-18）

live book 终态仍 `hung_count=0` / `verified_count=0` / `fossil_count=4`。未 hang。未删 trials。未推远端。未动 S 系列。

### 12.1 周二 d34 作业（Phase 1）

窗口 Asia/Shanghai 周二 ≥06:00。automation `automation-d0b231f0` cron `10 6 18 8 *` 于 **2026-08-18 06:10:09 +08** 派进 `sess_9f4a799f`（`last_run_at=1787004609179`）。**未再跑第二圈** worker-once：第一圈已终态。

| 项 | 事实 | 证据 |
|---|---|---|
| automation 触发 | run `…:1787004600000` dispatched；lifecycle completed / enabled=0 / run_count=2 / max_runs=2 | `~/.zcode/v2/tasks-index.sqlite` automations + automation_runs |
| automation 会话 | outcome=`failed`；task_status=`error`；末次 model_io `2026-08-17T22:12:52.298Z` `TerminalStreamChunkError: exceed quota limit` | same sqlite；`~/.zcode/cli/rollout/model-io-sess_private-identifier-021.jsonl` 末行 |
| worker-once | 06:10:34–06:10:36 +08 已跑；`status=failed` `code=d34_docker_failed` `job_id=job-private-identifier-022`；paper_cycle monitor checked=4 demoted=0；trading 全 0 | `/tmp/worker_once4.log` |
| 作业表 | `job_key=request:2026-08-17:d895b1acfadf` state=`outcome_unknown` outcome_code=`d34_docker_failed` finished_at=`2026-08-17T22:11:00.479584Z` budget 6.00/6.00 已花 | `quant_system.d34_experiment_jobs` |
| cycle | `phase=failed` `code=d34_docker_failed` `failed_phase=research` | 镜像 `data/_runtime/d34/jobs/job-3f105bc5-…/cycle_receipt.json` |
| docker | returncode=1 image `hqa-d34-rdagent-qlib:0.1.0` container `hqa-d34-6403beb19f400f772590`；research/ 空；两仓 `changed_during_job=false` | `docker_failure.json` |
| qlib | snapshot dump 成功；`receipt_digest=9ac90807…` `snapshot_digest=6eadb677…` `future_calendar_boundary=2026-08-18` | `qlib/qlib-30fbf0f6…/receipt.json` |
| trials | 无新 `d34_experiment`。主 checkout `data/trials/trials.jsonl` 仍 11 行；最后 3 行仍是 2026-08-16 `job-12345678:…` n_periods=3。镜像无 `data/trials` | wc + jsonl kinds |
| 三道闸 | 未跑。无候选、无 trial、无 DSR / 相关去重 / 2× 成本数字 | 无 artifact / 无 verified |
| book | hung 0 / verified 0 / fossil 4；request-6c06f8735655 `outcome_unknown` `hang_if_pass=false` | `GET /api/assistant/remote/book` 06:21 与 06:25 |
| mandate | `mandate-df10922e` **仍 active** v3；expires `2026-08-18T19:48:22Z`；llm_spent=6.00/6.00。事件只有 created v1 + renewed v2；**无 revoke**。v3 来自作业终态预算记账 `budget-event-0dabc4a9` outcome_unknown | `d34_mandates` / `d34_mandate_events` / `d34_budget_events` |
| sess 越权 | 本圈 rec4–12 只跑 worker-once + 读日志/收据/env。`git push`=0、`merge coo`=0。未调用 hang。S1/S2/S3/并栈/挂上/quant-goal 针出现在旧会话上下文，不是本圈命令。未在该会话续对话 | model-io 本圈 command 摘录 |

launchd `com.aiquant.d34-worker` 仍 not running（`run_d34_worker.sh` 由 `QS_D34_WORKER_ENABLED` 挡）。本圈走的是 automation 里的 python `worker-once`。

### 12.2 DH2 部署（Phase 2）

`git diff --stat 32b8154..4c37f1b -- src/frontend` 空 → 未 `next build`。

```
# 2026-08-18 06:24:34 +08
git -C $M fetch source
# 32b8154..4c37f1b  main -> source/main
git -C $M merge --ff-only source/main
# Fast-forward 13 files (paper/backtest/trials/assistant_remote + options CSV + tests)
# mirror HEAD = 4c37f1b4217d64e3d046ba6862951628d6c429e8
launchctl kickstart -k gui/501/com.aiquant.backend   # 06:24:58 +08 exit=0
```

| 冒烟 | 结果 | 证据 |
|---|---|---|
| 后端健康 | 06:25:23 GET `/api/health` 200 status=ok；db/futu reachable；launchd pid 71304 running | curl |
| GET book | hung 0 / verified 0 / fossil 4；live_trading=false kill_switch=true | 与 Phase 1 终态一致 |
| POST `/api/paper/run` futu 2024-01-02–2024-01-12 | **409** `global_kill_switch_enabled`。未关 kill_switch，未重试。settings 仍 `commission_bps=1.0` `slippage_bps=5.0` | curl 06:25:27；GET `/api/settings` |
| GET `/zh/brief` | 200。导语含「行情截至 2026-08-17」「账户库存（含手工与化石，不是已挂观察）」；无「模拟盘权益报」 | curl + 浏览器 |

### 12.3 DH4 零代码边界（Phase 3）

```
rg fetch\( / apiPost / remote-hang  → src/frontend/app/desk-preview 零命中
imports 仅 react/lucide + preview-data + PaperWatch + css
```

| 页 | 验收 | 证据 |
|---|---|---|
| `/desk-preview` | 「预览数据 · 非真实账户」在。点顶栏假「挂上」只出 toast「预览态 · 挂上未接线：正式版这里打开挂上确认，必须绑候选 digest。」 | `docs/receipts/dh4-2026-08-18/desk-preview.a11y.md` |
| `/zh/hermes` 值班 | 磁带 SPY/QQQ/SOXX；已挂 0 · 候选 0；**无「挂上」按钮**（未点） | `hermes.a11y.md` |
| `/zh/hermes` 研究 | 无磁带；request outcome_unknown；四 canary 标化石 | 同上 |
| `/zh/hermes` 模拟 | 无磁带；已挂上 0；空 blotter | 同上 |
| `/zh/brief` | 新导语「账户库存…行情截至…」 | `brief.a11y.md` |
| `/zh/watch?symbol=QQQ` | futu 深链；QQQ 731.07 截至 2026-08-14；40 根 1d | `watch-qqq.a11y.md` |

### 12.4 本计划验收清单

- [x] DH0 打样单独提交 — 平台 `9dcc996` / HQA `a5ae716`
- [x] DH1 晨报/聊天/研究台诚实 — §9；HQA `9b3d7d1`
- [x] DH2a/b/c 主 checkout — §11；平台 `d807859`+`4c37f1b`；镜像已 ff
- [x] DH3 值班磁带 — §10；平台 `32b8154`
- [x] 周二作业终态收据（失败如实）— §12.1；未 hang；verified 仍 0
- [x] DH2 镜像 ff + 后端 kickstart — §12.2；HEAD=`4c37f1b`
- [x] DH4 零代码边界 + 浏览器走查 — §12.3；未点真「挂上」
- [x] live_trading=false、kill_switch=true、trials 11 行、未推远端

未过 / 等主人：live `POST /api/paper/run` 在 kill_switch=true 下 409（未绕过）；mandate 未回收（仍 active 至 19:48Z）；没有 verified 候选可挂。

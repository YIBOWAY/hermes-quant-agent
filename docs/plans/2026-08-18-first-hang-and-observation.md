# 首挂与观察日

状态：**已被接班**（2026-08-19 起）。接班文件
[`2026-09-14-alpha-research-reset.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md)。
W1–W4 / O1–O4 已落地（§5 / §7 / §9 / §10）；§1 产品合同、§2 观察日/化石、§3 S 系列、§4 红线
原文搬进接班计划，不要按本文未完成方框续写。本文按前任 §0 接班了
[`2026-08-18-d34-first-voyage.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-d34-first-voyage.md)。
切片名 **W1–W4**、续跑 **O1–O4**。

产品名不变：个人量化助手。编排层 Hermes-quant-agent，领域后端 ai-quant-platform。

## 0. 主人授权（本任务书）

主人以 2026-08-18 任务书授权：

- 修 R1 缺口：成功 d34 周期必须在**宿主**侧把 `d34_experiment` trial 追加进
  `{platform-root}/data/trials/trials.jsonl`。容器内写盘会随容器消失。
- 用已存产物把 `job-2275084d` 的 trial 补录进**镜像**台账
  （`source=job-2275084d`，`metadata.backfilled=true`）。记录已发生的实验，不是造数。
- **revoke** `mandate-5eeaad5c`（任务已完成，清槽；不是续期）。不开新 mandate，不派新研究。
- 只读审计 `artifact-a604ad9ad2792c32`。本计划**不挂它**。
- 修晨报 `hung>0` 措辞：不得把全账户权益称「已挂观察权益」。
- **明文挂上**仅此一条：`artifact-d489583fb04bdc04`
  （factor `d34_a729eaa08c87d0e9a03b5e16`，宇宙 SPY/QQQ/NVDA/AAPL），绑其
  `source_digest`。走正式 `POST /api/assistant/remote/hang`。闸拒绝就如实收场，
  不调参不重试。
- 挂上成功后按前任 §5「每日观察驱动」两步走，安装并 `launchctl load`
  `com.aiquant.d34-paper-cycle`。不手动触发今晚周期。

不推远端。不改 DSR 0.95 / 去重 0.7 / 1bp+5bp。trials append-only。
一片一次，先失败测试。镜像只 fetch/ff。收据禁止打印 token 明文。

开工事实（2026-08-18）：平台主 checkout 与镜像均在 `575f7f1`；
live book = hung 0 / verified 2 / fossil 4；镜像 `data/trials/` 不存在；
Hermes 代理 `127.0.0.1:8645` 已通。

## 1. 产品合同（原文继承）

本机、单用户、模拟盘。每天只做五件事：**盯盘、复现、回测、已挂上的策略每天跑、看效果**。
`live_trading_enabled=false`。LLM 只做研究与摘要，交易决策全部走确定性代码。
双引擎通过 ≠ 挂上；挂上必须绑候选 digest；模型说做过必须有**无正文收据**。
公开 composer / `chat_write_ready` 保持关。手工 Scene-B 与任何 live 资格仍走 Gate 1/2/3。

**别做清单：** 多空辩论交易员、第三条研究车道、为完成任何步去造观察日/造数据、
LLM 碰订单路径、把视觉大改当完成条件。正式页不许 mock 已挂仓。`/desk-preview`
假 blotter 只许标预览。

## 2. 观察日 / 化石（原文继承；本计划 W3/W4 执行挂上与两步走）

- **观察日：** 前任写 live `hung_count=0`。等主人明文挂上一条绑 digest 的候选后，
  按前任 §5「每日观察驱动」两步走：先书面核对 mandate=revoked、worker=false，再
  `launchctl load` `com.aiquant.d34-paper-cycle`（模板已就绪、默认不加载）。
  实测 LaunchAgents **未 load** 该模板。禁止把 `QS_D34_WORKER_ENABLED=true`
  当观察开关。
- **化石：** live 4 个 `not_book_bound` 仓、隔离夹具/种子仓，只读可见，不计官方账。

前任 §5 两步走原文（本计划 W4 按此执行）：

1. 先书面核对 mandate 仍是 revoked、`QS_D34_WORKER_ENABLED` 仍是 false
   （研究厂不随观察一起醒）；
2. `launchctl load -w ~/Library/LaunchAgents/com.aiquant.d34-paper-cycle.plist`
   开始观察日；停止观察用 `unload -w`，与研究厂无关。

**禁止**把 `QS_D34_WORKER_ENABLED=true` 当观察开关——worker-once 本体是旧研究厂
（会排队研究作业、激活 canary），mandate 若再被激活会整套醒来。paper-cycle 命令
不碰 mandate/job/registry/docker/LLM（有测试锁死）。

## 3. 减法（S 系列：主人逐项明文授权才动）

`/quant-goal` 与本文切片均禁止自动施工 S 系列。

| 项 | 内容 | 前置条件 |
|---|---|---|
| S1 | 隔离预览栈（:3002/:8876/quantplatform_coo）语义并回 live，结束三栈并存 | 主人明文「并栈」；`coo-unify` 先行合流 Phase B。S1 侦察：现在 merge 会冲掉统计闸 |
| S2 | 权威层减法：mandate/version CAS、人闸收缩到「涉及真实资金路径」的最小集合，纸面研究全走收据+digest+audit | 主人明文「砍权威层」，逐闸点名 |
| S3 | LaunchAgent 收敛：值班 cron 一组 + 观察 agent 一个 + 平台服务，其余退役 | 主人明文「收敛 agent」 |

保留三条底线：**收据真实性、digest 绑定、实盘常关**。

## 4. 红线

前任 / Phase B / DH / recovery / first-voyage 红线全部有效。另：

- `live_trading_enabled=false`。不推远端。不改 DSR 0.95 / 去重 0.7 / 1bp+5bp。
- Trials 台账 append-only，不许删改历史 trial 来「洗白」一个候选。
- 不开新 mandate，不派新研究。不续旧 mandate。
- 除 `artifact-d489583fb04bdc04` 外不挂任何东西。闸拒绝如实收场，不调参不重试。
- 一片一次，先失败测试。同一步两次失败 → 停。单步卡 40 分钟 → 停。
- 镜像只 fetch/ff，不许 edit/commit/rebase/push。
- 收据禁止打印 token 明文，只记长度与 sha256 前 8 位。
- 8/15–8/18 已印刷晨报归档逐位不动。
- 不得为让任何指标「看起来过」而调宽阈值。
- **不许 kickstart / 手搓真实观察周期。** `--as-of` 只许配 `--dry-run`。排程改 plist 后只 `unload`/`load`，不立刻跑。

## 5. 施工切片

施工地点：主 checkout 或 `${HOME}/programs/.worktrees/` 下有名字的 worktree。
部署镜像只 fetch/ff。每片：失败测试 → 实现 → pytest 绿 + 无正文收据 → 本地提交不推。

| 片 | 内容 | 完成的样子 |
|---|---|---|
| W1 | **已完成** | 成功周期宿主台账多一行且 trial_id 幂等；`job-2275084d` 已补录镜像台账；`mandate-5eeaad5c` revoked；镜像 ff + kickstart 后 book 当时 hung 0 / verified 2 |
| W2 | **已完成** | 审计报告入 §9.2；hung>0 导语报 sleeve 观察口径，账户库存单独标注；8/15–8/17 归档 sha256 逐位相同 |
| W3 | **已完成** | `POST /api/assistant/remote/hang` 成功；book hung=1；`private-identifier-001` 绑 digest；`cross_sectional_top_n` / top_n=1 |
| W4 | **已完成** | 全部 mandate revoked；worker/factor-automation/auto-land=false；`com.aiquant.d34-paper-cycle` 已 load；未手搓今晚周期 |

## 6. 每做完一片

neat-freak 只改本文 + `docs/README.md`，不往历史计划追加「现已上线」。

## 7. 观察就绪（O1–O4，2026-08-19 续跑授权）

2026-08-18 22:25 首夜因关机缺席（§9.6），不补跑。本表在 W1–W4 之后施工。
不许手搓真实观察周期。O2 仅在 O1 全绿后做。若 O1 未能在当天 06:00 +08 前全绿，06:15 槽留到明天。

| 片 | 内容 | 完成的样子 |
|---|---|---|
| O1 | **已完成** | `--dry-run` 零写盘；`--as-of` 单独拒绝；三次 as-of 可解释；launchd cwd 已钉在镜像 root |
| O2 | **已完成** | plist 06:15 周二–周六 + 22:25 周一–周六；unload/load，未 kickstart；O1 于 04:42 全绿，今日 06:15 已启用 |
| O3 | **已完成** | 2026-08-18 缺席；未到期夜 pending；值班/ops digest 显示「昨日观察：缺席（未运行）」 |
| O4 | **已完成** | 0 观察日空态；账户库存/化石不进 sleeve 曲线 |

## 10. O 系列收据

### 10.1 O1 干跑 + 注入时钟（2026-08-19 04:42 代码绿；05:09 从 `/tmp` 复跑）

`--as-of` 单独出现拒绝（exit 2，`as_of_requires_dry_run`）。三次干跑用镜像
`scripts/run_d34_paper_cycle.sh`，cwd=`/tmp`（模拟 launchd），账本
`data/api_runs` digest 前后相同：

```
9ddf4229552f07053aa25fbe13f0c2d1294fc7d6d2b329c496d533fecbbeb84e files=50
```

| as-of | 信号窗 | 成交窗 | target_date | 这笔执行何时处理 |
|---|---|---|---|---|
| 2026-08-19T06:15+08 | 开 | 关 | 2026-08-19 | 同日 ≥21:35，排程 22:25 |
| 2026-08-19T22:25+08 | 开 | 开 | 2026-08-19 | 当次成交窗；干跑无已存 pending，observation=none |
| 2026-08-22T22:25+08 周六 | 开 | 关 | **2026-08-24 周一** | 周一 22:25 槽（成交窗已开） |

已挂 `private-identifier-001` hung_eligible；预期信号的私人标的、金额、数量与价格未公开；
estimated_cost 5.94（1bp+5bp）；`would_write=false`。

干跑暴露：launchd 不设 WorkingDirectory 时旧脚本不 `cd` 镜像 root，会看到 0 条 sleeve。
已修 `scripts/run_d34_paper_cycle.sh`（`caa9930`）。未手搓真实周期。

平台：`5734b33` … `75a1fb4` 干跑时钟；`caa9930` cwd。

### 10.2 O2 排程（2026-08-19 04:46 +08）

O1 04:42 赶在 06:00 前全绿，**今日 06:15 槽已启用**。未 kickstart。

```
# 04:46:16 unload -w → 写双槽 → load -w
# 初装 SCRIPT_ROOT 误写成仓库根（缺 /scripts），04:46:33 立刻重装，runs 仍 0
plutil：Hour 6 ×5（Weekday 2–6）+ Hour 22 ×6（Weekday 1–6）；无周一 06:15，无周日
launchctl print：11 个 calendar descriptor，与上表一致
state=not running  runs=0  last exit=(never exited)
program=镜像 scripts/run_d34_paper_cycle.sh
```

平台 `6cc3493`。周六信号的周一成交靠周一 22:25；周六 22:25 保留（干跑未证明它造同日搁单）。

### 10.3 O3 缺席（2026-08-19 04:59–05:00 +08）

```
GET /api/paper/strategy-sleeves/observation-calendar
# yesterday date=2026-08-18 status=absent
# label_zh=昨日观察：缺席（未运行）
# counts_as_observation_day=false is_no_signal=false reason=null
# expected=["2026-08-18"] pending 含 2026-08-19  observation_day_count=0

curl …/observation-calendar | python -m hqa.ops_digest_cli yesterday
# ok true kind=observation_absence counts_as_observation_day false
```

值班 `/zh/hermes` 显示「昨日观察：缺席（未运行）」；研究 tab 无此句。
平台 `6bcaa6c`，HQA `450d10c`。前端 next build 首次成功 `BUILD_ID=9BolidcHa8lhixExKJCv9`，再 kickstart 前端。

### 10.4 O4 看效果骨架（2026-08-19 05:04–05:05 +08）

```
GET /api/paper/strategy-sleeves/hung-effect
# hung_count=1 observation_day_count=0 empty=true
# empty_label_zh=已挂 1 条 · 观察日 0 · 等第一个观察夜
# sleeve_return_pct/spy/turnover/cost_drag=null series=[]
```

模拟 tab 显示该空态，无曲线、无 0%。研究 tab 无「已挂效果」。
账户库存 / 化石不能充当 sleeve 表现（测试钉住）。平台 `b6da9f9`。
前端 next build 首次成功 `BUILD_ID=_vr-7IFd0rRtbE0Efyvtq`，再 kickstart 前端。
未 kickstart paper-cycle。

镜像 HEAD `caa9930`。paper-cycle `runs=0` / never exited。`live_trading_enabled=false`。

## 9. 收据

### 9.1 W1（2026-08-18 15:17–15:30 +08）

宿主落账：`persist_host_d34_experiment_trial` 在成功双引擎周期后往
`{platform-root}/data/trials/trials.jsonl` 追加一行 `d34_experiment`。
容器内写盘仍可能发生，但不再是唯一落账路径。

```
./.venv/bin/python -m pytest tests/test_d34_cycle_worker.py::test_successful_cycle_appends_one_host_trial_and_dedupes_trial_id \
  tests/test_d34_cycle_worker.py::test_cycle_stops_at_verified_candidate_unless_owner_said_hang \
  tests/test_d34_cycle_worker.py::test_cycle_recovers_registry_to_canary_after_terminal_crash_without_rerunning_research
# 先红 ImportError persist_host_d34_experiment_trial
# 后绿 ... [100%]
```

补录（数字来自已存 platform-replay `receipt.json`，未新跑研究）：

```
before 0 after 1 added 1
trial_id 0f4c4e0bd86b8a34580de62e
kind d34_experiment n_periods 750
sharpe 0.06631057452898607 sharpe_annual 1.0526477369850669
source job-2275084d
metadata backfilled=true factor_id=d34_a729eaa08c87d0e9a03b5e16
         full_job_id=job-private-identifier-026
         replay_receipt_digest=b0afd97e82f307b0bbe32674929e1d25d59b2170aad2836a2dffb5bbbb940139
window 2023-08-21 2026-08-17
after_dedupe 1
```

revoke `mandate-private-identifier-025` v2→v3（清槽，不是续期）。
active_after=None。另三笔本就 revoked：`17b14cae` v3、`df10922e` v4、`51e37fae` v7。

```
git -C $P commit cb4afa8 Persist successful D-34 cycle trials on the host ledger.
git -C $M fetch source && git -C $M merge --ff-only source/main
# 575f7f1..cb4afa8 Fast-forward
launchctl kickstart -k gui/501/com.aiquant.backend   # 15:30:45 +08
# t+2s :8765 /api/health 200 live=false db=true
# book hung 0 verified 2 fossil 4
# 未挂；镜像 trials.jsonl 仍 1 行；未推远端
```

### 9.2 W2 旧候选只读审计（不动账）

对象：`artifact-a604ad9ad2792c32`（book 上的 candidate_id = 源码 digest 前 16 位）。

| 项 | 事实 |
|---|---|
| 来源作业 | `job-private-identifier-028`（mtime 2026-08-13 06:01–06:03 +08） |
| mandate | `mandate-private-identifier-029`（H2 旧厂 [私有金额省略]，现 revoked v7） |
| 宇宙 | SPY / QQQ / IWM / DIA |
| 目标 | Discover and falsify one daily cross-sectional factor for a low-allocation paper canary |
| 因子 | `d34_4eb6fc0baf6a51693334004f`，表达式 `1-$close/Ref($close,10)`，题为 10d cross-sectional mean-reversion canary |
| 实验 | 9 次、7 成功，选中 `iteration-03-experiment-01` |
| 源码 digest | `a604ad9ad2792c3265508943bf0d9fc2cf02295eb5fd4107bbc3371fb6db5c47` |
| 双引擎收据 | Qlib `qlib_receipt.json` digest `193072acf247ca6c2b1085829e7ad3cafd7d2b6ab8f9b163541ee292cb0030a6`（sharpe 1.2190 / n=752 / ret 22.74% / dd -21.41%）；Platform replay `replay-23e03562530aab0f388ce846f8265e83/receipt.json` digest `215d0be8e54fabef012a4a934ccf06bf4078f09322caa04441866768ca96c387`（sharpe 1.2202 / n=752 / ret 87.15% / turnover 590.48）；comparison digest `00476d05bae8639cb30e71db348f5df8656d6f4e4aff727f0a396cc192501c5a` accepted=true，artifact `artifact-00476d05bae8639cb30e71db348f5df8` |
| 周期终态 | `phase=canary_active`（当时 `hang_if_pass=true` 自动落地 canary，后标化石 `not_book_bound`；GET book 修好后才以已验证候选浮出） |
| 当时 DSR 家族 | 宿主 live `data/trials/` 当时不存在。checkout 台账里同宇宙 7 行是 `job-12345678` 夹具且 `n_periods=3`，低于 DSR 家族门槛 20，不进族。现账 DSR `passed=true` value=0.98308 / n_trials=1 / n_periods=752 / min=0.95。本计划**不挂它**。 |

处置（保留 / 重过闸 / 转化石）等主人看完本段另说。

### 9.3 W2 hung>0 晨报措辞（2026-08-18 15:35–15:39 +08）

失败测试先行：`test_lede_uses_hung_copy_when_official_book_has_a_sleeve` 与
`briefLede.test.ts` 先红（仍把 `[私有金额省略]` 写成「已挂观察权益报」）。

后绿：hung>0 导语改为「已挂观察 N 条，sleeve 市值 …（当日观察 …）；账户库存…报 {equity}」。
8/15–8/17 已印刷归档 sha256 部署前后逐位相同；8/18 尚无印刷件。

```
./.venv/bin/python -m pytest tests/test_brief_auto_archive.py
# ............ [100%]
cd src/frontend && node_modules/.bin/vitest run lib/briefLede.test.ts lib/briefRouteContract.test.ts
# 11 passed
git commit a10439c Keep hung brief ledes on sleeve marks, not full-account equity.
git -C $M merge --ff-only source/main   # cb4afa8..a10439c
launchctl kickstart -k gui/501/com.aiquant.backend
# book hung 0 verified 2 fossil 4
# brf_20260815_md0m6i e75a074e5d51c3625b85e230c532aef94ea4e286e7a122bf9f0cecb679fa7e33 match
# brf_20260816_9d3clr f9b4bbd71940ce0db33b00cd0d9936a7facfcfbacff0a948b1fe47c7bc6927cf match
# brf_20260817_irzwdi 2e926b9aef2a72a252df11d4a5e90e00fdc6ac013efed198575e5e6e7d6c0c3b match
# next build 15:41:09 compiled OK（脚本误用 zsh 只读 status 变量退出 1，资产已生成）
# BUILD_ID=HrZtYeVHbbTNh7C50GRv5
# launchctl kickstart -k gui/501/com.aiquant.frontend   # 15:42:18
# /zh/brief 200：已挂观察权益报=false 账户库存=true（当时 hung 仍 0）
```

### 9.4 W3 挂上（2026-08-18 15:42:47 +08）

2× 成本预核（阈值未改）：ann_ret 0.3697 / drag_1x 0.1077 / net_2x 0.1544 passed。
DSR 复核 live 台账：value=0.9654387770977976 / n_trials=1 / min=0.95 passed。
无其他已挂仓，max_hung_correlation=null。

```
curl -X POST http://127.0.0.1:8765/api/assistant/remote/hang \
  -H 'content-type: application/json' \
  -d '{"candidate_id":"artifact-d489583fb04bdc04"}'
# contract=hqa.assistant_remote_hang/v1 status=hung already_hung=false
# sleeve_id=private-identifier-001
# source_digest=d489583fb04bdc04a4d4cc6b6b574e4ef4f2e2da26ab71c32b91069f34f2d685
# factor_id=d34_a729eaa08c87d0e9a03b5e16
# live_trading_enabled=false
# book hung 1 / verified 1 / fossil 4
# strategy_id=cross_sectional_top_n top_n=1（来自候选；挂响应模型未回这两个字段，以 sleeve 配置为准）
# sleeve cash=[私有金额省略] allocated running automation_managed paper_only
```

除这一条外未挂任何东西。旧候选仍 verified。

挂后刷新前端再读 `/zh/brief`：
`今晨，已挂观察 1 条，sleeve 市值 [私有金额省略]（当日观察 尚未入账）；账户库存……报 [私有金额省略]`。
无「已挂观察权益报」。

### 9.5 W4 观察日启动（2026-08-18 15:44–15:45 +08）

书面核对：

```
QS_LIVE_TRADING_ENABLED=false
QS_FACTOR_AUTOMATION_MODE=false
QS_FACTOR_AUTOMATION_AUTO_LAND=false
QS_D34_WORKER_ENABLED=false
mandates listed 4 active 0
mandate-5eeaad5c … revoked v3
mandate-17b14cae … revoked v3
mandate-df10922e … revoked v4
mandate-51e37fae … revoked v7
get_active None
```

```
# 模板 scripts/com.aiquant.d34-paper-cycle.plist
# SCRIPT_ROOT/LOG_ROOT 换成镜像路径后 load
launchctl load -w ~/Library/LaunchAgents/com.aiquant.d34-paper-cycle.plist
# 15:45:48 +08
launchctl print gui/501/com.aiquant.d34-paper-cycle
# state=not running  runs=0  last exit=(never exited)
# Program=镜像 scripts/run_d34_paper_cycle.sh
# StartCalendarInterval 周二至周六 22:25
# 未 kickstart / 未手动跑今晚周期
```

观察日从今晚 22:25 开始积累。晨报「已挂观察」口径明早对照验证（列进收据，允许待验）。

### 9.6 观察日首夜核查（2026-08-19 04:00–04:30 +08，独立复核）

**2026-08-18（周二）22:25 的首个观察日没有跑：机器当时关机。**

```
launchctl print gui/501/com.aiquant.d34-paper-cycle
# state = not running / runs = 0 / last exit code = (never exited)
# d34-paper-cycle.launchd.out.log 0 字节
pmset -g log | tail -1
# Total Sleep/Wakes since boot at 2026-08-19 03:44:43 +0800 : 0   ← 本机 03:44 才开机
```

- 根因是环境不是代码：launchd 对**关机期间**错过的 `StartCalendarInterval` 任务不补跑
  （睡眠错过会补，关机不补）。plist 排程本身正确（周二至周六 22:25，已核 plutil）。
- **处置：不手搓补跑**（观察日只由日历触发；缺席如实记录）。paper-cycle 保持已 load。
  下一次自然触发 **2026-08-20（周三）22:25，前提是机器在线**。
- 同夜顺带验证：`hqa-options-collect` 在开机后 03:46 补跑并**写入镜像**
  `data/options_universe/`（vix_history.csv mtime 2026-08-19 03:46）——
  recovery 计划 D4 的首夜验证通过，live 期权雷达数据线恢复。
- 复核账本未漂移：book 仍 hung 1 / verified 1 / fossil 4；`private-identifier-001`
  status=running；镜像 trials.jsonl 仍 1 行（`job-2275084d` 补录行）。

等主人的两件事不变：旧候选 `artifact-a604ad9ad2792c32` 处置（§9.2）；
首个观察日改为 2026-08-20 早晨对照晨报验证。若主人希望观察日不再依赖手动保持开机，
可另行授权 `pmset repeat wakeorpoweron`（系统级设置，需要 sudo，本计划未执行）。

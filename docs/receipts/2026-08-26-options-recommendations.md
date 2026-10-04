# 2026-08-26 期权推荐现役收据

状态：**READY_FOR_REVIEW，不是 SEALED/PASS；本地代码与隔离真实 Futu 行为已验证，
改时后的首次 22:00 自然触发尚未发生。** 本收据不授权下单、模拟成交、实盘、研究、
挂仓、migration 或 push。

## 1. 绑定身份

| 对象 | 2026-08-26 文档检查点 |
|---|---|
| HQA 本次文档同步前的 evidence commit | `4cf5645ce53717519ea4b656ac062b9eb80d9d85` |
| HQA 期权调度/消费产品锚点 | `15e9c4c` |
| Platform 物理 EV/除息代码锚点 | `a307b779befb368356678bf4bdecf9f135371d3b` |
| Platform 本次检查时 deployment mirror | `a307b77` |
| Platform OP1r 锚点 | `43321bb` |
| 自动任务 | Hermes `hqa-options-collect`，Asia/Shanghai `0 22 * * 1-6` |

evidence commit、产品代码锚点和可变的 current HEAD 是三种身份；当前 source/mirror
必须用 Git 现场重查。
运行服务和数据快照是可变状态，不由这些 commit 永久证明 ready。

## 2. `a307b77` 修正的现役模型

旧模型把整段 1σ expected move 乘 Delta 当作条件亏损，真实决赛合约被系统性高估
赔付；同时正式 daily task 没有生成 `dividend_events`，covered call 因缺除息真值被
结构性排除。`a307b77` 的现役合同是：

- 到期标的采用物理测度对数正态分布；`σ=min(IV, HV)`，只有 HV 缺失时才用 IV；
  `μ=rf+equity_risk_premium`，ERP 默认 `0.04` 且由 Platform settings 配置。
- 卖 put 的期望赔付为 `E[max(K-S_T, 0)]`；covered call 为
  `E[max(S_T-K, 0)]`，均使用闭式对数正态期望。
- `EV/股 = 外在价值 - 期望赔付`；硬门要求 `EV>0`；
  `recommendation_score = annualized_ev × liquidity_factor`。
  `excess_annualized_ev = annualized_ev-rf` 保留为诊断字段，不再作为硬门或排序键。
- daily task 在 Futu 扫描前用 yfinance 生成除息证据。数据源明确断言不分红时写
  `(ex_dividend_date=None, dividend_per_share=0.0)` 并放行；抓取失败或缺真值仍排除。
- BRK.B 的 Futu 合约 underlying 去点匹配已修；正式 34 标的名单未改。

代码锚点：

- [`seller_score.py`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/options/seller_score.py)
  — 物理期望赔付、EV 硬门与排序。
- [`daily_task.py`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/options/daily_task.py)
  — `universe → earnings → dividends → VIX → scan`。
- [`data_refresh.py`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/options/data_refresh.py)
  与 [`dividend_events.py`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/options/dividend_events.py)
  — yfinance 除息证据。
- [`iv_history.py`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/options/iv_history.py)
  — BRK.B/BRKB 合约身份和同 session 单调保护。

## 3. 隔离真实 Futu 验证

隔离输出根为 `/private/tmp/options-verify`，目标美股 session 为 `2026-08-25`。
`daily_task_status.json` 记录整项任务为
`2026-08-26T05:19:36.213234Z → 2026-08-26T05:50:27.646893Z`；meta 中雷达扫描
窗口为 `2026-08-26T05:23:19Z → 2026-08-26T05:50:27Z`：

```text
provider=futu
status=available
expected_universe_size=34
scanned_tickers=34
failed_tickers=0
candidate_count=20
data_line_count=20
as_of=2026-08-25T13:30:00Z
equity_risk_premium=0.04
```

Top20 中同时存在 sell put 与 covered call；这证明新 EV/除息/BRK.B 代码能在独立的
正式形输入上完成 34/34 扫描，不证明每个交易日都必有推荐。

| 文件 | SHA-256 |
|---|---|
| `/private/tmp/options-verify/2026-08-25.73fb7082584e4a5a89d9c394bb8c3546.jsonl` | `4b326321a0f83de180961d2669f27dedf9a9d3460061d49f9906bb4f8940d7a0` |
| `/private/tmp/options-verify/2026-08-25_meta.json` | `fff2c4fd0629ef72076d90f38bc666ad20c147a5beb81d262269d8e031113085` |
| `/private/tmp/options-verify/daily_task_status.json` | `e9ea83d50fe92d03a86f5db1fa39883e3a42638b137b349080a58803fc092499` |
| `/private/tmp/options-verify/dividends.csv` | `573f7da4bde7ee711edd77ef3b1db95733c681e8dbc55ff825db475f1de5847c` |
| `/private/tmp/options-verify/run.log` | `dd36249e2f3a8fa8b145ec3367615ed3f2176d1ac21f3cbaade5bd4feaf3d0a4` |

meta 内的 `data_sha256` 与上表 JSONL hash 相同；`wc -l` 为 `20`。

## 4. 正式 raw snapshot 与页面投影都不是隔离产物

2026-08-26 15:35 +08 的只读检查显示，正式输出根指向另一个同 session 手工复扫
generation `8561220db50540c282071570b819d326`。以下是 raw meta/task 字段，不是 API
最终投影：

```text
status=empty
scanned_tickers=1
failed_tickers=33
candidate_count=0
data_line_count=0
task_status=completed_with_warnings
trigger=manual
target_session=2026-08-25
```

同次 GET API 读取因该 2026-08-25 快照在 2026-08-26 已陈旧而返回：

```text
status=unavailable
is_stale=true
snapshot_age_days=1
candidates=0
shortfall_reasons.snapshot_stale=1
```

该轮发生在同一美股 session 再次扫描的 IV history 单调 fail-closed 边界；正式 meta
只保存 33 个 `ValueError` 类名，没有逐 ticker 完整错误文本，因此本收据不把它们继续
细分为某一个 ValueError 子因。不能用 `/private/tmp/options-verify` 覆盖正式目录，也不能
把隔离 Top20 写成页面当前结果。

| 正式文件 | SHA-256 |
|---|---|
| `data/_runtime/agent-v02-work/ai-quant-platform/data/options_scans/2026-08-25_meta.json` | `d4fec3462aa559081cce5f1517c930464d5106785bf6244459fadac7ca7a7110` |
| `data/_runtime/agent-v02-work/ai-quant-platform/data/options_scans/2026-08-25.8561220db50540c282071570b819d326.jsonl` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `data/_runtime/agent-v02-work/ai-quant-platform/data/options_scans/daily_task_status.json` | `92d33a51e26b53ea74b2265d95b998fe5877a8f7229bc6406ed9a20ca210329b` |

因此本片证明“代码可产出真实推荐”，尚未证明“页面当前有可用推荐”；raw meta 的
`empty` 也不能脱离 1/34 coverage 和 API `unavailable` 单独解释为完整有效的 0 条。

## 5. 22:00 边界

只读 `hermes cron list` 在 2026-08-26 15:35 +08 报告：

```text
Name:      hqa-options-collect
Schedule:  0 22 * * 1-6
Next run:  2026-08-26T22:00:00+08:00
Script:    hqa-options-collect.sh
Mode:      no-agent
```

调度已经改成 22:00，但检查时尚未到第一次改时后的自然触发；所以本收据不写“22:00
自然调度已通过”。页面手动任务与 cron wrapper 都进入 Platform daily-task，但手动成功
不能代替自然调度收据。

## 6. 未做与操作入口

2026-08-26 16:34 +08 从 HQA commit `de6816b` 的 tracked-clean 内容执行
`bash scripts/install.sh`，安装器明确输出两份 skill 与全部 wrapper/native helper 已安装。
安装后核对无 `__HQA_*` placeholder、无旧源码仓快照路径、无旧
`chat_write_ready stays OFF` 文案：

| Hermes 安装副本 | SHA-256 |
|---|---|
| `~/.hermes/skills/hqa-quant/SKILL.md` | `4dfa523a4c75cebbd2c88c197e141c1347c55b611e490f83df4efe3b0869837a` |
| `~/.hermes/skills/hqa-research-task/SKILL.md` | `6696fd67f5090c9a757575510c4001f35b904fddc165ca71167a59dfe8ca7a60` |

安装后的 `hqa-quant` metadata 路径精确指向 HQA 下 deployment mirror 的
`data/options_scans/<YYYY-MM-DD>_meta.json`，GET 字段写为 `len(candidates)`；full Futu
scan 仍只归页面/cron 所有。

- 没有编辑正式 snapshot、IV history 或 Hermes cron registry。
- 没有启动第二调度器；dormant `com.aiquant.options-collect` LaunchAgent 不得与 Hermes
  cron 重复 load。
- 没有 migration、research、hang、paper-cycle、模拟成交、live/public/release 开门或 push。
- 日常更新、202/409 状态与同 session 复扫边界见
  [`../runbooks/options-recommendations.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/options-recommendations.md)。
- Platform 产品/API 说明见
  [`${HOME}/programs/ai-quant-platform/docs/guides/options-recommendations.md`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/guides/options-recommendations.md)。

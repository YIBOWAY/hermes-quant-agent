# 期权推荐：自动更新、立即更新与只读排障

适用范围：本机 `/options-radar` 期权推荐页。它只读取真实行情并写推荐快照，不下单、
不创建模拟成交，也不改变策略仓。产品/API 细节见 Platform
[`options-recommendations.md`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/guides/options-recommendations.md)。

## 1. 谁拥有什么

| 边界 | 唯一所有者 | 现役事实 |
|---|---|---|
| 自动调度 | `com.aiquant.business.hqa-options-collect` LaunchAgent | Asia/Shanghai，周一至周六 22:00；09-21 已从 Hermes cron 迁移 |
| 扫描任务、锁、状态和快照 | Platform `options daily-task` | 固定真实 Futu、工作日 34 个策展标的 |
| 手动入口 | Platform `/options-radar` 页面 | “立即更新今日推荐”启动同一套后台 daily-task |
| 推荐读取 | Platform API/UI + HQA 只读消费者 | v3 generation JSONL + 原子 meta 指针 |

不要再注册第二个 22:00 scheduler。仓库里的
`scripts/install_options_collect_launchagent.sh` 和 `com.aiquant.options-collect` 是 dormant
备选安装面；当前 business LaunchAgent 已接管。旧 Hermes cron 保持
`migrated_to_platform_launchd` 暂停，不要重启旧 cron 或加载备选，否则会重复扫描。

## 2. 正常流程

### 自动更新

周一至周五 22:00，现役 business LaunchAgent 通过任务执行账运行已安装的
`~/.hermes/scripts/hqa-options-collect.sh`：

```text
existing curated_wheel.csv (34)
  → refresh earnings
  → refresh dividends
  → refresh VIX
  → Futu scan
  → generation JSONL
  → atomic YYYY-MM-DD_meta.json pointer
```

周六先跑相同的 34 标的正式快照，再把宽宇宙写入独立 `options_scans/wide`；宽宇宙
不是正式页面主快照。周日不运行。目标日期按最近可用的美国期权交易 session 解析，
不是简单使用北京时间日历日。

### 立即更新

在 `/options-radar` 点击“立即更新今日推荐”。页面调用
`POST /api/options/daily-scan/run`，正常立即返回 HTTP 202，后台继续运行；页面轮询
`GET /api/options/daily-scan/status` 并显示步骤与 `n/34` 进度。用户可以离开页面，
不需要保持浏览器请求悬挂。

如果已有扫描持有同一 flock，POST 返回 HTTP 409：

```json
{
  "detail": {
    "code": "options_scan_already_running",
    "message": "An options recommendation scan is already running."
  }
}
```

409 表示复用当前任务，不要连续点击、不要启动 CLI 旁路、不要创建第二个 scheduler。

## 3. 状态怎么读

| task status | 含义 | 操作 |
|---|---|---|
| `queued` | 已入后台，尚未进入第一步 | 等待页面轮询 |
| `running` | 正在刷新输入或扫描；看 `current_step`、`scanned_tickers/total_tickers` | 等待，不重复启动 |
| `completed` | 任务终态，全部标的完成；结果可为有推荐或真实 0 条 | 读取最新快照 |
| `completed_with_warnings` | 有部分 ticker 失败，成功部分仍写快照 | 展开失败标的与覆盖率 |
| `data_unavailable` | 没有足够真实 Futu/quote watermark 形成可用结果 | 检查 OpenD、输入刷新和错误字段 |
| `failed` | 某个日任务步骤失败，或旧 running 状态已无进程锁 | 记录 `failed_step/error`；若明确在 scan 前失败，修根因后可从页面重试；进入 scan 后按 §4 处理 |

raw meta 的 `status=available` 表示有持久化候选；`empty` 只表示该 generation 的
候选行数为 0，可能同时是 `completed_with_warnings` 的部分扫描。是否为完整、有效的
0 条，必须再看 task status、`scanned_tickers/failed_tickers` 和 GET API 投影；API 的
`unavailable` 表示该快照当前不能作为推荐。**有效 0 条不是系统故障，也不能强行凑数。**
IVR 不足 30 个正式 session 时是 `warming n/30`，不会阻断推荐；非法 IVR、陈旧报价、
缺财报/除息真值等仍 fail closed。

## 4. 已知边界：同一美股 session 不要反复重扫

IV history 对同一 session 做单调 upsert：较新的 ATM30 observation 可以替换较旧值，
较旧 observation 不回退已存值；相同 quote timestamp 却出现不同 IV 时以
`iv_history_observation_conflict` fail closed。2026-08-26 已观察到同一 `2026-08-25`
session 再扫时 33 个 ticker 记为 `ValueError`，raw meta 变成 1/34、0 候选；API
因快照陈旧把页面投影为 `unavailable`。独立
输出根的首次扫描则为 34/34、Top20。正式 meta 只保留异常类别、不保留每个 ticker
的完整消息，所以不要把 33 条逐一写成某个更具体的 ValueError 子因。

因此：

- 一次任务已经进入 scan、可能写过本 session 的 IV observation 后，不要为了“再试
  一次”连续点按钮；等下一个美国交易 session，除非正在做有独立输出根的明确诊断。
  若 `failed_step` 明确是 universe/earnings/dividends/VIX、尚未进入 scan，修复根因后
  可以从页面重试，代码没有额外的一日等待闸。
- 不要把 `/private/tmp` 的隔离成功文件复制进正式 `data/options_scans`。
- 不要删改 IV history、meta、generation JSONL 或 lock 来绕过保护。
- 浏览器刷新、日期切换和筛选只重读快照；它们不是再次启动扫描的替代动作。

隔离与正式产物的精确 hashes 见
[`../receipts/2026-08-26-options-recommendations.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-26-options-recommendations.md)。

## 5. 只读诊断命令

先看本机栈，不重启：

```bash
cd ${HOME}/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform
bash scripts/local_mac_stack.sh status
```

看 Hermes cron 的当前 schedule、last/next run（只读）：

```bash
~/.hermes/hermes-agent/.claude/worktrees/v2-integration/.venv/bin/hermes cron list
```

看后台任务状态和可见日期（只读）：

```bash
curl -fsS http://127.0.0.1:8765/api/options/daily-scan/status | jq .
curl -fsS http://127.0.0.1:8765/api/options/daily-scan/dates | jq .
```

看当前页面会读到的快照摘要（只读）：

```bash
curl -fsS 'http://127.0.0.1:8765/api/options/daily-scan?strategy=all&top=20' \
  | jq '{run_date,provider,as_of,status,universe_size,scanned_tickers,failed_tickers,candidate_count:(.candidates|length),shortfall_count,shortfall_reasons}'
```

核对 meta 指针与 generation，不修改文件：

```bash
cd ${HOME}/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform
jq '{contract_version,run_date,status,snapshot_generation,data_file,data_line_count,data_sha256,expected_universe_size,scanned_tickers,failed_tickers,candidate_count,as_of}' \
  data/options_scans/2026-08-25_meta.json
shasum -a 256 data/options_scans/2026-08-25_meta.json
```

把日期替换成 `/dates` 返回的目标日期。不要用 shell 重定向、编辑器或 `jq > file` 改写
这些产物。

## 6. 明确不要做

- 不手工编辑 Hermes cron registry；调度事实不一致时先报告 source/install/live 三层身份。
- 不 load dormant `com.aiquant.options-collect` 来“保险”。
- 不直接运行正式 `options daily-task` 与页面/cron 竞争同一个输出根。
- 不用 sample、legacy 单腿 IV 或隔离快照冒充正式推荐。
- 不因 0 条推荐而放宽 OI、价差、Delta、DTE、EV、财报或除息真值硬门。
- 不把推荐结论升级成模拟成交或实盘资格。

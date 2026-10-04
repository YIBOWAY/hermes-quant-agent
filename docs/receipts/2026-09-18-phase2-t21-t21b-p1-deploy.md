# T2.1 + T2.1b + T0.6 P1 合并部署收据

日期：2026-09-18 13:5x（部署窗：避开 21:00–23:30 与 06:15 槽，符合 A7 窗口纪律）。执行：Claude 主会话（workflow `wf_5ffbcefb-2e4` / `wf_1029aa79-792` / `wf_cce36dfb-758` / `wf_f2ccc4ea-650` / `wf_ee616271-a50` / `wf_d2a3c110-633` / `wf_a115755a-d65` 的核验产物为前置）。

## 一、部署内容（main 提交）

| 计划项 | main 提交 | 内容 |
|---|---|---|
| **T2.1** 评价层 | `c3e41638`（merge，分支 `feat/phase2-evaluation` 4 提交：`1bfef7af` / `2ee8cde0` / `3d9faacd` / `1000d820`） | `make_forward_returns` 改开盘口径（`open(t+1+h)/open(t+1)-1`，与 qlib `opens.shift(-2)/shift(-1)` 无缺口帧逐位一致）；NW-t（`max(h-1, plug-in)` 滞后下界）、Q5−Q1、换手、β 对冲、库内最大相关、sleeve 边际贡献、覆盖恒等式 R-cal-1..8；新增 `factors/scorecard.py` / `scorecard_service.py` |
| **T2.1b** 记分卡数据面 | `c83d03f2`（merge，分支 `feat/t21b-scorecard-surface` 2 提交：`4ad859b9` / `9341419e`） | `GET /api/factor-scorecards`（只读 latest.json，无运行=200+unavailable）、`POST .../refresh`（202 + mutation security + 模块锁 + 409）；`latest.json` 原子写 + 容错读（截断/非法 JSON/坏字节/非对象/字段类型错 全为 unavailable，不 500）；Research Evaluation 页内新页签（**主导航零改动**）+ 生成类型 |
| **T0.6 P1** 锁内 sleep | `b8393f01`（merge，分支 `feat/t06-lock-sleep` 2 提交：`b705e5b4` / `b6ba6ad8`） | 取价与 30s 退避整体移出账户/sleeve 跨进程锁（锁外 prepare + 锁内 commit）；account-free 结构闸前置于取价（终态码逐字保真、零取价零睡眠、不再误迁 MISSED_WINDOW）；`_prepared_digest` 覆盖 prices |

镜像：`Hermes/data/_runtime/agent-v02-work/ai-quant-platform`，`ee40595f → b8393f01`（`git fetch source && merge --ff-only`，fast-forward 干净）。

## 二、部署动作与验证实录

1. **镜像 ff**：`fetch source main` + `merge --ff-only` → `b8393f01`；工作树仅剩两处运行期数据改动（`data/options_universe/*.csv`，运行期写入，非本批）。
2. **后端重启**：`launchctl kickstart -k gui/$UID/com.aiquant.backend`（新 PID 83233）。
   - `GET /api/safety/effective` → **200**；响应内 `kill_switch=true`、`live_trading_enabled=false`（红线原样）。
   - `GET /api/factor-scorecards` → **200** `{"status":"unavailable","reason":"no_scorecard_run",...}`（新路由生效、无运行时不 500）。
   - 部署件核对：镜像内 `paper_strategy_execution_service.py` 含 `_validate_structural_context`（2 处）、`scorecard_service.py` 含原子写与 `latest_scorecard_unreadable`、`api/routes/factor_scorecards.py` 存在。
3. **前端重建+重启**：镜像内 `npm run build`（exit 0，加载 `data/_runtime/agent-v0.2-frontend.env`；`NEXT_PUBLIC_QUANT_API_BASE_URL` 构建期内联）→ `kickstart -k com.aiquant.frontend`（新 PID 83718）。
   - `GET /` → 307 → `/en/hermes` 200；`GET /en/research-evaluation` → **200**，页面含 **"Factor scorecard"** 页签。
4. **未跑**：未运行任何模拟盘周期、未回放迁移、未改任何账本；未 push 远端。

## 三、随部署登记的待办（重要）

1. **定义仓指纹重冻结（主人路径）**：P1 改动 `execution/paper_strategy_execution_service.py`（`_COMMON_SOURCES` 成员），已记录指纹的冻结定义在校验时会 fail-closed（`strategy_algorithm_source_mismatch`）——这是设计行为。定义仓 `private-identifier-017` 自 T0.1/T0.4 起即处 fail-closed，**边际影响为零**；恢复仍走既有主人路径（`verify-from-registered` → `/library` 重新启用）。是否在 T2.3 把"观察层改动"与"算法改动"分级，仍是 T2.3 评审议题。
2. **记分卡首跑**：`POST /api/factor-scorecards/refresh` 尚未触发（本批只部署，不跑生产任务）；首个运行会在 `data/factor_scorecards/` 落盘并写 `factor_scorecard` skipped 墓碑（不进 DSR 族）。
3. **T2.2/T2.4 未部署**：T2.2 在独立 worktree 开发中；其若改 `backtest/metrics.py`（同为 `_COMMON_SOURCES`）将再翻一次指纹，部署前置同第 1 条。
4. 核验遗留的低危项（已记录、未阻塞）：`kill_switch=true` 且计划无可执行订单时，新路径报 `no_executable_orders` 而非旧码 `account_frozen`（P1 拆分基线即如此，非本次引入）；Phase P 结构闸为锁外陈旧读（窗口内 sleeve 状态变更时可能以陈旧状态对应结构码 block，零错成交）。

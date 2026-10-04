# Futu 数据额度与取数运维

日期：2026-09-16。适用范围：历史 K 线额度探针、Phase 1 小样本取数（alpha-reset 计划 T1.1–T1.3）。

## 额度语义（实测）

- 历史 K 线额度按账户池 + 滚动释放：2026-09-16 实测 used+remain=300（09-11 审计快照为 1000，该快照取值顺序当时未验证）。池子从 1000 变 300 的最自洽解释是账户行情权限等级变化；滚动释放已实测（同日 09:45→10:55，used 163→158，remain 137→142）。
- 重取同批股票不重复计额度（detail 按 code 去重，detail_count=used）。
- 台账：`data/futu_quota_ledger.jsonl`（源码仓 data/，gitignore 覆盖），每行含 as_of/used/remain/detail_count/detail_summary（前 20 条）。
- 每日记录：launchd `com.aiquant.futu-quota-probe`，每天 16:47 本机时间跑 `--record --check-floor 120`；低于 floor 时 exit 2 并在 err 日志留 WARNING。安装：`bash scripts/install_futu_quota_probe_launchagent.sh`（从部署镜像执行）。
- 额度使用需分批并记录；取数前先跑 `scripts/check_futu_history_quota.py` 查当前余量。

## 沙盒约束（实测）

futu SDK 在 import 时写 `~/.com.futunn.FutuOpenD/Log/`，沙盒内必败。**一切真机额度/取数动作必须脱沙盒执行**（launchd、非沙盒 shell）。测试通过 monkeypatch SDK 层规避。

## T1.2 取数接线约束（复核实测）

- 逐标的隔离只有直接调 `FutuMarketDataProvider.fetch_ohlcv(..., strict=False)` 可达；规范读取路径 `read_historical_prices` 无 strict 且强制集合相等校验，不走它。
- `frame.attrs["failed_symbols"]` 在 `pd.concat` 时静默丢失（pandas 2.3.3 实测）：取数后必须立即读 attrs 落盘，不依赖跨帧合并。
- strict=False 下 invalid_symbol（名单拼错）不抛异常、只进 attrs：取数脚本必须把 attrs 落盘并检查失败表，不能只数行数。
- 全失败抛 `all_symbols_failed`（判定条件为失败数==请求数，见 futu.py）。

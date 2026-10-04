# 2026-08-28 真实浏览器工作流收据

> 状态：**目标浏览器路径已执行、发现的问题已修复并部署；整体仍为
> READY_FOR_REVIEW，不是 SEALED/PASS。** 本收据绑定 2026-08-28 的浏览器、API、
> Git 与运行态快照，不是永久状态页。

## 真实浏览器结果

- Hermes managed Session `private-identifier-032` 从页面
  “新对话”创建并显示“新对话已就绪”。账户问题的 lifecycle 实际经过排队、实时连接、
  生成回复、本机工具完成和成功终态；活动行在终态收起，应用来源 console error/warn 为 0。
- 第一次 provider 回答暴露了真实错误：虽然选择了 Platform `default` 和 USD，工具仍从
  source checkout 的 file account 读出 `cash=[私有金额省略] / reconciliation=not_applicable`。
  installed wrapper 修复后，同一已确认问题再次回答：`base_currency=USD`、
  `initial_cash=[私有金额省略]`、`cash=[私有金额省略]`，与 canonical loopback snapshot
  逐值一致，且明确未查 Longbridge、未启动研究、候选、扫描或交易。
- `/library` 真实显示 a604 为“仅供研究复核；计入交易成本后不适合模拟运行”，无启用按钮；
  remote book 前后均为 verified `1`、hung `1`、request `1`、candidate records `2`。
- `/paper-trading` 创建 AAPL 买入 1 股、限价 0.01 美元的待处理模拟单
  `paper-order-7376429074cc`，0 成交；随后从行内“取消”精确取消。终态为账户冻结、
  `reserved_cash=0`、pending orders `0`、positions `7`、reconciliation=`in_sync`，
  私人现金数额未公开；前后保持一致。
- 历史 blocked execution `strategy-exec-3ccd75b6229d` 仍按 2026-08-26 可查询，但
  2026-08-28 `ops-status` 显示 blocked `0` / “暂无到期的本地执行工作”，没有重跑
  paper-cycle 或改写历史终态。
- 页面启动的第一轮 2026-08-27 期权快照耗时 16m33s，4/34 成功、30 失败、候选 20；
  修复部署后的第二轮耗时 24m32s，30/34 成功、4 个 Futu 数据源失败、候选 20，
  finished_at=`2026-08-28T03:39:08.188966+00:00`。前置财报/除息由约 12 分钟降为
  约 2m18s；页面耗时逐秒增加，终态显示“部分完成”、30/34、失败 4 和 20 条结果。
- `/settings` 与全站安全条实际显示 `live_trading_enabled=false`、`kill_switch=true`、
  `paper_trading=true`、loopback bind；页面没有 live 开关。没有手工 kickstart 或运行
  `paper-cycle`。

## 根因与最小修复

- Platform `9d0efee`：workspace 同源 GET/POST 固定 30 秒 deadline；POST 超时映射
  `outcome_unknown` 且保留同一 `client_action_id`；账户冻结即时采用服务端返回值；
  pending toast 不泄露英文内部原因；当前用户术语统一为“启用模拟运行”；期权耗时本地计时；
  当日 `blocked_count` 按请求 target date；稀疏财报按 ticker 合并；财报/除息 yfinance
  最多 6 并发并确定性排序。
- Platform `b0615fd`：清除 Hermes welcome 中最后一处“已挂策略”旧词。
- HQA `d51e376`：`hqa-quant-readonly.sh paper account-show --account default --format json`
  直接 GET canonical `http://127.0.0.1:8765/api/paper/account/snapshot`；其他 account/参数
  fail closed，不再落到 source file account。`bash scripts/install.sh` 已发布该 wrapper。
- Platform 文档锚点 `4b7e4e3`；HQA 当前文档提交在本收据之后。

## 验证

- Platform Python 受影响集合：`118 passed`；Frontend：`7 files / 98 passed`；
  Options 浏览器用例：`2 passed`；TypeScript、目标 ESLint、Ruff check、diff-check 通过。
- HQA `tests/test_install.py`：`114 passed`；wrapper 的红灯原文是
  `ARGV|paper|account-show|--account|default|--format|json`，修复后 installed wrapper
  原文为 `cash=[私有金额省略] / reconciliation=in_sync`。
- source 与 deployment production build 均为 `Generating static pages (25/25)`；
  独立 correctness review=`APPROVED`，UI/a11y review=`PASS_FOR_SOURCE_REVIEW`。
- 全仓 `.venv/bin/ruff format --check .` 仍为
  `328 files would be reformatted, 399 files already formatted`；本收据不声称全量 format 通过。

## 边界与保留状态

- 未创建 research job、候选、策略仓或模拟 fill；未触发 paper-cycle、migration、实盘或 push。
- a604 仍因 `cost_sensitivity_failed` 不可启用；不能为演示伪造 eligible candidate。
- HQA `.understand-anything/` 保留。deployment mirror 的 `sp500_nasdaq100.csv` 原 dirty
  未被扫描改写；`earnings_calendar.csv` 在用户授权扫描中按 ticker 合并到 519 条，
  其余旧宽表行保留。
- Browser 插件升级曾中断控制通道；重启应用后扩展、native manifest 与真实 Chrome
  标签页恢复。该事件不改变产品运行结论。
- 15:43 +08 的真实 Hermes provider 回答成功；随后 stack 3 秒探针与一次 5 秒直连
  `/v1/models` 均超时。没有第三次机械重试；当前 OAuth proxy readiness 记为未验证，
  不把已成功的单次回答外推成永久健康。

# 2026-08-27 模拟运行、Hermes 侧栏与账户币种收据

> 状态：**已实现、已本地提交和部署、已完成受影响路径验证；整体仍是
> READY_FOR_REVIEW，不是 SEALED/PASS。** 本收据只绑定 2026-08-27 的源码、
> 部署镜像和现场快照，不代表永久运行态。

## 一、产品结论

- 用户对原动作的理解正确：候选因子/策略通过启用资格后，明确分配
  10,000 美元模拟资金到独立策略仓，之后由每日信号和官方日历运行。该动作本身
  不立即买入。用户文案由“进入模拟盘”改为“启用模拟运行”；已有完整孤儿
  策略仓时显示“恢复模拟运行”且不重复分配资金。
- “研究验证通过”不再冒充“可启用”。`GET /api/assistant/remote/book` 投影
  `activation_eligibility`；新启用和页面共用 DSR、已启用策略相关性和两倍成本门。
  2026-08-27 现场的 `a604` 仍是 verified，但因 `cost_sensitivity_failed` 只显示
  “仅供研究复核”，不显示启用按钮；本次没有伪造新候选来演示启用。
- Hermes 活动状态已从侧栏顶部大卡片移入对话流，放在 Hermes 头像后；显示排队、
  分析、使用工具、生成回复和失败等通用阶段，配不确定进度条。不下发工具名、
  参数、输出或思维链。桌面侧栏可拖拽，也可用键盘在 320–720px 之间调整；
  移动端仍是抽屉。
- 会话列表过滤空会话和 `web_` 内部标识，gateway 清理 Discord
  `Triggering message id` 等传输前缀与敏感片段。

## 二、账户与资金所有权

- Platform canonical `default` 模拟账户的基准币种是 **USD**，不是 HKD。2026-08-27
  只读 API 快照为：初始本金 [私有金额省略] USD，现金 [私有金额省略] USD，
  手工可用现金 [私有金额省略] USD，权益 [私有金额省略] USD，7 个持仓，
  reconciliation=`in_sync`。这些数字是 dated snapshot，不是固定常量。
- 截图中“[私有金额省略] 万港币”来自 Hermes 当时读取的 Longbridge 账户；Longbridge
  `cash_infos` 现场确为 [私有金额省略] HKD，它不是 Platform 的 USD 模拟账户。HQA
  `hqa-quant` v1.20.0 已改为：未指定数据源的“我的持仓/资金/模拟仓”和个性化
  标的问题先读 Platform `default` 账户；用户明确指定 Longbridge 时才改用，并分别
  标明换算币种和 `cash_infos` 原始币种。
- 手工买入和新策略仓分配都以 `manual_available_cash()` 为准，不再消费已被手工
  限价单预留的资金。手工 SELL 只能卖手工 lot，策略执行只卖目标 sleeve 的 lot；
  legacy 整账户 rebalance 的旧语义保留，但存在真实 sleeve lot 时仍被 API 拒绝。
- 策略 SELL 使用执行计划的精确 `estimated_quantity`，不再因实际成交价变化重算出
  超过策略仓所有的卖出数量。

## 三、d489 资金台账纠错

`paper_account_allocation_ledger_invalid` 的根因不是候选按钮，而是历史
`private-identifier-001` 已有 cash partition 和 fills，canonical ledger 却缺少 2026-08-18
的原始分配事件。本次在备份后只追加一条 reconciliation correction，没有移动现金、
改持仓或重放成交。

- 备份：`data/_runtime/agent-v02-work/ai-quant-platform/data/_runtime/backups/d489-ledger-repair-20260827-152920.sql`
  （0600，29,309 bytes，SHA-256=`e1972688ad183f76b7e7752ff525fdd9693a1b9c60fe81d604eeb4345950f364`）。
- 机器收据：同目录 `d489-ledger-repair-20260827-152920.receipt.json`
  （0600，SHA-256=`9bae5d2076226ee1fdd7c6c50cc7b8428900efbd6a093d1ed46c6f36cd86e242`）。
- 源历史事件 `ledger-bdba4a2d0c93`；canonical correction `ledger-beecf6d1e87b`。
  ledger 21→22；raw SHA 由 `3ac0c0b8…` 变为 `4a4119f2…`；经济状态 SHA 前后同为
  `c26668129eabbca4b8f0ddd6fe48598fd68296e5ab0f35c73231f6a6f43643f6`。
- 现金 [私有金额省略]、手工分区现金 [私有金额省略] 与 d489 sleeve 现金
  [私有金额省略] 前后均未改变；integrity/reconciliation 修复为 `in_sync`。

## 四、代码、部署与验证

| 范围 | 提交 / 结果 |
|---|---|
| Platform 模拟运行、资金所有权、Hermes rail | `277e91a` |
| Platform 会话 title/preview 清理 | `0f57223` |
| Platform 文档同步 | `6ac9ab6`；当前术语/d489 事实校正 `6349778` |
| HQA 本地模拟账户优先级及 skill 安装 | `8ca8ab1` |
| Python 受影响路径 | 268 collected，259 passed，9 skipped，exit 0 |
| Frontend unit | 9 files / 54 tests passed |
| Gateway client | 27 passed |
| HQA skill | 3 passed |
| Playwright Hermes lifecycle | 1 passed；真实 pointer 拖动、键盘缩放、对话内进度和 320/375/414/768px 无溢出 |
| Playwright candidate library | 5 passed |
| Frontend production build | `Generating static pages (25/25)` |
| 独立复核 | implementation review=`APPROVED`；UI/a11y source review=`PASS_FOR_SOURCE_REVIEW` |

Platform source/deployment mirror 已同步实现和文档（文档终点 `6349778`）；HQA 实现与 skill 发布锚定
`8ca8ab1`，本收据属于随后的文档提交。Platform mirror 原有两份
options-universe CSV dirty 原样保留。`bash scripts/install.sh`
已发布 HQA skill。本次没有 push、research、新候选、paper-cycle、模拟成交、期权扫描或实盘动作。

## 五、界面参考和未覆盖

交互结构参考了 Pi 的单流 SSE 示例、assistant-ui 的 generative UI 和
CopilotKit AG-UI 的 lifecycle event 思路，但没有引入新 runtime 或前端依赖：

- <https://github.com/buchidonggua/dg-ai-notes>
- <https://raw.githubusercontent.com/buchidonggua/dg-ai-notes/main/pi-agent/pi_sdk_learn/code/L07-streaming/public/index.html>
- <https://www.langchain.com/blog/assistant-ui>
- <https://docs.copilotkit.ai/agent-spec/langgraph>

**可暂缓：** 静态复核发现 `ComposerSubmitController` 在 receipt 创建前的两段网络调用
没有显式 deadline，理论上可长时间等待。本次真实运行未复现卡死，与已修复的页面和资金
因果链无关，因此未扩大范围新增 retry/fallback/超时配置。

**全量格式红灯：** 2026-08-28 现场运行 Platform
`.venv/bin/ruff format --check .` 的原文摘要为 `328 files would be reformatted, 399 files already formatted`。
该全仓格式债不是本片验收项，也未在本次扩大修整；相关 Ruff check、TypeScript、ESLint
和 `git diff --check` 已通过，本收据不声称全量 format-check 通过。

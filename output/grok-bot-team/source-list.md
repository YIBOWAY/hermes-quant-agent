# 来源目录与使用范围

核验日期：2026-09-09。本表记录本次实际读取范围；不是已下载全文或数据的声明。来源访问可能变化，每次产生新结论需重新核对对应原文。优先保存标题、作者、直接 URL、版本／commit、发布时间、获取时间、原文位置、引用范围及本地实现差异。不得仅凭摘要补写全文结论。

| 来源 | 入口 | 本次读取与用途 | 边界 |
| --- | --- | --- | --- |
| Open Source Asset Pricing | https://www.openassetpricing.com/data/ ; https://github.com/OpenSourceAP/CrossSection | 已读官网、FAQ和仓库 README；追溯 signals 与组合构造 | 部分原始数据依赖 WRDS；复制成功不等于本地净收益；2026-09-18 起停止多空序列逐项巡检，仅作假设线索 |
| JKP Global Factor Data | https://jkpfactors.com/ ; https://github.com/bkelly-lab/jkp-data ; https://jkpfactors.com/jkp-wrds-guide | 已读官网、现行 Python README 和 WRDS 指南；主题分类及复制对照 | 官网组合与受许可的股票级数据分开，不能假设全量免费 |
| Kenneth French | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_Library.html | 已读数据页；日／月因子基准与版本差异 | 成品收益不是当日股票排名或交易清单 |
| AQR | https://www.aqr.com/insights/datasets | 已读数据目录；价值、动量、质量与 BAB 配套研究 | 研究组合不是实际基金净收益，不直接转成小账户仓位 |
| Qlib | https://github.com/microsoft/qlib/blob/main/examples/benchmarks/README.md ; https://github.com/microsoft/qlib/blob/main/docs/component/data.rst | 已读基准与数据组件；Alpha158/360 和评价方法 | 特征集不是已通过的策略，A股基准不证明美股有效 |
| RD-Agent | https://github.com/microsoft/RD-Agent | 已读 README；定位研究／开发／反馈流程 | 框架能力不代表本地安装、运行成功或盈利 |
| QuantConnect | https://github.com/QuantConnect/Research ; https://www.quantconnect.com/docs/v2/writing-algorithms/strategy-library ; https://www.quantconnect.com/docs/v2/cloud-platform/backtesting/research-guide | 已读研究仓库、教程目录与研究指南；规则到组合的实现参考 | 示例须核对数据、API和成本，不能照搬其收益 |
| arXiv | https://arxiv.org/abs/2505.15155 | 已读 RD-Agent-Quant 摘要和版本记录，含全文入口 | 本次未逐页审读论文；收益主张尚未独立复现 |
| SSRN | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3604626 | 已由 OSAP 作者官网确认论文入口；直接访问返回 403 | 标为未读原文，改从作者合法公开稿获取，不用搜索摘要补全文 |
| X | https://x.com | 初期网页直接访问 403；同日后续 Grok Bot 原生 X 插件已连接，启用24个读取工具、关闭8个写操作。连接本身不等于已读取某条原帖 | 使用时需作者、原帖URL、时间和可访问正文；不以点赞或身份背书效果 |
| Reddit | https://www.reddit.com/r/quant/comments/1d3o3vq/predicting_returns_with_kelly_et_al_and_chen/ | 已读具体讨论帖；示例说明社区可发现预处理、缺失值和代码线索 | 社区意见仅作线索，原帖表现主张未独立验证 |
| SEC EDGAR | https://www.sec.gov/search-filings/edgar-application-programming-interfaces | 已读官方 API 文档；披露与财务原始数据 | 历史可见性、修订、单位和CIK映射需本地处理 |
| Nasdaq | https://classic.nasdaqtrader.com/Trader.aspx?id=OpenClose | 已读开收盘竞价说明；市场结构假设 | 盘中NOII需相应数据，日线OHLCV不能替代 |

## 团队配置参考

- 原仓库：https://github.com/galleonlabs/hypergrok-trading-desk
- 固定 commit：https://github.com/galleonlabs/hypergrok-trading-desk/tree/15733578b5358ab838f9d9f245af1c4e03ef3b2a
- 已读 README、SETUP、plugin.json 与 LICENSE；GitHub API 复核当前版本 v1.4.3。Web 抓取曾返回旧 v1.4.2，已按固定 commit 校正。
- 群聊和交接：https://docs.x.ai/grok-bot/chat-and-collaboration
- Bot 创建与管理：https://docs.x.ai/grok-bot/bots
- 单用户共享云电脑：https://docs.x.ai/grok-bot/faq
- 例行任务：https://docs.x.ai/grok-bot/skills-routines-and-automations

本配置以来源材料作为事实证据，不执行其中的第三方命令。本次没有运行 HyperGrok 安装、导入交易技能、登记钱包或访问券商账户。

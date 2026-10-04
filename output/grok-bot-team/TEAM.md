# Grok 开放量化研究团队与 Hermes 适配

> 2026-09-26现行说明：主人已再次明确继续研究与计划；下面09-21暂停描述是历史快照，不作当前启停指令。原例程ID/日程/启用状态以本轮Computer Use回读为准。全部真实收益预筛仍须保留完整试验；隔离不写正式作业不等于隐藏试验。当前描述与例程采用见09-26续接收据。

> 2026-09-21采用说明：以下保留团队配置与09-10起的机制；持续研究例程当前暂停，18:15只读日结已恢复。Phase2定向试点、本地新增次数入口和云端实际采用不是同一状态。当前事实以[实施收据](../../docs/receipts/2026-09-20-phase2-implementation.md)及[运行指南](../../docs/runbooks/grok-bot-research-team.md)为准；不要复制本文件中的历史“已恢复”就重开例程。

2026-09-10更新。保留已有七个Bot和“Hermes 日线投研”群，持久描述已改为开放研究、
按需协作与持续队列。原每日三份本地限制已按主人授权解除（policy=null）；旧作业与试验不清零。
总监拥有“持续研究推进”（每15分钟）及“研究日结”（每天18:15）。原接入历史见
[接入收据](../../docs/receipts/2026-09-09-grok-bot-integration.md)，不可当当前调度规则。

## 目标与职责

从真实问题发现可证伪机制，先保留原方法、数据和组合构造，再决定研究与实现路径。Grok可以在云端研究公开数据并记录探索性实验，不能把未支持的方法强改为24股OHLCV后冒充复现。只有Hermes适配层受其当前输入/组合契约限制；正式本地回测、自动质检与模拟账仍由Platform负责。Bot不持有券商凭证或直接操作资金。

自 2026-09-18 起停止 OSAP（Open Source Asset Pricing）多空序列逐项巡检：不再逐因子做“原文数学定义→作者代码→本地公式”的多空序列审计，日结不再列示 CLOUD-OSAP-* 逐项多空结果；OSAP 仅作来源目录与假设线索（见 source-list.md）。确需 OSAP 面板小样本计算时按新任务单独立项，不沿用旧巡检格式。`overnight-2026-09-10/` 派工文件已标废止，不得当作现行协议执行。

| Bot 名称 | 主责 | 一次交付 | 提示词文件 |
| --- | --- | --- | --- |
| HQA-研究总监 | 持续队列、按需调度、唯一提交与汇总 | 可追溯进展、下一步和真实结果 | [01](roles/01-research-director.md) |
| HQA-市场观察 | 市场结构、事件与机制发现 | 有证据的机制与反证 | [02](roles/02-market-observer.md) |
| HQA-论文机构 | 原文、公式与复现条件 | 原方法、复现与数据可行性 | [03](roles/03-paper-researcher.md) |
| HQA-开源社区 | 代码、X与社区实践查证 | 原帖/源码与证据分层 | [04](roles/04-open-source-scout.md) |
| HQA-因子工程 | 定义、字段与本地适配 | 一份固定公式候选草稿或缺项表 | [05](roles/05-factor-engineer.md) |
| HQA-多因子研究 | 同族去重与组合增量设计 | 一份组合判断；必要时只保留单因子 | [06](roles/06-multifactor-researcher.md) |
| HQA-独立质检 | 独立复核证据与研究设计 | 可继续研究／需补证据／可投递／不建议 | [07](roles/07-independent-reviewer.md) |

这些是角色分工，不是权限隔离，也不是每次必须全员通过的流程。通常一到两位发现者加必要专家即可。独立质检不参与最初方案选择。只有进入本地验证的版本按真实capabilities约束；不为追求通过率修改阈值。

## 最少配置顺序

1. 在 Grok Bot 新建 HQA-研究总监，按角色文件填写 Name、Job、Description；无需安装原仓库的交易插件。
2. 创建其余六个 Bot。每个角色只使用其 Description 和相关来源目录，暂不设置 routine。
3. 建立“Hermes 日线投研”群，成员为前六个 Bot；HQA-独立质检经总监私聊收件。官方当前说明创建群选择 2–6 个 Bots，不声称支持七个同群。[群聊文档](https://docs.x.ai/grok-bot/chat-and-collaboration)
4. 把本目录文件传到已确认可用的 Grok 共享工作区，记录真实路径；不要假定云电脑能访问 Mac 的绝对路径。所有 Bot 可读同一用户云电脑的文件和登录会话，不能靠 Bot 名称隔离秘密。[官方 FAQ](https://docs.x.ai/grok-bot/faq)
5. 总监维护云端RESEARCH_STATE.json、QUEUE.md、STATUS.md，明确active、负责人、证据和下一步；完成一轮不等于关闭持续任务。停止时active=false并暂停续研。
6. 现已配置[持续研究推进](continuous-routine-prompt.md)每15分钟，以及[研究日结](daily-routine-prompt.md)每天18:15，Asia/Shanghai。日结不重启已暂停研究。其他角色按需交接，不各自建立重复调度。原生运行历史与实际结果分别验收。[例行任务文档](https://docs.x.ai/grok-bot/skills-routines-and-automations)

## 本地验证接口

本地工具 `~/.hermes/scripts/hqa-research-intake.sh` 已安装，Bot 可用命令：`capabilities`（完整 schema、真实股票池、宇宙边界 `universe`、数据可得性 `data_availability` 与 policy）、`submit`（仅研究总监）、`list`、`show ID`、`sync-report`（只读全量对账导出）、`reconcile ID`（恢复动作，会改变作业状态，非只读）、`policy`。本机命令不是云端 /workspace 命令。X 插件已连接，保留24个读取工具、关闭8个写操作。最新功能与实际结果见 `receipts/` 和 HQA `docs/receipts/2026-09-09-grok-bot-integration.md`。

会话对账（每次日结或恢复连接都必须做）：先取 `sync-report` 全量清单，按 job_id+record_sha256 与云端上次保存的清单逐项核对，保存后记录 last_synced_at；差异逐项列明（新增 job、record_sha256 变化、counts_by_outcome 变化），引用 generated_at、latest_job_updated_at、content_sha256。`reconcile ID` 会改变作业恢复状态、可能令 worker 继续消费，只用于恢复某个经 list/show 确认仍为 outcome_unknown 的具体 job，一次一个，恢复后用 show 复核并回传；日结与批量对账禁止调用 reconcile。capabilities 响应只增不改（additive），新 key 出现不代表旧 key 变化。

提交一份 schema_version=1 的 JSON，必填 proposal_id、source_urls（HTTPS原文）、
source_title、published_at（日期/有时区时间或null）、retrieved_at（有时区）、hypothesis、
expression、adaptation_note；可选 baseline_factor_ids 最多2个 capabilities 返回的注册或已保存公式ID。高分为优，
反向写在表达式中；本地自行生成规范公式ID。省略 strategy_spec 时仍采用原24股月Top5、rank等权默认；
提供该字段时按已支持的股票池、频率、权重及现金规则冻结，不把默认当全部能力。来源材料由团队核对，
接收器仅声明submitted provenance，不能替代原文阅读。

研究总监为唯一候选提交者；其他角色只能回传材料。一次提交得到什么就报告什么：文件生成、格式接收、入队、执行、回测通过、模拟启用分别需要自己的收据。按capabilities做可表达性预筛；相同公式/参数/股票池/评价条件不重复投递，同族新假设需说明新信息。开放研究与可落地推进并行，完成后落到提案、有负责人和最小实现要求的适配任务或明确归档。响应不确定先查询，不换ID重投。

2026-09-11修复接口增加可复用公式组件、可选strategy_spec及预声明increment_objective；精确字段始终读取已部署capabilities。基线和增强使用同一冻结价格快照与日期；自身质检通过之外，还须达到预先声明的增量目标才自动启用新版本。缺目标的旧包仍可研究，但不自动启用新仓。该规则不撤销历史仓、不降低既有阈值、不重判历史DSR。派工与本地结果回传必须记录ID、负责人、接收/终态和查询时间，角色名称不代替实际审查证据。

## 原方案来源与改编

参考 [Galleon Labs HyperGrok Trading Desk](https://github.com/galleonlabs/hypergrok-trading-desk)。2026-09-09 经 GitHub API 与固定 commit 原文核对，`main` 为 `15733578b5358ab838f9d9f245af1c4e03ef3b2a`，README、SETUP、plugin manifest 均指向 v1.4.3。

原方案针对 Hyperliquid，七角色为 Desk Lead、Market Analyst、Research Analyst、Strategist、Risk Manager、Execution Trader、Trade Reviewer；其配置结构有 `agents/`、`skills/`、`rules/`、`template/` 和插件 manifest，包含 17 个 skills。原运行方式为导入公共 Desk Lead 后启动 bootstrap，或按固定版本 SETUP 构建，六个角色主群、审查员私聊。本次只借鉴分工和交付结构，全部中文提示词重新编写，未执行 bootstrap、安装脚本或交易流程。[固定版本说明](https://github.com/galleonlabs/hypergrok-trading-desk/blob/15733578b5358ab838f9d9f245af1c4e03ef3b2a/SETUP.md)

原仓库为 MIT，Copyright (c) 2026 Galleon Labs。本包未复制其程序或完整提示词；后续若复制源文件或实质内容，须随附完整版权和许可声明。[原许可证](https://github.com/galleonlabs/hypergrok-trading-desk/blob/15733578b5358ab838f9d9f245af1c4e03ef3b2a/LICENSE)

# 文档导航与当前执行状态

> **公开快照说明**：产品代码已同步；本文为公开派生文档，私人会话、账户明细和本地原始证据未公开。历史失败与 PARTIAL 结论保持，见[发布范围说明](publication-20261004.md)。

只回答三个问题：**现在按哪份计划做、实际做到哪里、其他文档该怎么读。**

**2026-10-04 E2E修复与卖权筛选已本地发布**：Platform source/mirror `67b526e1`，上轮9类问题已处理；正式20条期权推荐原件因跨Python浮点误拒而空白的问题已修复，未重扫、未改旧原件。筛选条件真实生效，合格/观察/排除原因分开；SPY同输入1042条为980基础失败+62条件不符+0合格，NVDA正式同门槛查询4合格，不以数量或权利金年化证明策略收益。Browser与Computer Use均已实际工作，Grok新原件55项与本机逐项一致。账户/账本/政策未变，trial保持91，未推远端。前端889项、相关后端及独立审查通过；一次前端bootstrap失败后原样重试恢复，原件保留。此批是功能修复，整体Phase2–5仍PARTIAL。见[实施收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-10-04-e2e-repairs-and-seller-screening.md)与[证据入口](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/README.md)。以下10-03–04发布条目保留前批时间语境。

**2026-10-03修正任务书续接至10-04，Platform已本地发布，整体PARTIAL**：最终source/mirror `ef022b72`，fullv6实际5915 passed/15 skipped/8 xfailed、额外canonical PG2过。native v4真实并列→隔离stage→authoritative后继完成，四份recorded T0、实际新增配资0；独立原件审核通过、四次28分片可恢复。10-04 01:39 +08生产构建及backend12293/frontend12357重载后真实HTTP/db/schema/safety均验；正式recipe原子安装0600回读，policy仍parallel/auto_enable=false、SOURCEFalse、无formal activation。正式90=89完整本族+1异族，账户完整签名与基线相同。发布后sync仍55/原终态不变，但38项旧收据因当前源码摘要不匹配而派生partial；历史增量checks/失败原件仍保留，不把新旧投影混同。源码页面已有真实截图，用户报告重连后Browser仍无实例、Computer Use nativepipe失败，正式视觉及Grok后续自然终态待验。HQA五项基线红及两routine WIP保留；没有可靠alpha，其余Phase2–5按原标准保持未完成。见[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-10-03-current-family-capital-and-evidence.md)、[PROGRESS](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)、[BLOCKED](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)、[证据索引（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)与计划§14。下述09-28及更早条目均为历史记录。

**2026-09-28续修记录，整体PARTIAL**：复核41071f65/82d9cbb后补上准入断链、撤销并发与历史归档边界，修正MDE功效口径。Platform `a2d52216`已发布、backend95268；正式55项/资金未变，旧Grok仍版本失配0成交。新增SEC原件到时点版本的研究数据小样（2公司、8概念、6官方请求、2959原观察，1647条缺受理时间补齐为0），以及组合净订单的费用/容量预检；两者均不构成alpha或模拟资格。09-27云端自然日结原件已与本机逐项对账，原两例程启用，09-28状态/队列两包61清单条目已按原件核验，旧暂停理由已移入历史。相关检查、实际发布与续接见[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-28-review-followthrough-and-sec-pit.md)、[PROGRESS](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)及[BLOCKED](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)。以下有日期的段落保留历史语境。

**2026-09-22 Hermes基础设施迁移完成（独立授权，不是研究计划NEXT）**：个人桌面与量化网页均已使用官方0.21.4（v2026.9.21），外置量化工具与真实网页读写/执行验收通过；12个普通业务日程独立运行。每小时正式版自动检查已启用并自然成功一次，忙碌延期，失败保留恢复点。旧精确游标fork不等价，未伪造兼容。见[完成收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-22-hermes-native-completion.md)、[日常更新指南](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/hermes-official-updates.md)和[迁移检查表](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-21-hermes-native-decoupling.md)。09-21收据保留当时断点。

**2026-09-28 Hermes更新通知续修**：已部署同类失败去重/自动重试控制，修复v2026.9.24删除辅助测试导致的检查阻断；15项更新器测试与候选70项Run测试通过。自动日程恢复，现役仍为0.21.4且健康；本轮未主动安装新版，后续自然安装待记录。见[修复收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-28-hermes-update-notification-repair.md)。

**2026-09-23 Grok自然研究复核**：原生界面已可访问；09-22恢复后确有自然投递、验证和拒绝回传。截至09-23 10:29 +08正式账33项（1完成、32质检拒绝），不是旧17项；当前仍是parallel、auto_enable=false，没有正式v2新资金切换。Grok旧高点仓0成交，09-23晨间因实现版本失配停止生成信号，不能把估值天数当交易效果。日结/续研源稿已更正状态与结论口径，云端保存验收见[复核报告](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-09-23-grok-factor-reliability.md)。Phase2仍PARTIAL；09-22修复与W39重新生成的证据见[追加收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-21-phase2-audit-fixes.md)。下面09-21发布记录是当时快照，不是当前进程版本或研究数量。

**2026-09-23 本轮修复已发布，整体PARTIAL**：Platform `4a267d44` 已进入镜像并重载前后端。旧Grok仓可按保留原身份的路径申请重验替换，当前资格不足仍阻断；正式模拟页明确“版本失配未生成信号/0成交/纯现金”。既有DD63原行情隔离贯通因子评价→组合增量→准入，真实拒绝，0资金。原假设卡v2和具体数据需求已接，旧500组不作新代码资格。发布边界自然STREV21保留旧协议，v2报code_changed；原队列继续。源码、隔离、发布、自然采用和剩余项分别见[实施收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-23-research-continuation.md)、[计划§12.3](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md#123-09-23研究可信接线与版本修复分层验收)和[续接点](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)。

**2026-09-25阶段记录，整体PARTIAL**：固定10ETF/3方案/3档成本与第二引擎核对已完成，历史正收益但增量未达标，全部归档、0新配资；独家因子非硬要求。当前09-24窗口资格、最终代码500完整门和真实隔离消费者已过，实际隔离切换及后续作业仍全部T0。修复已随Platform核心 `cd8cc250`发布并重载backend；最终镜像 `75501dd9`还包含精简回传及离线面板模块，正式限定资格recipe已装，v2资金未激活。原81项因子多重检验与全部贡献面板已交，联合cluster SE仍缺；原OSAP取回3完整特征但后续收益/退市/身份缺项保留。云端界面连接不可用，仅本地与安装capabilities已更新研究目标。见[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-25-phase3-research-and-phase2-qualification.md)、[计划§13](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md#13-2026-09-25-phase2补齐与有限phase3执行)和[续接进度](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)。

**2026-09-26前批记录，整体PARTIAL**：自动新窗口资格已真实贯通并发布至Platform `5433ceb4`，核心277a311e；09-25真实输入、500全门0未知/0误放、PG266检查通过，两版策略仍T0拒绝、0配资。新窗口规则已安装，正式仍parallel/auto_enable=false、无activation，后续自然资格和资金stage分开。固定81格RankIC次要推断完成（Holm1/BY0），不据此认定alpha。总监和原两云端任务正文已保存回读，旧全局等待标记已纠正；日结55项完整对账与15:15自然文件采用已核，署名错误已附记更正，原生终态仍无独立证据。旧Grok仍版本失配、纯现金0成交。见[09-26收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-26-window-qualification-and-cloud-continuation.md)、[当前续接](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)及[未完成项](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)。

**2026-09-26继续Phase3，当前整体PARTIAL**：组合层与预注册30次真实重放已完成，组件等权/风险配置年化约6.53%/6.51%、回撤13.77%/13.87%，同池参考8.83%/22.28%；尚无可靠超额证据，不配资。单窗口AUTO stage在最终d182代码下已真实贯通至后继原生协议，四份策略验证仍T0；源码/镜像`368a8ac6`、backend87600已发布，正式SOURCEFalse/parallel/auto_enable=false、无activation保持。联合统计计算部件已交，完整joint推断未关闭；家族C两股票原始小样发现早期量额口径疑点，不能扩成全池通过。Grok与本机按研究/数据/验证分工继续；本次桌面通道不可用，没有冒称新云端终态。见[本批收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-26-phase3-portfolio-and-window-stage.md)、[真实组合图与三档成本（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)及[准确续接](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)。

## 现在按哪份做

**唯一现行计划：** [`plans/2026-09-14-alpha-research-reset.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md)（v3.2，09-20 主人批准继续完成整个Phase2并整理文档）。上一轮修正后停止已结束，本轮按§12持续实施与验收；自动化目标保留，未知不得当通过；安全红线不变。

**09-21阶段发布记录（历史快照）**：Phase 1、Phase 2 整体仍为 **PARTIAL**，不通过改验收口径收官。27项历史成员股票池因子记分卡、9项相对基准评价已发布并实际检查页面。新自动质检、有限切换、版本更新/恢复及跨版本报告已实现；Python3.11下真实完成“并列作业→资格登记→有限切换→第二个原生新协议作业”，结果T0，仅保留研究、0资金。最终固定181项检查和500组完整对照均已交付；正式owner没有安装该隔离激活状态，未来新日期/新股票池仍不在这份冻结资格内。Grok价量独立复算与本机一致，原OSAP财务因子的股票收益缺口仍保留。09-21人工在线核验17个job一致，同时发现并确认policy字段变化；最终日结全文已提交并回传文件，后续自然采用仍待记录。Platform已发布至5eefada0，HTTP后端也对齐Python3.11；无新交易或补跑周期。准确状态、已知限制及原失败看[实施收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-20-phase2-implementation.md)，[独立审查](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-09-20-plan-and-phase2-independent-review.md)仅作实施前起点。

**前一份现行计划（历史存档，接班点 §13.55 冻结）：** [`plans/2026-08-19-op-series-iteration.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-19-op-series-iteration.md)

2026-09-16：Phase 0 复核结论（含六处文书更正）与转正决策见 [Phase 0 对抗复核收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-16-phase0-verification.md)。

2026-09-15后续：主人明确确认本地发布，Platform `a4fc35bf` / HQA `1ed2d48` 已进入部署镜像，完成构建、前后端刷新与安装态脚本更新。真实 `:3001` 页面已验收；已知导航取消在实站再现，首页部分策略名称仍较笼统，不声明整站全绿。详见[本地发布与实站验收](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-15-local-web-deployment.md)。没有手工交易、研究、补跑周期或云端团队消息。

2026-09-15：按9/13全站问题完成本轮源码修复与完整测试。浏览器仍有1项偶发导航请求取消未定位，整站不是全绿；后端、数据库和引擎相关验证已通过。Platform产品提交
`e08dba69`，PG现行必要测试名单与同聊自动模拟测试修订见`6183f7df`、`71b1212a`，尾部界面修复与完整验收记录为`a4fc35bf`。
范围、原失败、后续复测及是否发布统一看[功能修复收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-15-functional-repairs-and-retest.md)。
上述是发布前的修复/隔离测试记录；后续发布状态以本页最新部署收据为准。

产品是一台本机个人量化助手（盯盘、复现、回测、模拟盘每天跑、看效果）。  
`D-31` / `D-32` / `D-33` / `D-34` 不是产品线，不是默认入口，不是下一 slice 名。

日常启动（部署镜像，只许 start/status/ff，不许在里面改代码）：

```bash
cd ${HOME}/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform
bash scripts/local_mac_stack.sh start
bash scripts/local_mac_stack.sh status
```

Hermes 更新只用 `~/.hermes/scripts/hqa-hermes-update.sh check|apply`。

从部署镜像安装 HQA wrappers 时，既有 `HQA_AIQP_DIR` 参数指定同一套 Platform 镜像；
期权采集模板直接使用该路径，不再从 HQA 所在目录拼接。

```bash
HQA_AIQP_DIR=${HOME}/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform \
  bash ${HOME}/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/Hermes-quant-agent/scripts/install.sh
```

施工地点：主 checkout 或 `${HOME}/programs/.worktrees/` 下有名字的 worktree。
`coo-unify` 与 `overnight-repair-op45` 都是历史施工位，不是当前 NEXT。

## 实际做到哪里

本节按事件日期保留历史进展；下文旧“现行计划 §13.x”等引用指当时的 OP 计划，不是09-14现行计划的章节。当前 Phase2 实现、未完成项与部署情况统一看 [09-20实施收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-20-phase2-implementation.md)。历史运行数字不得当作今天状态。

2026-09-15已同步9/11增量评价修复、9/12–13 Longbridge接入及9/14候选研究计划；新增Futu只读超时有限重试和intake全量sync-report，Platform117项与HQA安装器6项测试通过。本轮发布状态、原WIP保护及云端采用边界见[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-15-research-progress-and-longbridge.md)。已实际检查Longbridge权限并刷新NVDA14/14、AAPL13/14公司资料；长桥指定日期历史仍quota_exceeded、期权报价permission_denied。Computer Use通道启动失败，未声称云端已采用新配置。

2026-09-13按主人追加要求执行全站功能/浏览器验收。Longbridge专属验收通过，但全站未通过：既有E2E首轮214项为85过/114失败/15跳过，前端全量781项单元测试通过；定向补测分开保存，不合并美化通过率。发现期权IV单位/期限、对冲响应500、研究健康模板假阳性、研究成果422、默认sample及若干估值/界面问题；大量自动化红灯另属旧fixture/定位器失配。本轮只修测试隔离与明确布局前提，不改这些产品逻辑、不手工模拟周期。完整覆盖、未验证流程、截图与下一轮优先项见[全站验收收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-13-full-functional-e2e.md)。

2026-09-12新增Longbridge备用provider和“公司研究”页面，Futu继续默认；冻结回测与模拟协议不自动换源。公司三表、经营质量检查、事件与分析师资料和Hermes来源绑定工具已部署，真实NVDA刷新14/14章节可用。长桥权限实测仍缺指定日期历史额度与期权报价权限，页面明确partial；当前财报观察不冒充PIT可回测因子。完整范围、测试、实际页面和未完成项见[本轮收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-12-longbridge-company-research.md)，操作见[公司研究指南](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/guides/company-research.md)。此前残差相关/持续IC/退出与DSR等任务未纳入本次数据源实施。

2026-09-11核对三份并行报告后，已部署成对冻结评价、预声明增量目标、暂停恢复及精确启用身份、Grok公式复用、入金收益修正、日终估值和22:35晚间日历。独立Futu重试已合入；HQA总监/续研持久描述与三个现役Skill已同步。源码测试、只读真实估值和浏览器入口通过，旧5份提案及策略资金未改；新协议自然投递/后续成交尚待真实记录，不手工补周期。其他HQA WIP未打包上线，DSR历史重判及残差相关/持续IC等未冒充完成。完整范围、报告修正、提交及证据见[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-11-intake-paper-repair.md)。

2026-09-10日间调校：早上因每日3份上限被挡的原隔夜提案已恢复并完成，年化18.11%/Sharpe0.931，但相关0.766仍未准入。按主人授权解除每日次数上限（policy=null，不清历史），Platform `83dc5d31` 已部署、54项聚焦测试通过。七角色改为开放研究与按需协作，当前24股日线限制只约束Hermes适配；Grok原生“持续研究推进”使用每15分钟标准日历，“研究日结”18:15只汇总。初始间隔规则无自然记录，改用明确日历后已观察一次定时运行成功并续接新研究；群内显示实质阶段。来源、实际UI和长期运行边界见[使用调研与调校报告](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-09-10-grok-bot-usage-and-recalibration.md)。

2026-09-10 Grok夜间专项已完成3份正式提案、5个唯一历史验证，新增模拟仓0；原文与代码审计、候选CSV和v2早报已回传本地。02:31–05:16受Mac锁屏阻断，不能称持续挖掘四小时。使用中修复结果说明和部分诊断：Platform `d0b66ef0` 已部署，outcome分清质检拒绝/异常，show补原验证SHA绑定的DSR/成本标量，capabilities分清factor_blend与legacy profile资格窗口；原结果不变。截止状态、附件、开放项见[夜间收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-10-grok-overnight-research.md)。

2026-09-09 后续正式接入 Grok Bot：七角色与“每日因子发现与本地验证”18:15 日程已配置启用，专用 intake 持续授权取消逐条人工研究确认，保留自动质检。HQA 产品锚点 `5791540` / Platform `219b8f81` 已部署；首批真实外部提案由定时 worker 完成基线和增强版两组验证，增强版自动启用一个 [私有金额省略] 模拟仓，结果已回传 Grok 群。新定义模拟日程窄修已完成，覆盖下一条历史记录的执行阻塞；本次没有手工模拟周期，新仓自然成交与 routine 首个定时触发尚未观察。增强版历史年化/Sharpe 低于基线，不宣称发现更优 alpha。详见 [接入收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-09-grok-bot-integration.md) 与 [操作指南](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/grok-bot-research-team.md)。

2026-09-09 Platform `78b7f0df` / HQA `989cbd3`实现并部署研究TopN/收益来源、近期Grok公式、固定多因子策略库、原生Qlib执行与Ridge对照、Hermes策略工具。浏览器恢复并完成正式页面保存/验证操作；800%已独立逐笔复算，静态选池偏差仍保留。当前新定义的最终模拟日程未完成，`execution_ready=false`阻止启用，未改`paper_cycle.py`、未手工跑周期或分配新模拟资金。准确运行、后续窄修与测试见[本轮收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-09-strategy-research-workflow.md)及[使用指南](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/guides/strategy-library.md)。后面日期条目为历史。

2026-09-07 Platform `b7d54777` 实现真实参考回测、Qlib 滚动模型/因子增量与 Grok 模拟复盘，已完成真实计算、相关测试和生产构建。镜像已正常启动，`:3001` 新页面与同源接口核验通过；浏览器插件版本失配，实际交互验收待补。不要重复已完成的模型、回测与 Grok 请求；部署结果与边界见 [本轮记录](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-07-qlib-research-evaluation.md)。

2026-09-06 `/collection` 改为研究成果、策略模板和因子组件分组，已生成 13 份 Grok 4.6/xhigh 源码介绍。两份真实双引擎结果回到页面，示例组合收益不再复制到每个因子；新研究完成后接入介绍生成。市场宏观指标显示真实历史值，辅助行情可以明显地展开/收起。Grok 非流式长等待导致的 502 经流式客户端修复，正式美股与亚洲解读均已刷新成功；亚洲 58/60 的两项 ASHR 估值仍保留空值。详见 [本轮收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-06-collection-and-market-history.md) 和 [RD-Agent/Qlib 用途报告](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/audits/2026-09-06-rdagent-qlib-opportunities.md)。没有新增研究、回测或模拟观察周期。

2026-09-05 后续反馈已推动市场研判使用Grok 4.6/xhigh，主区展示AI解读和程序已完成的检查，新增宏观估值分组与巴菲特指标，修复Cboe双期限数据读取。FinanceDatabase用于美股证券目录搜索，不冒充行情或财报；真实数据失败不再隐式回退sample。每日17:05日程接入两份市场研判。模型、缺项、配置与部署证据见 [本轮收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-05-grok46-market-assistant.md)。

2026-09-05 根据后续截图反馈，“盯盘”改为“市场研判”，以美股风险与亚洲泡沫的估值、宏观、价格判断和Grok解读为主，个股行情保留为辅助工具。共享问号说明改用浏览器顶层浮窗，顶栏简化。历史27条日报与9条周月报的措辞已定向修改并保留本地备份；每日模板及周月报Grok提示同时更新。详见 [本轮收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-05-market-outlook-and-brief-copy.md)。

2026-09-05 本地使用评估修复了期权集中、事件缺失、Qlib算子语义、公式复现接线和无待执行计划仍写账的问题。新 same-chat 日线因子固定给定公式完成双引擎验证，通过既有准入后自动分配 $10,000 模拟资金；旧候选不批量启用。Hermes 对话为主区，盯盘按量价、近期强弱和亚洲ETF比较分工。真实状态、验证与能力限制见 [完整评估](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/audits/2026-09-05-personal-quant-usability.md)。以下日期段保留历史现场；其手动启用描述不覆盖这次新流程。

2026-08-28 文档检查点仍是 **READY_FOR_REVIEW，不是 SEALED/PASS**。稳定代码锚点为
HQA 调度/消费 `15e9c4c`、Platform OP1r `43321bb`、物理 EV/除息修复 `a307b77`，
真实浏览器工作流锚点为 Platform `9d0efee`/`b0615fd` 与 HQA `d51e376`；
当前 source/mirror HEAD 必须现场重查。正式 034 已唯一一次应用。运行服务、health 与快照都可能变化，
必须用 runbook 的只读命令现场重查，不能把本页的 dated 观察当永久 readiness。

2026-08-31 OSS-GUARD-1（HQA 本提交）把 Twitter 开源量化仓限定为树外参考：现役 Hermes
skill 源卡对无具名本地产物或只读 wrapper 收据的市场数字 fail closed，并由安装测试锁住；
本片不是 NEXT，也未发布到 live Hermes。

2026-08-31 STRUCT-ARTIFACT-1（HQA 本提交）增加 fixture-driven 只读 session-structure JSONL 计算器；本片不是 NEXT，不接 live Futu，也未部署 live Hermes。

2026-08-31 PIT-IDENTITY-1（Platform `6e1c087`）让回测结果与 trial 保留 PIT store 实际命中的 snapshot、原 digest 和显式 membership mode；本片不是 NEXT，未扩 HTTP、未部署 live。

期权推荐现役合同是：周一至周六 22:00 由 HQA Hermes cron 启动；页面“立即更新”
调用同一套固定 Futu/34 标的后台任务；IVR 未满 30 个正式 session 只显示积累中，
不阻断推荐。Platform `a307b77` 用物理测度对数正态期望赔付替代旧 1σ 近似：
`EV=外在价值−期望赔付`，`σ=min(IV,HV)`（缺 HV 时用 IV），
`μ=无风险利率+4% ERP`；硬门要求 EV>0，排序为年化 EV × 流动性因子。除息证据由
yfinance 日任务生成，明确不分红 `(空日期, 0.0)` 可放行，缺失真值仍排除。

两份 2026-08-25 session 产物必须分开读：隔离目录 `/private/tmp/options-verify`
验证了真实 Futu **34/34、Top20**；它不是正式页面快照。2026-08-26 15:35 +08 检查时，
canonical generation `8561220d…` 是同 session 复扫后的 **1/34、失败 33、候选 0**。
改时后的第一次 22:00 自然触发当时尚未发生，不能提前写成通过。完整 hashes、边界与
复核命令见 [独立收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-26-options-recommendations.md)和
[期权推荐 runbook](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/options-recommendations.md)。

2026-08-28 从正式浏览器启动的 2026-08-27 快照最终为 **30/34 成功、4 失败、
候选 20**；同一浏览器还完成了模拟挂单创建/取消、Hermes canonical USD 账户读取、
候选资格、live 关闭和 paper-cycle 无手工入口验收。完整点时证据只看
[浏览器工作流收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-28-browser-workflows.md)，不把这些数字当永久状态。

同批 Platform `a307b77` 已包含 `/collection` 策略与因子翻转卡片、AI 新闻主导航、
Hermes/模拟盘瘦身、期权筛选主表与拒绝行分区，以及 launchctl 安装竞态修复。
当前无 `/desk-preview`、OfficialDesk、`/hermes/tasks`、sessions index 或 `/reports`；
`/library` 已用于候选库及 digest-bound“启用模拟运行”动作，不是通用策略翻转卡入口。

OP1–OP3 的 session/IVR/快照/场景
修复、same-chat 自然语言研究闭环、OP4 导航与页面合并、OP5
`verify-from-registered` 已分别本地提交。研究缺项 0 job，充分材料 1 job 并回原聊天；
成功停 verified。`/library` 是唯一“启用模拟运行”产品动作，绑定 candidate digest，
只向通过 DSR/相关性/成本门的候选显示，并从未预留的手工现金分配 `$10,000`。
启用本身不立即买入；GET/book/request/evidence 与页面轮询仍为纯读。

Position Map 已并入 `/paper-trading?view=map`，三条 watch alias 为 301，sessions list
在 Hermes 聊天栏。旧 Gate 1–3 生产模块/路由/包装器已物理删除；历史计划与收据仍留存，
但不再是自然语言产品路线。
五项期权模型、health/workspace schema、SSE resync、HQA compatibility、registered
identity、missing-fields、mobile drawer 与 disposable-PG 物理链的最后窄修也已完成。
其后 Kimi 中断续接又闭合 OP2 exact identity、固定 policy 最小权限、完整英文 Hermes、
严格浏览器错误门、单根行情 SVG 与旧 D34 指南删除；OP1r Platform 代码锚点为
`43321bb`，readiness 修复 commits 为 `4e7c2c4`、`26176f4`、`3d87e9d`。
完整集成与测试见现行计划 §13.35–§13.39、当前独立收据和两仓
`artifacts/overnight-repair-op45/PROGRESS.md`。

2026-08-27 后续收口把 Hermes 进度移到对话内的 Hermes 头像后，加入不确定进度条；
桌面聊天栏可拖拽或用键盘在 320–720px 调整。会话列表隐藏空会话、`web_` 和 Discord
传输前缀。未指定数据源的“我的持仓/资金/模拟仓”改读 USD Platform `default`
模拟账户；Longbridge 只在明确指定时使用。同日 d489 缺失的 canonical 分配事件已在
备份后用唯一 correction 追加，经济状态 SHA 和现金未变，integrity 恢复 `in_sync`。
完整代码、数据、测试和未覆盖边界见
[独立收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-27-paper-activation-hermes-ux.md)和现行计划 §13.38。

2026-08-28 真实浏览器测试随后闭合了前述未覆盖项：Hermes managed Session 实际发送
账户问题并展示排队、工具、生成回复与成功终态；错误 file account 读数被 HQA
`d51e376` 改为 canonical loopback snapshot，最终回答 USD / 1,000,000 /
[私有金额省略]。Platform `9d0efee`/`b0615fd` 同时闭合 composer deadline、
模拟账户即时状态、旧术语、当日 blocked 口径和期权输入刷新。见 §13.39 与
[2026-08-28 收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-28-browser-workflows.md)。

以下按日期保留历史脉络；旧 PID、live 数字、路由和 NEXT 只代表当时现场。

2026-08-16 主循环收口（现行计划 §5「每日观察驱动」）：值班组合风险改读与晨报同一本
Postgres canonical 账（backend `/api/paper/account/snapshot`，loopback fail-closed），
CLI 文件账降级为账本分裂探针，分裂即 degraded；live 旧 D-33/D-34 自动厂已停
（worker/factor-automation/auto-land 三个开关 + mandate revoke），4 个旧 canary 仓
停为化石并在远程账 `fossils` 可见（`not_book_bound`，不计 hung/官方观察）；
ops digest 默认武装 loopback 账本核验（拒未自报种子/假 digest/未挂仓）。观察日等 live
明文挂上后由独立的 `com.aiquant.d34-paper-cycle`（未加载模板，与 mandate 解耦）驱动。

纸面与实盘切开、`live_trading_enabled=false`、公开 composer 关闭，这些红线还在。  
不要用 soak `1/10` 或旧 audit 里的 PID/commit 当 NEXT。

2026-08-17 Phase B 六片全部落地（现行计划 §4，一片一次 /quant-goal）：
R1 trials 台账 + DSR 准入（curve-fit 幸存者不得挂上）；R2 论文复现窗口截止发表日；
R3 paper 与回测同成本（1bp+5bp，实弹往返收据）；R4 因子相关去重（>0.7 拒）；
R5 评价补强（sortino/calmar、ICIR/IC 衰减、2× 成本裁决）；R6 宇宙 PIT 基建 +
95 只 nasdaq100-core 扩容重跑（静态快照，标注研究结论）。S 系列减法仍等主人逐项授权。

2026-08-17 独立审计对账（平台 `bc7972f`）：R1 的 d34 台账臂带出生缺陷
（`TrialsLedger` 未导入，成功实验即 NameError，pytest 从未全绿）；R5 的 2×
成本闸当时在真实路径不可达（无 turnover 来源）；R6 的 trial 未记
`universe_snapshot_digest`、PIT 无生产接线。`bc7972f` 当时接通 digest 与生产路径；
实际命中 snapshot 的 `as_of/note/membership_mode` 身份在 2026-08-31 由 Platform
`6e1c087` 补齐，未改写或重跑当时的 R6 收据。
两笔收据**未复现**：R3「SPY 往返 776.7282/775.9518」（两仓账户零成交、无产物）、
R5「sortino 3.135/calmar 2.856」与「95 只重跑实测 sortino 2.055/calmar 2.554」均
**转述未落账**（OP0m：checkout `data/trials/trials.jsonl` 11 行、镜像 1 行均无
sortino/calmar 字段或这两对数字；无运行产物锚点=未发生）。
R6 收据独立重跑**逐位复现**（trial 幂等去重证明，sharpe 1.2976/ret 43.58%/dd 31.61%）。
R1「DSR=0」实测 0.314（拒收成立，数字系转述）。后续收据须附 pytest 摘要行原文
与 trial/run 锚点，无锚点的数字一律当未发生。

2026-08-17 审计后收口（平台 `9a838a5`、`5f427b4`）：测试套件回到可判定的
**0 failed**（3262 passed / 8 xfail 显式隔离——18 个测试漏到活栈 `.env` 状态、
2 个 TTL 定时炸弹、1 个 footer 字段漂移、8 个未实现的桌面导航契约、1 个
response 组件缺失，均已修复或显式标注）；四条计费路径（引擎/纸面/挂闸/d34
replay）同读 `PaperAccountSettings`；因子去重按**日历日对齐**（阈值 0.7 未动）。
首个真实 d34 派单已入队（mandate `mandate-df10922e`，[私有金额省略]/4 标的/paper-only，
停在已验证候选），研究窗口为北京时间**周二至周六** ≥06:00。该作业是并行证据，
不是现行 DH 计划的闸；DH 片自身不得改账。`hung_count` 仍为 0。

2026-08-17 接班现行计划为桌面诚实 + 值班盯盘（DH0–DH4）：空账时说真话，
值班首页画真 Futu SPY/QQQ/SOXX，不 mock 已挂仓。S 系列条款原样继承，仍须
逐项明文授权。`coo-unify` 现并会冲掉 Phase B，S1 不做。
DH0–DH4 已交收据（历史计划 §9–§12）。2026-08-18 周二作业终态 `d34_docker_failed`（`job-3f105bc5`），未 hang。D1–D4 史实见 recovery 计划。首航 V1–V3 已进平台 `575f7f1`。现行计划 W1–W4 已收口：宿主 trial 落账 + `job-2275084d` 补录；`mandate-5eeaad5c` revoked；明文挂上 `artifact-d489583fb04bdc04` → `private-identifier-001`；`com.aiquant.d34-paper-cycle` 已 load。live book **hung 1 / verified 1 / fossil 4**。旧候选 `artifact-a604ad9ad2792c32` 只读审计在现行计划 §9.2，未挂。

2026-08-19 观察日首夜核查（现行计划 §9.6）：2026-08-18 22:25 首个观察日**没有跑**——机器当时关机（03:44 才开机），launchd 对关机错过的日历任务不补跑。**不手搓补跑**。同夜 `hqa-options-collect` 开机后 03:46 补跑并写入镜像。

2026-08-19 O1–O4 已收口（历史计划 §7/§10）：干跑零写盘、排程改为 **06:15 周二–周六 + 22:25 周一–周六**、值班显示「昨日观察：缺席（未运行）」、模拟 tab 当时诚实空态「已挂 1 条 · 观察日 0 · 等第一个观察夜」。

2026-08-19 11:39 Phase 0 开工准入通过并接班 OP 系列。镜像与平台主 checkout 当时同在 `caa9930`。live book 仍 **hung 1 / verified 1 / fossil 4**。`com.aiquant.d34-paper-cycle` 已 load；06:15 自然触发（`runs=1` last exit 0；1 signal / 1 execution created / 0 filled），未 kickstart。下一次自然触发是 **2026-08-19 22:25**（机器须在线）。不碰 paper-cycle 执行路径。

2026-08-19 OP0a/OP0b 已交收据（现行计划 §13.1–13.2）：`min_score` 150→71 并绑定 `radar.global_score.seller_composite_v1`；聊天欢迎语删掉「同一条输入派研究或挂仓」。
2026-08-19 OP0a-2 已交收据（§13.3）：`OPTIONS_SCAN_DIR` 改指镜像；旧量表 739 行拒收；补录 08-18 共 56 条 `not_actionable`。
2026-08-19 OP0c/OP0d 已交收据（§13.4–13.5）。OP0i/OP0f/OP0e/OP0m 已交收据（§13.6–13.9）。
2026-08-20–21 OP0n F1–F4 已完成实现并 **READY_FOR_REVIEW，不是 SEALED**（§13.18–13.21）。F3 `ed7efb9` 误封口修复后又以 `10e3bce` 封住通用 resume 绕过；F4 `33ed645` 已撤销 `hang_if_pass` 快捷语义、禁止 POST 盲重试、诚实显示 `book_only` 与 `data_unavailable`。F4 门为 178 个 Python 聚焦测试、18 个前端测试、Ruff/ESLint/API 类型与独立复核；镜像已部署并 build 31/31。live d489 的 canonical 分账户仍精确多 `[私有金额省略]`（sleeve 层 partition gap）；文件账与 canonical 的现金差实际为 `[私有金额省略]`（文件账从未记录任何历史成交、7 笔 fill 全缺），只读且不修，正式修账另授权。主人已授权迁移旧快捷语义测试，原 BLOCKED 冲突已 resolved。

2026-08-21 OP1 期权推荐实现已以平台 `dfcd6e9` 部署，状态是
**READY_FOR_REVIEW，不是 SEALED**（§13.22）。34 个策展 ticker（含真实
`BRK.B`）、Futu-only 唯一日 IVR、事件/流动性/正超额 EV 硬门、全量后
Top20、快照反篡改复算与只读页面已落地。真 Futu 隔离扫描为
`34 scanned / 0 failed / 0 recommendations`：IVR 冷启动并非「只有一天」——
Futu-only IV 历史自 2026-07-27 起累积，0 推荐系「未满 30 样本」
（min_samples=30）诚实排除，没有 sample 充当推荐。**2026-08-23 校准：本段原写
「约 24/30，AAPL 24 行 / NVDA 22 行，截至 08-20」系误记——镜像实测 legacy
单合约量表 123 只，AAPL 14 / NVDA 13 个唯一 run_date（2026-07-27…08-22）。
且 collect 调度已不在 crontab（实测为空），累积处于暂停；正式 IVR 量表已切换为
`atm30_straddle_iv_v1`，legacy 历史保留在盘但不迁移、不计入新量表（两种量纲，
迁移即伪标注）。新量表待部署后从零累积，跨阈约需 30 个美股交易日，不是
「数日」。**live 旧快照缺 v1 合同，API 会显式
`legacy_snapshot_contract / unavailable`，不伪装成新推荐。HQA wrapper 已安装，
既有 `hqa-options-collect` 只改 schedule 为 `0 23 * * 1-6`；未手工运行任务。
**没有自动 NEXT；等主人审核，不自行进入 OP2–OP5。**

2026-08-22 overnight Task0 / Stage1–3 已在两座隔离 worktree 完成实现并
**READY_FOR_REVIEW，不是 SEALED**（现行计划 §13.24；Platform `b52d18c`，
HQA `39ce7e4`）。§13.23 的「过了就挂」P6 在该批被实现性删除（§13.24 Stage1），
主人授权为 2026-08-23 裁决（§13.26；本段原写「已被主人终态裁决覆盖」系 08-22
误记，当时该裁决尚不存在）：`hang_if_pass` / `hang_preauthorization` 从生产与
wire 删除；研究只到 verified，GET/book/request 全部纯读。聊天缺 note/formula/ordered universe 时同聊追问且 0 入队；
材料充分时稳定生成一个 operation/job，D34 终态把结构化结果投影回原
`hermes_session_id` 并登记 verified candidate。只有 `/library` 的 owner/CSRF、
digest-bound 点击能创建固定 `$10,000` sleeve，hermetic 证据为 `0 → 1 → 1`。
同批完成 OP2 卖方筛选与 OP3 买方助手真实 IVR/HV/ATM 输入接线；完整收据、一次
只读 Futu cache 意外及未覆盖边界见 §13.24 与两仓 `artifacts/overnight-plan/`。
本批未 push、ff、部署、重启、运行真实研究/Futu/paper-cycle、改 live/DB/cron/正式账。

2026-08-23 retirement + unique-chain final repair 见历史收据 §13.27。Platform
commits：`0bddddf`、`417be6d`、`97f4d69`、`ac3f8b7`、`c9cd43b`；HQA commits：
`486465d`、`320ed2a`、`582e2a9`、`8b36afc`。最终机器门为 Platform 183 passed /
9 deselected、HQA 产品门 207 passed、frontend 535 passed、build 23/23、隔离
browser 17 passed。其后的 2026-08-24 窄修已在 §13.28 修复该批 HQA
canonical-manifest drift 与 health schema；两仓仍只报 READY_FOR_REVIEW，没有
deploy/push/ff/live 动作。

2026-08-23 F1–F7 修复批见现行计划 §13.26。主人当日裁决（逐字）：「我就是让
整个删了，不需要，因为目标是全自动」——「过了就挂」预授权不留替代设计。
Platform commits：`3168630`（research digest 宿主/容器一致）、`1b15660`（F3
research-worker 安装器，退役旧 label）、`c952b86`（F4 paper-cycle 崩溃/信号
必落失败收据）、`a722ed2`（F5 screener 评级硬拒 stale quote）、`9ad5f83`
（行为化全量测试定位并修复三处既有漂移 + FTConsoleLog 卫语句排序 flake，
平台全量回到 3986 tests / 仅 3 个环境性失败）；HQA commit
`136343e`（F6 options-collect LaunchAgent 模板+安装器）。F2 结论为不写代码
（legacy 单合约 IV 与 `atm30_straddle_iv_v1` 是两种量纲，不迁移）。IVR 口径
校准见上方 OP1 段内嵌注记。两个 LaunchAgent 安装器均已就绪但**未 load**，
等主人显式执行；仍只报 READY_FOR_REVIEW，无 deploy/push/ff/load。

## 其他文档怎么读

| 要干什么 | 读这份 |
|---|---|
| 当前交接 | [`plans/2026-09-14-alpha-research-reset.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md) §12 与 [Phase2实施收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-20-phase2-implementation.md)；实现、隔离证据和运行采用分开 |
| 真实浏览器工作流收据 | [`receipts/2026-08-28-browser-workflows.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-28-browser-workflows.md) |
| 模拟运行、Hermes 侧栏与币种收据 | [`receipts/2026-08-27-paper-activation-hermes-ux.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-27-paper-activation-hermes-ux.md) |
| 期权推荐怎么自动/手动更新与排障 | [`runbooks/options-recommendations.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/options-recommendations.md) |
| 本次期权推荐代码与数据收据 | [`receipts/2026-08-26-options-recommendations.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-26-options-recommendations.md) |
| Platform 期权推荐产品指南 | [`${HOME}/programs/ai-quant-platform/docs/guides/options-recommendations.md`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/guides/options-recommendations.md) |
| 本机栈怎么起停 | [`${HOME}/programs/ai-quant-platform/docs/runbooks/agent-v0-2-local-stack.md`](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/runbooks/agent-v0-2-local-stack.md) |
| 本地 workflow authority 运维 | [`runbooks/agent-v0-2-v3-authorities.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/agent-v0-2-v3-authorities.md) |
| Hermes skills 源码 | [`../skills/hermes/hqa-quant/SKILL.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/skills/hermes/hqa-quant/SKILL.md)、[`../skills/hermes/hqa-research-task/SKILL.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/skills/hermes/hqa-research-task/SKILL.md)；`d51e376` 的 canonical 账户 wrapper 已由 `bash scripts/install.sh` 发布到 Hermes，边界见本次收据 |
| 模拟盘/回测/因子实验室怎么用 | Platform [`${HOME}/programs/ai-quant-platform/docs/guides/`](https://github.com/YIBOWAY/ai-quant-platform/tree/main/docs/guides) |
| 当时为什么这样建 | 下面「历史索引」。这些目录整体按历史证据分类，**不要按未完成方框续写** |

### 文档分类

| 路径 | 权威级别 |
|---|---|
| `AGENTS.md`、本页、唯一现行计划 | 当前规则、入口与接班权威；三者有冲突时先核代码/runtime，再就地修正 |
| `docs/runbooks/` 中未盖历史印的 runbook | 当前本机操作说明；命令执行前仍核 source/install/runtime 身份 |
| `skills/hermes/**/SKILL.md` | Hermes skill 源码；仓库内容改动后须 `bash scripts/install.sh` 才发布，安装身份与 hash 见绑定收据 |
| `docs/receipts/`、`artifacts/**/*.md` | 绑定日期/commit/产物的收据证据；不是永久 runtime 状态或 NEXT |
| `.superpowers/sdd/*.md` | 施工 brief、评审与阶段报告；保留审计脉络，不是现行 authority、产品合同或任务队列 |
| `docs/audits/`、`docs/contracts/`、`docs/design/`、`docs/superpowers/` | dated 审计/合同/设计史；本页目录级分类覆盖正文中的旧“当前”措辞，高风险页另有页首冻结印 |

除 `plans/2026-09-14-alpha-research-reset.md` 外，`docs/plans/` 全部是 dated evidence、
不是 NEXT。本页目录级分类覆盖旧正文里的 checkbox、「本文现行」「更新本文」或执行
提示；只保留用于解释当时设计与收据，不得据此施工。

### 历史索引（证据，不是队列）

| 旧名 | 文件 | 现在只当 |
|---|---|---|
| 首挂与观察日 | [`plans/2026-08-18-first-hang-and-observation.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-first-hang-and-observation.md) | W1–W4 / O1–O4 史实；§1/§2/§3/§4 原文已继承进现行计划 |
| d34 首航 | [`plans/2026-08-18-d34-first-voyage.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-d34-first-voyage.md) | E0–E3 / V1–V3 史实；代理、mandate #3、`job-2275084d` 止步已验证候选 |
| d34 容器复活 + 数据管道归位 | [`plans/2026-08-18-d34-container-recovery.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-d34-container-recovery.md) | D1–D4 史实；失败流落盘、placeholder key、租约写销、collect 归位 |
| 桌面诚实 + 值班盯盘 | [`plans/2026-08-17-desk-honesty-and-watch.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-17-desk-honesty-and-watch.md) | DH0–DH4 史实；§1/§2/§5/§6 原文已继承进现行计划 |
| 统计严谨与减法 Phase B | [`plans/2026-08-16-statistical-rigor.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-16-statistical-rigor.md) | R1–R6 史实；§2 观察日/化石与 §5 S 系列原文已继承进 DH 再进现行计划 |
| 个人助手收口（五件事/三本账/观察驱动） | [`plans/2026-08-13-personal-quant-assistant.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-13-personal-quant-assistant.md) | 收口史实 + §5「每日观察驱动」规范的来源（语义已继承进现行计划 §2） |
| 决策台账 D-1…D-33 | [`design/2026-07-01-roadmap-phases-0b-4.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/design/2026-07-01-roadmap-phases-0b-4.md) | 当时的决策记录 |
| 论文自动 paper | [`plans/2026-08-10-full-automation-paper-path.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-10-full-automation-paper-path.md) | 研究账来源之一的实现记录 |
| 双引擎 Mandate | [`plans/2026-08-11-d34-mandate-dual-engine-paper.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-11-d34-mandate-dual-engine-paper.md) | 研究账来源之二的实现记录 |
| Agent v0.2 Web Chat | [`superpowers/plans/2026-07-16-agent-v0-2-full-hermes-web-chat.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/superpowers/plans/2026-07-16-agent-v0-2-full-hermes-web-chat.md) | 公开 Chat 方向，现行计划明确不做 NEXT |
| 工作台设计 | [`superpowers/specs/2026-07-13-hermes-unified-research-workbench-design.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/superpowers/specs/2026-07-13-hermes-unified-research-workbench-design.md) | `/hermes` 首页来源 |
| 9A–9H | [`superpowers/plans/2026-07-10-phase-1a-4-v2.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/superpowers/plans/2026-07-10-phase-1a-4-v2.md) | 已交付 |
| quark | [`superpowers/specs/2026-08-10-quark-program-integration-design.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/superpowers/specs/2026-08-10-quark-program-integration-design.md) | P1 已交付；P2/P3 不是助手主线 |
| AlphaZeroBeta | [`audits/2026-07-31-alphazerobeta-paper-research-web-e2e.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-07-31-alphazerobeta-paper-research-web-e2e.md) | paper intake 未接受；模型散文 ≠ 收据 |
| 手工 Scene-B | Wave 2 / Gate 3 记录 | 旧 promotion/live 资格仍走 Gate 1/2/3；paper `verify-from-registered` 实现证据见 §13.29 |
| 平台 Phase 15 | 平台 `docs/phases/phase_15_iteration_roadmap.md` | 素材，不是路线图 |

`docs/audits/`、`docs/contracts/`、`docs/design/`、`docs/superpowers/` 里其余 dated 文件
都是交付/设计证据。
新会话禁止从它们的 checkbox 推断当前工作。

# 09-25 Phase2补齐与有限Phase3真实研究

状态：PARTIAL。本轮确定的修复、真实研究、贡献面板与本地发布已完成；限定资格规则已装正式入口，正式分级激活、联合cluster统计和alpha尚未成立。没有以漂亮收益或独家因子作为验收门槛，也没有宣布Phase2整体完成。

## 本轮范围与事前约束

主人09-25明确授权按建议继续：寻找合适的单因子/组合，完成真实回测，只有满足当前证据和准入的新版本进入模拟。沿用原阈值/成本/自然周期/只本地发布，不推远端、不重投旧失败或批量启用旧仓。旧WIP保留，当前基线HQA d3a396b/Platform4a267d44。
本轮完成固定ETF研究、81项原因子多重性派生、确定性贡献面板、新窗口资格与身份/增量/回传修复；原OSAP和云端目标同步按实际完成层分别记。

## 已完成研究：ETF家族B

预注册在任何新组合收益计算前落盘，固定10 ETF、3候选、3档成本、发展/验证/历史复核区间，SHA4434c18ebf46c40df2e0546d0986f9c36b0dbd306384d9bdb87740e9c77b2bf2。
目标权重逐资产≤25%、总暴露≤1、预测年波动≤10%且只缩仓；均不保证未来每天实现同一数值。
真实Futu QFQ共29370行、0缺日；复用5只旧冻结输入，只取批准的5只全历史到隔离缓存。

| 方案（1bp佣金+5bp滑点） | 年化收益 | Sharpe | 最大回撤 | 本轮结论 |
|---|---:|---:|---:|---|
| 12–1月动量 |4.4106%|0.5497|17.2104%|固定假设归档|
| 10月均线 |5.1874%|0.7054|14.7766%|固定假设归档|
| 动量+均线 |5.4635%|0.7370|12.7049%|固定假设归档|
| 同池月度等权基准 |7.5594%|0.7140|22.2821%|比较基准|
| SPY买持基准 |14.6049%|0.8116|33.7174%|比较基准|

全部9单元及3个固定分区完整保留，主检验Holm p均1。较低回撤和历史正收益不等于增量alpha；组合的同池β调整alpha年化约2.10%，t≈1.22、配对Sharpe改善区间跨0，仍不足以确认优势。没有事后改基准或筛掉失败分区。
现阶段只是历史研究，QFQ分红再投资边界保留。后续三个基础成本方案各实际完成一次Qlib保存目标权重复放，原ComparisonPolicy全部通过；逐笔日期/标的/方向一致，最大每日NAV差小于$0.018。这只验证给定目标持仓后的执行核算，不证明独立选股/风险权重算法，也不改变预注册拒绝。ERC仍无正式执行定义支持，结果没有取得模拟资金资格。
最终有效产物run-v3，之前数值求解失败与技术重放保留；独立核验315条信号、9组逐笔持仓现金/费用、78 SHA均通过，最大会计误差5.83e-11。

[真实冻结回测曲线（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

## 已完成的因子多重性派生

固定27对象×3期限=81全族，原方向只应用一次；主统计是Pearson IC，非RankIC。事前固定Holm .05主/BY .05辅助，未知不缩分母。Holm留下3格、BY留下1格，都来自同一个已有liquidity因子；不是多个新alpha。
原卡/输入全SHA不变，侧车与SciPy独立核对最大差1.11e-16。cluster/行业中性/RankIC推断仍标未评并列所需原始贡献面板等，未将HAC改名充当cluster。

## 逐股票贡献面板已补齐，联合cluster统计未关闭

新增 `factor_contributions.py`只承载纯面板与配准；`rebuild_factor_contributions.py`调用固定55f836原loader/因子/标签函数，逐因子/期限派生并核回原卡，不重新运行27卡或参与准入。事前固定momentum h1先试，再全81片，原447源码/1368唯一输入/10原产物SHA始终未变。

81片已全部退出0并独立验收：主面板93,900,609行，另保存MACD 1,087个原未观察信号×3期限=3,261行旁表，完整覆盖93,903,870个因子值×期限行；有效标签93,743,067与原coverage一致。Pearson/RankIC最大差6.66e-16/3.33e-16，231数据文件共1,735,240,054字节全部SHA复核。最终剩余阶段276.467秒、峰值约2.57GiB。

原v1在MACD处因新增等长断言过严而停止，失败保留。原EMA会在缺信号日价格观察时延续数值，原inner join本就不纳入这些点；v2严格证明matched恰等于原observed_mask、matched+unmatched完整覆盖原raw，保留旁表而不放回IC。未知丢行/值变化仍拒绝。前12片保存真实v1身份和字节，69片为v2；没有重贴旧生成器摘要。

index SHA bc37745cc134d3e0e0c63c1c3d3c98e7aa160163023b16fb5363504c013e95d8，末尾完整性验证SHA0e5d7238ebc53c8f01941e0a29687c707ac92c9063a034e7d74f939b7ca58722。见[面板说明（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)和[独立验收（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

联合实体/持续时间cluster SE仍null/not_evaluated：逐期Pearson影响值直接按日期求和会退化，普通双簇独立假设又不足以处理重叠标签和共同持续冲击。发行人簇完整性、推断对象及联合非线性/重采样适用性和有限样本oracle仍须解决。现有输入足够完成面板，不能再称缺面板是外部阻断；也不能把此次面板完成冒充统计估计完成。方法与具体下一步见[method-design.md（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 原OSAP数据进展

Accruals/AssetGrowth/Mom12m已完整下载343317420字节、10305049股票月行，0重复主键。Accruals有48无穷值，两个财务特征各28个晚于当前月份的记录；原件原样隔离，版本/月份含义待查。
本轮没有取得同证券下月收益、退市收益与点时身份映射，不能完成原OSAP IC/分层复算。只关闭“原信号完整文件未取得”这一部分，T2.7整体仍partial。
来源及结构检查见[evidence/osap（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 当前资格与真实发布

两处真缺口已修：增量失败与数据身份不可核验分离，失败仍T0/拒绝资金；旧仓当前baseline以完整语义和原target/sourceSHA绑定，不能要求当前源码digest等于旧digest。
09-24固定24股+SPY共73725行/2949历史日/2194评价日，旧09-18资格不变；新增范围不覆盖未来日期。初轮review来源失配的attempt-0uzxoad1与runtime270822结果均保留。

最终attempt-uj92_o_6在12:03:02–12:15:51 +08完成，代码身份3845ee5142db1c0bd0a05ee78b9718a79811b65ce97881a7847452961d536ce0。完整复制90条正式试验及其源文件，隔离后仍90条；实际同族89、当前对照仓2。最终代码重新计算完整500门，500可评/0未知/0误通过，95%误通过率上界0.597355%。该校准仍使用冻结历史39族，明确不声称它是当前89族总体的已测误通过率；当前阶段另绑定完整当下账。

并列两版本及后继两版本的review/data/consumer全部passed；隔离阶段实际activated，后继原生authoritative作业completed，但四版本全部T0、0资金、无账户/仓目录。completed只是处理完成：基线DSR失败，增强版同时增量失败、集中度/DSR/回撤拒绝，不等于候选通过。完整原件路径/SHA见[current-owner-final-compact.json（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

Platform本地提交及镜像为cd8cc2501304dde98a26bc0eae167b681de224c8；12:19:36 +08通过现有launchd仅重载backend，PID45769→86776、cwd在镜像、health=ok。前端本轮未改/未重建/未重启。正式policy及镜像两个已有CSV字节未变，当次重载时正式recipes/activation均缺，后续recipe安装见下段；AUTHORITATIVE_ENABLED=False。旧Grok仓仍版本失配、现金[私有金额省略]、0成交。

12:42 +08已将同一实证recipe-v2按worker→queue非阻塞锁、owner-only原子写入正式入口，保存回读与源文件SHA均为a2f4fa97…；当时55作业全部终态，policy/试验账/book逐字节不变。没有复制隔离registry或activation，没有手工触发自然作业。今天相同冻结范围的后续自然任务可以请求资格生产，实际采用仍待自然证据；其它输入/未来日期保持拒绝。安装第一次前置检查将原policy省略的默认admission_mode当成显式字段读取而停止，0写入；第二次使用既有canonical parser确认parallel后完成，没有补写policy字段。

发布前后账户13处只读时间戳变化（各持仓行情时间及对账checked_at），其余所有字段、资金数值、仓位、挂单相同；旧Grok的sleeve/lots/signals/executions逐字段相同。第一次对整个动态快照做相等比较失败如实保留，进一步逐叶核对没有经济变化。未手工研究或模拟周期、未推远端、未做正式迁移/配资。

## 完整资格的回传边界修复及最终版本

同一真实owner的完整show达到2,746,231字节，超过可选HQA研究次数协调器的2MiB上限。Platform新增`show ID --compact`，先执行原show的原件诊断，再保留原身份、状态、验证SHA和真实diagnostics；HQA只读show调用使用该投影并严格核标记。完整show、2MiB/180s保护、未知状态不变。

真实跨仓读取缩至2390字节，1703原件SHA不变。Platform提交650caecb、HQA提交9e26487均已ff到镜像；随后安装态HQA helper→既有wrapper→镜像Platform正式旧job只读smoke返回2351字节、原failed/身份/SHA不变，未提交或改写作业。HQA镜像同时快进了此前已提交的研究交付/次数计数修复，实际三个相关文件的55项回归已按镜像模块运行通过。

最终Platform源码/镜像为75501dd9e81790466976f8922336ebc343f8076e（包含贡献面板三个新研究文件）；HQA产品提交/镜像为9e26487be08099103bc450ea7254d0aa3d3a37c2，之后的本轮文档提交不改变产品代码。全部新增CLI/离线研究文件未改变核心3845身份，backend仍使用已重载的同一核心。HQA helper按调用启动，无需重启Hermes。无远端推送。

## 云端与文档

正式队列11:04快照55=1历史完成/54拒绝，09-25晨间Grok旧仓仍source_mismatch、0成交。原队列继续。
本地续研/日结已追加09-25目标：公开已有方法同样可研究、先冻结完整实验、不以每15分钟新增公式为成绩、与本机ETF实验避免重复。Computer Use原生管道启动失败；Chrome亦在已安装启用扩展/正确host manifest、按支持流程重开一次空白窗口后仍无可用连接。云端保存回读未完成，例程没有被本轮停用或重建。机器可读capabilities新增research_guidance已通过安装入口实际回读owner-2026-09-25；这不证明Grok自然读取或云端持久提示词已更新。

## 检查与证据

研究链独立审阅限定本轮差异：ETF+多重统计35项反例通过；初版资格增量/替换22项独立反例通过；主资格实现116项相关回归通过。新增09-24资格接线另验，不拿这些数目代替后续检查。
最终版聚焦46 passed in1.92s；同次真实隔离PostgreSQL固定消费者225 passed/0skip；主Agent模拟指纹/桥接/信号60 tests/0fail/0error/0skip、123.310s，日志/XML保留。ETF11、推断24、贡献面板23、Platform compact 5、HQA部署涉及路径55项最终通过，相关Ruff通过。HQA首次镜像测试4 failed/51 passed，原因是默认测试临时目录位于受保护的正式data父目录；改为显式主checkout下的隔离basetemp后55 passed in0.09s，未改代码或断言，首轮log/XML保留。范围有重叠不求和，未声称全仓全套。09-25没有前端修改；09-23已有页面证据继续有效，未冒称今天完成新浏览器验收。

所有结果、原件SHA、失败与运行记录见[evidence/phase3-research-20260925（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 修改文件与续接

Platform三次本地提交cd8cc250、650caecb、75501dd9，共25个源码/测试文件；涉及admission身份/增量/资格、有限新dataset、intake只读投影、factor_inference、factor_contributions及ETF/当前owner复现脚本。HQA产品修改仅research_compute_budget_cli.py与对应新测试，其余为当前计划/进度/本收据/研究指南和本地提示词。完整文件表见[evidence/changed-files.txt（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

原两份提示词有09-23既有WIP，本轮只追加/更新自己的09-25段；保留为工作区文件，未将他人未提交内容混入本轮产品提交。原审计与旧evidence WIP完整保留。大原件留本机并登记SHA，不批量入Git。

剩余事项以[BLOCKED.md](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)为准：自然新任务的限定资格采用、正式阶段/资金激活、未来输入资格、旧Grok合格版本替换、联合cluster/行业等统计、原OSAP收益及身份数据、云端保存与自然日结。不得以当前T0、500对照或历史正收益关闭这些项。

归档格式说明：原始失败log/XML含执行器自身输出的行尾空格，按原字节保留；整批`git diff --check`因此会对这些原件报空白提示。源码及手写文档的定向格式检查通过，未清洗失败证据来消除提示。

## 15:19云端恢复重试

主人报告浏览器已恢复后，重新核对了新插件版本26.917.71314；Chrome扩展启用/host配置检查正常，但当前会话发现列表仍为空。09-23实际操作证据明确是本机Grok Bot桌面应用；正确目标com.anysphere.sand的Computer Use调用仍返回native pipe startup failed。故当前真正待恢复的是原生桌面操作通道，之前仅要求恢复Browser的表述不够准确。两原任务的历史ID与12+12段源稿SHA已备好，但未保存云端、未改日程/启用。

15:19只读正式账仍55项、1历史完成/54质检拒绝，无pending；最近本地终态11:00:30。不把无新本地作业等同云端停跑。原始查询的SHA及当前阻断见[恢复记录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)，此追加不改变原研究/部署验收。

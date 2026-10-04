# 09-26继续Phase3：组合实验、统计内核与窗口阶段

状态：本批源码、真实组合实验、隔离单窗口阶段验证及本地发布完成；Phase2、Phase3整体仍PARTIAL。主人明确要求继续Phase3并协助Grok寻找合适的单因子/组合。本轮主动实施组合层和真实固定实验，同时补齐其模拟接入所需的窗口阶段；不等待Grok替代本地验证，不宣布Phase2已完成。

基线Platform5433ceb4/HQAe6ab1d7，原两routine源稿WIP完整保留。最小原入口 `test_fingerprint_grading.py + test_definition_paper_bridge.py` 本次实跑50通过、0跳过、123.188秒。

## T3.4组合层与真实结果

新增 `portfolio/combiner.py`，接收完整、已知时间明确的252期组件收益，生成固定等权或等风险配置；同一证券的目标先合并，再由原BacktestEngine执行订单、成交及费用。移除某组件时，其配置转现金，其余组件不重新优化。配置上限只削减、不回填；零方差或ERC不收敛明确失败，不换成另一个配置方法。ERC薄层复用原ETF脚本，未改原函数或原冻结实验。

组合增量复用现有主动指标与配对区间，不把原记分卡50/50多空腿的指标改名为Numerai MPC。独立审核发现初版可接受无买入记录的额外持仓、以及365/252年化不一致；新增四反例先红后修。现已从零初始持仓累计真实成交，核回每日日末数量，拒绝不支持的非252配置。模块、driver及原ETF相关45项人工检查通过，原11个ETF测试不变。

在看到新组合结果前独占冻结完整计划，SHA `ab405b4a4e677dd2ee553e3e427a1c78f5559979f75a4dfb6baab280bc0ec4cc`；后续只追加主统计区间澄清，SHA `0879dad8dabdd744c43ce75e3825feacb45ec27bdd4999e5bdc97b7eda412f3b`，原计划字节未改。两种配置、三档成本、18个移除组件对照和6个参考全部预列。原三个ETF假设继续归档，这次是既有组件的组合层检验，不是新独家因子或旧失败重投。

真实输入来自原三组件cost1x净值和原105条信号，未重算原ETF信号；原收益历史只从2018开始，没有编造2015年组件收益来凑252期。评价固定2019-02-01至2026-09-08，1910个交易日、92个决策点；按真实XNYS日历收盘建模为已知时间，下一开盘执行。该时间是回顾性模型合同，不冒充当时已保存的PIT数据版本。

新driver一次运行run-v1退出0、8.884318秒，共30次真实引擎调用：6个完整组合、18个移除组件对照、6个参考；60条开始/完成记录、0失败、0越界调用。全部费用由最终合并组合收取一次，没有把组件费用再扣一遍。

| 全窗口，1bp+5bp | 年化收益 | Sharpe | 最大回撤 |
|---|---:|---:|---:|
| 三组件等权 |6.5317%|0.8900|13.7711%|
| 三组件按风险配置 |6.5143%|0.8883|13.8696%|
| 同池10ETF等权参考 |8.8288%|0.7978|22.2821%|

组合历史回撤较低、总收益也较低。预先固定的2025-01-01至2026-09-08主复核期，两组合相对同池等权的Holm校正p均1.0，配对Sharpe差区间分别[-0.2009,0.6113]、[-0.2032,0.6079]，仍不能确认稳定改善。六项移除组件并转零息现金的均值比较有较小p值，但同时减少了风险暴露，只能解释为保留该暴露相对现金的贡献，不能当超额alpha。

源代码、环境、23输入、两份计划前后完全一致。独立核282产物、184配置、736目标、20211订单、20206成交和395418持仓行，最大现金误差2.47e-10美元；120描述分区、120配对分区及8项固定主p/Holm复算一致。没有重跑引擎增加试验次数。

完整图、三档成本和限制见[组合报告（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)，原件索引见[run-v1-compact.json（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)（SHA9c9bd0c9…），[独立验收（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。Matplotlib仅通过临时隔离uv环境生成图，没有修改Platform/HQA运行venv。

T3.4仍PARTIAL：分档费率、最低手续费、容量/冲击及正式组合执行合同尚未完成。本报告不授予准入或资金；T3.5的实际对冲交易合同也没有被描述性β指标替代。

## T2.1统计计算部件

新增 `ic_weighted_functional.py`，实现同一逐期截面Pearson平均值的完整加权重算、实体/日期解析贡献、整实体历史及全实体同步时间块的重采样内核。原日期NaN槽位、缺席和标签保持；不在拼接行情上重新产生收益标签，不删除退化抽样再试到通过。

27项明确人工反例通过；root另用独立标量求和算法，在均衡、不等样本含空日期、同发行人多类别三个样例上核三种冻结扰动尺度，最大导数误差4.26e-10。所有输出为candidate_method_diagnostic，joint_cluster_se仍null；没有把实体/时间方差简单相加，没有运行市场SE或Monte Carlo覆盖校准，也没有重跑原81片面板。

这关闭的是计算内核缺口；联合抽样假设、非线性剩余项、有限样本覆盖和发行人身份仍按原标准待验。见[方法记录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)与[独立数值核对（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 单窗口AUTO阶段接线及真实失败

显式manifest/SHA选择一份已验证窗口，绑定owner、完整代码、真实价格、日历与交易规则。相同日期但历史价格字节改变仍拒绝；新日期或其它规则继续parallel研究，无旧窗口资金权。旧两个固定范围保持原行为，已安装stage不能静默轮换。

read_state只读元数据与摘要，重型验证在锁外；窗口、校准、PG原始执行与外层收据、资格注册原件均进入发布末尾和warm核对。SOURCEFalse与正式policy没有修改。

首轮共享路由把configured能力误当成真实已安装binding，导致30个旧资金/替换回归失败；改为读取实际unfiltered binding，旧测试断言未动，120项最终通过/0skip。核心b4ee下真实attempt-su02vt6_完成第一parallel作业：500真实对照全部可评/0未知/0放行，真实PG288通过，完整owner90→92、2peer，策略仍T0。

进入阶段登记时因 `activation_window_file_invalid` 停止，没有安装activation、没有后继作业或资金。根因是旧校准资料按现行消费合同保存了106个只读leaf aliases，新阶段收集器一概拒绝。原失败、500、PG及72件源码/测试压缩档全部保留。

修复仅针对当前recipe指定、已由consumer核验且匹配固定历史39族ledger/provenance的引用。阶段将同时绑定alias、真实目标、provenance及链接关系；其它源仍拒symlink。独立审又发现首次封存前同时改link与provenance、指向同字节副本的缺口，正在以既有provenance SHA额外钉住原身份。此pin已在277a和b4ee两轮的四份原始before/after记录及其manifest核到一致，不修改任何旧摘要或数据。新版本的真实阶段结果仍待后续收据，不能用b4ee结果直接换版本。

## 家族C数据前置

只读核696份原行情及元数据，前后SHA一致。236份Tiingo保留raw与adjusted价格/量；460份Futu只保存QFQ价量，缺raw价格和turnover。不能把两种量直接混为同口径美元流动性。旧25标的对照中AAPL拆股前QFQ量恰为raw量4倍，跨源也并非完全一致。

原WREV5 h5已有447标签缺项（entry80、exit367，76实体），它们不是未来周频策略的447笔失败成交，也不能据此提前筛掉未来缺价持仓。完整字段清单、原件和最小补数合同见[家族C数据前置（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。T1.3/T1.4门槛、分母、窗口与原结论不改。

按A5另冻AAPL/MSFT两个窗口、4个NONE/RTH历史请求做小样，仅验证字段及拆股/2015边界，不算收益/ADV。已返回230行、4个ret均0，quota前后used534/remaining466、不增加新标的额度。原捕获程序因导入期间一次被阻止的子进程尝试而标blocked/exit1，原件保留；数据只读审查与程序状态分开。

字段审查发现2015-10-12前turnover为0；之后本小样有正值，但AAPL77/77、MSFT76/77条turnover/volume超出返回日高低范围，尚需解释其历史口径；2020窗口则在范围内。NONE下AAPL拆股前volume与Tiingo raw一致，确实解决了这一个量尺度问题，仍不足以认证全池native美元成交额。没有缩放修正、补零、扩大请求或把小样变成全池通过。

## 云端与待完成层

本次Computer Use正确目标com.anysphere.sand再次出现native pipe startup failed，重建node工具会话后仍失败，没有本轮云端写入；这不能据以判断Grok停跑。上轮已保存并核验的原任务、15:15自然文件采用与署名更正保持，不覆盖回旧暂停版本。

本轮继续独立本地研究和数据建设；正式资金、自然新资格、旧Grok合格替换与成交仍须各自真实证据。阶段修复完成后的source/隔离/发布结果将单独追加。其余Phase3任务不能借本次组合报告或人工统计内核宣布完成。

## d182最终真实阶段结果

最终核心 `d182b4372bdba71c965bffaa32e5246bd545bb7e1b769187da434426d1d90d7f` 已通过135项相关回归及alias增量独立复核。provenance原SHA固定为3f1ace1d…，合法106个引用保留三端文件及关系，改指向同字节副本也拒绝。b4ee失败原件与13961被独立审指出的中间缺口均保留，未改旧冻结数据求通过。

第二次真实run `attempt-y2rdxjt1` 在17:49:03至18:05:09 +08完成，约965.835秒、退出0：先原生parallel研究，再真实单窗口stage登记，再后继原生authoritative研究。当前源码重新生产完整500对照/冷审/统计门，500可评、0未知、0放行；真实PostgreSQL消费者303通过/0跳过。没有借用b4ee的资格结果。

| 执行层 | 实际结果 |
|---|---|
| 首parallel作业 | failed终态；两侧双引擎与三资格通过，策略均T0 |
| 明确窗口stage | 在此隔离owner真实activated；资金授权仍False |
| 后继原生协议 | 真实authoritative绑定同一window；job completed/unfunded_record |
| 后继策略 | baseline和augmented仍T0；DSR与原增量/集中度/回撤拒绝保留 |
| 试验记录 | 完整原90条→首作业92条→stage92条→后继92条；同经济输入由原logical trial规则去重，四份真实validation及两个job都保留，不谎报94 |
| 资金与来源 | SOURCEFalse、配资0、provider新请求0、forbidden_calls为空；正式账/旧原件/源码前后同SHA |

原始receipt SHA `5536a21031e3a6c2b096b2fa8026e14d9a344eb82a7985cb69551707f9dc4be5`。这证明单窗口阶段与后续协议接通，不能将隔离activated或后继completed写成策略通过、正式启用或实际成交。正式owner仍缺当前代码的自然parallel集合，不能搬运这份隔离stage；每日自动轮换多个资金窗口也不是本次单窗口实现的已完成能力。

## 实际本地发布与独立验收

Platform源码及部署镜像已对齐 `368a8ac611b8da5d23d2052f99396bc2db66e9f1`（14个源码/测试/导航文件），核心仍d182。现有A7授权允许时间内，持原worker→queue锁仅ff镜像；按旧后端PID、监听端口和launchd注册均退出后再bootstrap，同一次成功，新backend PID87600、health=ok。前端PID45867未改，本轮没有前端源码变化或新浏览器验收。

未安装隔离activation、未改正式recipe/policy；原policy、完整trial ledger、book及两个镜像CSV逐字节不变。正式仍parallel/auto_enable=false、SOURCEFalse；没有手工研究/模拟周期、实盘、迁移或远端推送。完整命令、实际进程、导入路径与当前只读状态见[发布目录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

最终stage原件独立核验覆盖6287个owner文件、4780个stage文件、106链接关系、53个核心源码，四份真实validation、6个直接资格引用及阶段追加数据登记都闭合。303项真实PG原JUnit/日志、500完整引擎原件和校准输入均按摘要核回；四阶段逻辑账90→92→92→92与两个job/四validation事实一致。原并列协议与终态、正式保护文件和旧原件前后保持，未以历史39校准人口代替完整当前族。独立审的首次清单计数取法错误已修正，不把审查脚本误差计为产品失败。

[source/真实stage索引（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md) SHA `02dd5c123d4561aa9384815a74d205936edd19c398fa07a767c829547e247b34`；最终独立记录见[stage验收（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 当前准确续接

- 单窗口stage工程及已知输入的隔离全链不重做。正式需当前代码自然新作业及其范围证据，不能移植隔离stage；每日多窗口自动资金轮换仍需单独实现和验证。已有SOURCE/policy边界保持。
- T3.4组合、目标净额、真实重放和配对诊断已交；阶梯费率、最低费、容量/冲击及实际组合执行器仍缺，不能以本次正收益取得资金资格。
- 家族A/C仍受宽池/行业/退市及统一流动性前置约束；C小样只确认局部raw量尺度，早窗量额与货币合同未解释。原T1.3/T1.4验收不改，不以未来缺价筛持仓。
- 统计计算内核已实现，联合推断的假设、剩余项、有限样本覆盖和issuer映射仍未验；原81片和RankIC不重跑。
- Grok继续按原任务研究，本机负责可执行的数据、组合和验证工作。本轮桌面通道失败，未认定新的云端终态或今日日结，也不因工具不可见暂停团队。

原两个routine源稿既有WIP继续保留；原始数据、失败日志、旧代码包、完整运行及图形均保留。图形渲染所需的临时字体缓存已移除，没有清理旧真实研究数据。


18:17安装态只读sync退出0，仍55项（54质检拒绝、1历史完成），原生内容摘要2c987e11…不变。旧Grok仓API现金[私有金额省略]、lots0、executions0，全部原sleeve/lots/signals/executions与前批相同，configuration和signal明确source_mismatch、valuation=cash_only。没有补造自然成交。

## 2026-09-27/28 独立审查勘误（追加登记，不改上文原文）

来自第二轮独立对抗审查（67 个子代理、逐发现双人复核；修复与证据见 `docs/receipts/2026-09-28-phase3-review-fixes.md`）。上文数字没有被推翻；以下全部是口径/呈现层面的修正与登记：

- **头表暴露未匹配**：三组件组合平均持仓约 80%（均 0.8011、最低 0.0803），两个参考为 100% 满仓。若把同池等权按其波动折算到组合波动（×0.649），年化≈5.73%，收益排序反转为组合领先——两个方向的读法都不成立，正确表述是"暴露不匹配、差异未确认"。
- **头表缺 SPY 行**：SPY 买入持有 16.43%/0.885/33.72%（在组合报告原文里有，本收据头表漏引）；组合 Sharpe 0.890 与 SPY 0.885 在统计上不可区分。
- **三组件近共线**：分配相关性 0.97–0.996（B_COMBINED 是 B_MOM 与 B_SMA 的交集）；等权与按风险配置结果几乎一致是结构性必然，不是两种配置各自有效。
- **检验功效**：复核窗（421 日≈20 个独立 21 日块）的配对 Sharpe 差 bootstrap se≈0.197，双侧 5%/功效 80% 的最小可检出效应≈0.55；本窗"未确认"由窗长决定。修复批已在组合比较与驱动报告中加 `paired_power` 字段（后续新运行自动携带 MDE）。
- **成本脆弱性**：唯一偏正的 Sharpe 差在 1×/2×/3× 成本下为 +0.092/+0.069/+0.046，外推约 5× 归零；换手 29.8× vs 同池 4.18×；分档费/最低费/容量/冲击均未建模。
- **引用数字与原件**：上文 4.26e-10 实为 4.2549e-10（cluster/independent-check.json；方向保守）；activation 独立评审"各自 4000 个成员工件"实为 4507 个总文件（每 variant 恰 9 个）。
- **"真实 PostgreSQL 消费者 303 项"口径**：303 项是在真实 disposable PG 环境下运行的整体检查，其中 PG 专属用例 3 个；计数与 junit 原件一致，口径特此澄清。
- **第 90 行时点口径**：发布段"两个镜像 CSV 逐字节不变"为 18:16 快照；例行 `hqa-options-collect` 于当晚 22:25 重写了两份 CSV（deployment.json 的前后 SHA 均有记录），当前字节不同属预期行为。
- **唯一 Holm 显著格**（RankIC 0.0134、Holm p=0.0418）是同 81 假设族的回顾性次要端点、与未过的主 Pearson 端点共享数据、经济上可忽略；其"独立核验"覆盖的是公式而非上游 rank_ic 序列。不构成准入依据，不得向外引述为"发现显著因子"。

## 2026-09-28 功效与结论口径再校正（追加）

上节“本窗未确认由窗长决定”过强，应改读为“该窗口对小差异的检出概率可能不足，因此未拒绝原假设不能证明没有差异”。MDE约0.55来自已观察样本的delete-one-block jackknife SE代入正态近似规划公式，不是已经校准的bootstrap检验功效，也不是低于它就永远检不出的硬门槛。未做多重检验调整或新DGP功效校准。没有更改原421日窗口、置信区间、原试验结果或选择更长窗口重试。

判定仍是“尚无可信alpha证据”，不是“市场不存在alpha”，也不能把55份账本记录说成55个独立且确凿错误的投资想法。54质量拒绝含不同类型的版本、资料、准入阻断；独立因子数须按完整身份与试验族另算。旧ETF假设按原标准归档保留。

“同模型同行复核”与外部独立验证分别记。本机子Agent对不同模块的交叉检查能提供额外审查视角，但代理数量、上下文分离或角色名本身不证明统计独立或外部第三方认证；本轮收据将明确审核身份与对象。公式依据：[NIST双侧检验样本量规划](https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm)；[SciPy功效定义](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.power.html)。这不改变上述已复算的收益和账本原件。

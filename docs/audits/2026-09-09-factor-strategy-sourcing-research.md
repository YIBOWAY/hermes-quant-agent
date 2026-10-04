# 策略与因子来源全景调研(2026-09-09)

调研问题:个人量化 agent(Hermes/HQA)的策略与因子从哪里来?交易经验、开源项目、社媒、论文、自动挖掘等渠道各值多少、怎么落地。
调研方式:5 路并行调研(仓内现状摸底 + 学术文献/因子动物园 + 自动化挖掘工具链 + 社区渠道信噪比 + 零售可执行 edge),40+ 来源关键论断经全文阅读核实;无法核实的条目在文中明确标注「未核实/未找到」。本报告是调研结论,不改动任何 Gate、kill_switch、研究链路行为。

---

## 0. 执行摘要——直接回答「策略从哪里来」

**策略/因子来源不是单选题,而是一条「假设生产线」。** 所有外部渠道(论文、开源库、社媒、书、自动挖掘、自己的盘感)的产出物都只是**假设(hypothesis)**,不是 alpha;真正的筛选器是你已有的闸门(DSR 0.95、相关性 0.7 去重、2× 成本、holdout)。你的困惑本质是「来源端没有管道」,而不是「不知道该信哪个渠道」。

三条硬证据定基调:

1. **公开即衰减**:McLean & Pontiff (2016, JF)——97 个已发表异象,发表后收益平均衰减 58%(其中约 32 个百分点明确归因于发表后套利资本拥挤进场);Hou-Xue-Zhang 系复现 452 个异象,市值加权+剔除微盘后约 65% 失败;Harvey-Liu-Zhu:新因子显著性门槛应为 t>3.0,否则「多数声明可能为假」。
2. **但文献不是废纸**:Chen & Zimmermann 开源复现 319 个预测变量,原论文显著者 98% 方向复制成功;Jensen-Kelly-Pedersen (2023, JF) 用多重检验感知方法证明多数因子聚成 13 个主题、在 93 个国家样本外有效。**正确用法 = 假设灵感库 + 必败基准线 + 淘汰规则,绝不是即插即用 alpha。**
3. **社区分享的回测数字几乎无预测力**:Wiecki et al. 2016 用 Quantopian 888 个社区算法实证——回测 Sharpe 与样本外 Sharpe 只有极弱相关,而且回测试错次数越多过拟合越重。Reddit/论坛策略帖应默认按过拟合对待。

**对 HQA 的具体判断**:你的闸门与证据链(双引擎对账、DSR 家族惩罚、成本闸、digest 绑定、三人工闸门余脉)在当前个人量化工具里已属领先;真正的缺口是**来源 intake 为零**(无 arXiv/SSRN/博客/Kaggle 监控,研究输入全靠主人手动喂公式)。自动挖掘(RD-Agent/LLM+MCTS)2026 年成本已降到个位数美元/轮、有 LLM 知识截止后的真样本外证据,但它应是「灵感喂进去之后」的假设放大器,不是冷启动来源——本仓 2026-09-07 实测「RD-Agent 冻结 3 条公式全部跑输同池等权」正是冷启动提案质量不足的表现。

---

## 1. 渠道地图总览(信噪比排序,高→低)

| 排名 | 渠道 | 信噪比 | 定位 | 成本 |
|---|---|---|---|---|
| 1 | 书与课程(Chan/Clenow/Carver/López de Prado) | 最高 | 流程骨架(不衰减)+ 机制范式 | 低 |
| 2 | 学术文献免费底座:OSAP 212 特征面板、JKP 153 因子 93 国 | 高 | 假设库 + 基准线(已做 PIT 处理) | 免费 |
| 3 | 严肃博客/播客(Carver、Chan、Flirting with Models、Edge Alchemy;BST 250 期存档) | 高 | 一手方法学,2026 实证仍活跃 | 免费(RSS) |
| 4 | 自有交易经验/盘感(形式化为假设卡) | 高(独有) | 唯一带「机制先验」的来源;容量小的 edge 只有这里来 | 零 |
| 5 | 自动化挖掘(RD-Agent/MCTS/PySR) | 中 | 假设放大器:把 intake 的假设批量公式化变体;冷启动无效 | ~$5-10/轮 |
| 6 | Kaggle 金融竞赛 writeup(Jane Street/Optiver) | 方法论高/直接 alpha 低 | 时序 CV、在线学习、特征工程教材;edge 赛后即归零 | 免费 |
| 7 | 开源因子表达式库(Alpha101/Alpha191/qlib Alpha158/360) | 中 | 组件库与表达式教材;两两相关仅 15.9%,组合价值 > 单因子价值 | 免费 |
| 8 | Quantpedia(900+ 策略、2000+ 论文链接) | 中高 | 学术异象的结构化摘要层,省文献扫描时间 | $599/年(Premium) |
| 9 | QuantConnect 官方 Strategy Library(82 个学术复刻) | 中 | 免费可运行骨架;alpha 预期为零 | 免费 |
| 10 | 另类数据零售版(台股 FinMind 筹码、FINRA 做空、EDGAR、Google Trends/Wikipedia 仅情绪面板) | 中 | 差异化少数来源;大多只能当过滤器/风险面板 | 免费-低价 |
| 11 | WorldQuant BRAIN | 中 | 免费验证设施 + 灵感库 + 可选变现(Master $2k+/季);IP 归平台 | 免费 |
| 12 | Quantopian 遗产(lectures + 存档) | 中(一次性) | 最系统免费教材;已冻结,当教科书 | 免费 |
| 13 | 中文平台社区(聚宽/vnpy/BigQuant/米筐) | 中低 | A 股实施细节;因子库价值有限,个人社区高峰已过 | 混合 |
| 14 | r/algotrading(184 万订阅) | 低 | 偶有工程金子;策略帖默认过拟合;每周扫周榜即可 | 免费 |
| 15 | X/Twitter 时间线 | 低且管道不可及 | 免费 API 已死、Nitter 被关停;**不要建监控管道**,有价值的账号经由博客 RSS 覆盖 | 不可及 |

---

## 2. 证据底座:衰减、拥挤、多重检验(必读数字)

- **McLean & Pontiff (2016, JF)**:97 异象,样本内月均 0.582% → 样本外 0.402% → 发表后 0.264%。衰减的 26pp 属统计偏差上界,**32pp 属发表后知情交易(拥挤)**;样本内越强的因子衰减越狠。https://onlinelibrary.wiley.com/doi/10.1111/jofi.12365
- **Harvey, Liu, Zhu (2016, RFS)**:顶刊累计 316 个因子;新因子门槛 t>3.0;同时测 20 个变量时假阳性概率从 5% → 64%;多重检验校正下 Fama-French 三因子里 SMB 1992 年后不再显著(「三因子其实是两因子」)。https://blog.oup.com/2016/01/investment-facts-from-flukes/
- **Hou, Xue, Zhang 系 (RFS 2020)**:452 个异象复现,64%(NYSE 分位+市值加权)不显著,t≥3 时 85% 不显著。https://www.nber.org/papers/w23394
- **Feng, Giglio, Xiu (2020, JF)**「Taming the factor zoo」:绝大多数新因子相对存量是冗余;**盈利质量(profitability)族是少数有增量解释力的真金**。https://www.nber.org/papers/w25481
- **Jensen, Kelly, Pedersen (2023, JF)** 反方:贝叶斯方法下多数因子可复制、13 主题、93 国样本外有效;免费数据 jkpfactors.com(153 因子,CC BY-NC,更新至 2025-12)。https://doi.org/10.1111/jofi.13249
- **Chen & Zimmermann「Open Source Asset Pricing」**:v2.0.0(2025-10-22)发布 212 个预测特征免费面板(数据至 2024-12),`pip install openassetpricing`;源码 GPL-2.0(github.com/OpenSourceAP/CrossSection,~15,000 行)。2024-10 版修过 AnnouncementReturn 前视 bug——连顶流开源也出 look-ahead,自己用任何来源都要重查时点。https://www.openassetpricing.com/data/
- **Wiecki et al. (2016)**「All That Glitters Is Not Gold」:Quantopian 888 个社区算法,回测指标对样本外表现只有极弱预测力;回测次数越多,样本内越高、样本外越低;尾部比率比回测 Sharpe 更能预测样本外。https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2745220
- **Lou & Polk「Comomentum」(RFS 2022)**:动量股高频残差相关(comomentum)高 = 套利资本扎堆 → 随后动量强烈反转(动量崩溃)。拥挤度是可测量的,不是玄学。https://ideas.repec.org/a/oup/rfinst/v35y2022i7p3272-3302..html

推论(写进淘汰规则):**已发表因子的期望值 ≈ 论文 Sharpe × 0.42,再扣拥挤税**;任何渠道来源在晋级判定上零加分,一律走同一闸门。

---

## 3. 渠道逐项评估

### 3.1 前沿论文(SSRN / arXiv q-fin / 期刊)
- **获取管道(全部免费)**：arXiv q-fin 8 子类,实测一周约 54 篇(/list/q-fin/new,RSS/邮件订阅);SSRN 对自动化抓取返回 403,浏览器+关键词订阅即可,Quantitative Finance eJournal 是因子论文最早出现地;JF/RFS/JFE/Quantitative Finance 均有免费 TOC 邮件提醒。
- **Papers with Code 已于 2025-07 被 Meta 关停**(域名转 Hugging Face);量化无专门继任者。可运行的「论文→数据→代码」标杆就是 OSAP(三位一体)。
- **用法**：每周扫一次标题级;只把「带机制解释 + 数据可及」的条目转成假设卡,不让论文直接进研究队列。

### 3.2 开源因子表达式库
- **WorldQuant 101 Formulaic Alphas(arXiv:1601.00991)**:101 个价量公式,平均持仓 0.6–6.4 天,两两相关仅 15.9%;第三方考据称约 80 个曾/正在 WQ 生产环境使用。已知坑清单:① 小数参数是机器优化噪音,取整大概率样本外等效;② 26 个因子需行业中性化(美股 GICS/SIC,SEC EDGAR 免费可取),缺数据只剩 75 个可用;③ VWAP 免费源稀缺,常用 (H+L+C)/3 代理;④ adv{d} 是**成交额**均值,多数开源实现错用成交量;⑤ #42/#54 是纯日内因子;⑥ 发表已 10 年,单因子 ≠ 策略。定位:**表达式教材 + 多样化组件库**。
- **国泰君安 Alpha191(2017)**:A 股短周期价量因子;DolphinDB 官方模块文档确认只需 10 个字段(不含市值);不同实现间有版本漂移(SMA 平滑系数、SUMAC 等原始定义不明确);为 A 股微结构(涨跌停/T+1)调优,迁美股需重测。
- **qlib Alpha158/Alpha360**(github.com/microsoft/qlib,48.4k stars,MIT):最省事入门基准管线;注意官方数据集因数据安全政策暂停下载,需 Yahoo collector 或自转 bin;最新 tag 停在 v0.9.0(2022-12)但主分支活跃。
- **alphalens 已停维护**,用 stefan-jansen/alphalens-reloaded 做 IC/分层分析;**Barra 美股版无可信开源实现**(中文社区只有 CNE5/CNE6 复现)。

### 3.3 社媒与社区(信噪比详评见第 1 节排序表)
- **Wiecki 888 算法实证**是「社区策略默认过拟合」的最硬证据;「能赚钱的策略没人会发出来」是社区共识(民间智慧,非直接测量,但与学术证据同向)。
- **X/Twitter:管道已死**——免费 API tier 取消按 credit 计价,Nitter 被 cease-and-desist 关停。不建管道。
- **Reddit**:r/algotrading 184 万订阅,价值在工程细节与反例集;wiki + top of all time 扫一遍,之后每周看周榜。
- **博客 2026 活跃度(全部实证)**:Rob Carver 高度活跃(第五本书 2026-12 出版)、Ernest Chan 活跃(2025-10 最新)、Flirting with Models 播客活跃(2026-08 最新)、Robot Wealth 转 Substack《Edge Alchemy》;Better System Trader 已停更(2024-08 最后一期,250+ 期存档仍是最高密度系统交易访谈);QuantStart 维护中节奏放缓。
- **中文社区**:聚宽平台仍在但公司重心转机构/自营(已是百亿私募),个人社区高峰(2016-2020)已过;vnpy 活跃(执行系统向,非因子研究);BigQuant 因子库为「上架审核」制非开放社区。整体可信度低于英文学术化渠道,定位=A 股实施细节补充。
- **Hudson & Thames**:2020 年把开源 MlFinLab 抽空转商业许可,免费获取 López de Prado 方法论的库已死——方法论直接读原著。

### 3.4 书与课程(策略骨架)
- Chan 三本、Clenow《Following the Trend》2nd ed(2023)、Carver 四本(+第五本 2026-12)、López de Prado《Advances in Financial Machine Learning》(purged CV、meta-labeling、回测过拟合理论)。
- **书中策略的 alpha 同样适用发表后衰减,但流程骨架不衰减**——风险管理、组合构建、验证纪律是可复用资产。一人团队单一信噪比最高渠道。

### 3.5 自有交易经验
- **唯一带机制先验的来源**,也是最不可规模化、最容易自欺的来源。正确姿势是把盘感强制形式化为假设卡(见第 8 节):机制一句话、谁在亏钱给你、预期量级与方向、所需数据、kill criteria、测试窗口。直觉不过闸门,假设卡过闸门。

---

## 4. 自动化因子挖掘详评(2026 现状,均有真实成本/样本外数字)

**总判断:2026 年自动挖掘对个人已可负担且方向正确,但它是「假设放大器」不是「冷启动来源」;所有产出按「一次性假设」对待,配多重检验校正与衰减监控。**

- **RD-Agent / R&D-Agent-Quant(微软,NeurIPS 2025)——证据最强**:Co-STEER 代码生成 + 假设森林 + Thompson bandit(挖因子 vs 调模型);单轮 **LLM 成本 <$10**、4×A6000 单机 6-12h(模型是 LightGBM,Mac 可扛,但官方仅 Linux+Docker);CSI300 测试 IC 0.0532 vs Alpha158 0.0341、年化 14.21% vs 5.70%(因子少 70%);**真样本外(2024-01~2025-06,LLM 知识截止后)** CSI500 IR 2.17 vs 0.25、NASDAQ100 IC 0.0162 vs 0.0040。绑定 qlib bin 数据格式;作者自认「纯靠 LLM 内部金融知识」。https://arxiv.org/html/2505.15155
- **LLM+MCTS 挖因子(AAAI 2026)**:MCTS 节点=候选公式,5 维评估(有效性/稳定性/换手/多样性/LLM 过拟合自查)+ 频繁子树规避;**只需 1000-3000 次评估** vs 非 LLM 方法 60 万次;成本锚点:Gemini-2.0-flash-lite **$7.5/轮** IR 1.27,GPT-4.1 $74.4/轮 IR 1.23——**便宜模型是甜点位**。https://arxiv.org/html/2505.11122
- **AlphaBench(ICLR 2026)——第一个系统基准**:1857 条指令,核心发现:**LLM 当生成器强、零样本评估因子能力最弱(评估必须走执行引擎,别让 LLM 当裁判)**;进化搜索 > CoT/ToT;中等尺寸商业模型性价比最高;vanilla prompt 常胜复杂 CoT。https://alphabench.cc/
- **AlphaAgent(KDD 2025)**:三 agent + 三重正则对抗 alpha decay(AST 原创性去重、语义对齐、复杂度控制);2021-2024 上 Alpha158/GP/RSI 的 IC 衰减到 ≈0 时,其因子保持 IC≈0.02;只用 OHLCV + GPT-3.5,个人可复现级。github.com/RndmVariableQ/AlphaAgent
- **AlphaGen(KDD 2023,RL)**:代码能跑,论文数字难复现(复现失败 issue 至今无人回复);换美股要自写数据适配器;**降级为学习素材**。已知负结果:用 LLM 挑现成高 IC 因子做 warm-start 会毁掉 RL 的 reward 信号。https://github.com/ICT-FinD-Lab/alphagen
- **AlphaEvolve(DeepMind)**:官方**无金融应用披露**(战绩全是矩阵乘法/数据中心调度/内核加速),不开源;开源复刻 **OpenEvolve**(7.3k stars,Apache-2.0,$0.01-0.60/迭代,支持任意 OpenAI 兼容 API/Claude Code)是个人唯一可上手的形态;社区金融复刻 pwb-alphaevolve 无公开效果数字。
- **遗传规划/符号回归**:PySR 活跃且工程质量高(可导出公式、复杂度约束);gplearn 2026-01 维护性复活(仅依赖更新),只能当基线;GP 的 fitness 必须用 IC/RankIC 类而非 MSE(直接拟合收益曲线是经典错位),「IC 高但回测差」是社区共同症状。
- **TradingAgents(103.5k stars)是交易决策 agent 模拟器**——无回测承诺、非确定性、不产出可入库因子;别和「因子挖掘」混为一谈。
- **WorldQuant BRAIN**:55 万用户、1.6 万 consultant;10,000 分升金级获邀,Master $2,000+/季、Grandmaster $8,000+/季;40 万+数据字段、免费回测基础设施(含 IS/OS 一致性筛选);数据不出平台、IP 归 WorldQuant。定位:免费灵感库 + 免费验证 + 可选变现通道。
- **国内平台**:BigQuant/聚宽/米筐均为 A 股生态,自动挖掘能力三家都不如 qlib+开源组合,做 A 股时才考虑。

**防自动过拟合的工程护栏(不可省)**:Deflated Sharpe(你已有,DSR 0.95)/2026 年新出现的 Deflated-RankICIR(LLM 挖因子专用校正,Analemma Research,全文未获取【未核实】)、相关性去冗余(corr≥0.7-0.99 区间业界都有用,你是 0.7 更严)、holdout 只碰一次、fitness 里必须含换手与成本(MCTS 实测:加换手维略降 IC 但提升费后 IR)。

---

## 5. 2026 年零售可执行 edge 清单(证据强度 × 可行性)

**第一梯队(数据已到手,建议先做)**
1. **财报公告溢价(earnings announcement premium)**——HMZX 复现幸存者;公告前 1-2 天买入、公告后即卖,赚事件风险溢价;财报日历免费(Finnhub/Polygon),与现有 premarket/财报日历管道直接吻合。注意与 PEAD 区分:**液态股 PEAD 已死**(Martineau 2022;2025「复活」论文被 Subrahmanyam 击破,剔微盘 t=1.43 不显著),活着的是公告溢价。
2. **选择性财报 IV crush**——只卖隐含移动上四分位(≥13.8% 的事件 93% 被高估)、限定风险结构;机制清楚(散户买财报期权系统性亏钱,MIT 2024/JFE 2026 双重实证);FlashAlpha 70 事件回测(样本仅 1 年+无成本建模)当「有机制的假设」按阶段推进。
3. **短期反转(美股)**——HMZX 幸存者;小资金无冲击成本反而是优势;须用中间价口径避免 bid-ask bounce 假象。
4. **低波动倾斜(美股底仓)**——50 年形态、2025 年唯一全年正收益因子(USMV);纯多头免费实现,顺带当风险管理。
5. **52 周高点(美股动量替代形态)**——比裸动量更抗崩盘;2024-2025 仍有新论文;免费。

**第二梯队(条件成熟再上)**
6. 价值/质量因子倾斜(数据:Sharadar 或免费基本面拼装;q 因子族的盈利/投资是 FGX 判定的真金)。
7. **台湾外资/筹码流**(FinMind 免费 50+ 数据集:三大法人买卖超、融资券、月营收)——本地结构优势,证据主要来自本地实践,须自己严格 holdout。
8. ETF 份额流(单论文证据:t=3.40、Sharpe 0.88,仅限「溢价申购/折价赎回」组合;份额日变化×NAV 免费近似)。
9. 国会交易跟单过滤版(原始 PTR 免费;实测 +2pt/年级且拥挤在加剧,NANC/GOPO ETF 已存在)。
10. 分析师修正(等 Benzinga $99/月级数据值得买时作过滤增强)。

**明确不做(2026 样本外已证死或不可交易)**
- 液态股 PEAD、指数纳入/剔除交易(+7.4%→+0.8% 已崩塌,Greenwood & Sammon JF 2025)、turn-of-month(FRL 2025 已消失)、13F 克隆(剔 2020 后 11 年均 −0.6pt,SmartMoneyDB 逐年回测)、指数级 VRP 裸卖(芝加哥联储 WP 2025-17:过去 15 年 alpha 与零不可分)、「跟大单」期权流(SSRN 3618427:不聪明)、规模化内部人跟单(限制现实金额后收益消失,FRL 2025)、做空利息独立 alpha(降级过滤器,FINRA 免费)、Google Trends/Wikipedia 独立选股(降级情绪/风险面板)。

**日/台龙头宇宙特别提醒**:日本动量历史弱(Fama-French 2012 起)、台湾基本无动量——学术定论;且 20-50 只龙头里横截面统计功效不足。**日台仓位优先事件类(财报、月营收、外资流拐点),截面类全留美股账户。**

---

## 6. 数据管道现实(对现有 6 个 key 的覆盖评估)

现有组合(Finnhub/AlphaVantage/Tiingo/TwelveData/Polygon/NewsAPI+Futu OpenD)已免费覆盖:美股 EOD、财报日历、新闻、SEC EDGAR 原始文件(13F/Form4 原文)、FINRA 做空利息(免费 API)。**仅剩的付费项**:期权链(Polygon/Massive 期权档)、分析师评级/修正(Benzinga $99/月 partner 数据)、内部人/国会结构化打包(Finnhub 付费档,但可自建 EDGAR+PTR 解析)。**AlphaVantage 免费档仅 25 次/天,只配当补充**。

日台补缺口:**J-Quants(JPX 官方,月费 ¥1,650 起)** 补日股官方行情/财务/空卖;**FinMind** 免费补台股全量(无券商 API 替代品,注意配额缓冲)。Futu/LongBridge 两家均无台湾。

基本面类研究的最短路:**不要自己用免费接口重造 200 个特征**——直接下载 OSAP v2.0.0 面板(212 特征至 2024-12)+ 用 Polygon 补 2025 至今价量;价值/质量验证先用 JKP 93 国免费数据测 JP/TW 历史有效性。

---

## 7. HQA 现状差距分析(仓内摸底,2026-09-09)

已领先的部分(保持):双引擎对账(相关性≥0.995、终值差≤25bp)、DSR 家族惩罚(trials append-only 账本)、corr 0.7 去重、2× 成本闸 fail-closed、digest 绑定不可变证据链、自动 $10,000 sleeve + LaunchAgent 日历触发、Gate 3 人工 diff+commit、三道人闸守 live。

**与研究生产直接相关的缺口(按优先级):**
1. **外部策略源 intake = 0**(本次调研确认的最大缺口):无 arXiv/SSRN/博客/Kaggle/Reddit 任何监控,研究输入全靠主人手动喂 note/formula/universe。「复现」链路存在但没有「发现」链路。
2. **公式 DSL 只支持日线 OHLCV**(5 字段、9 窗口函数、深度≤6):价量类(101/158 系大部分)可表达;基本面/事件类(财报溢价、低波之外的质量因子)需扩字段(财报日历、市值、基本面)或引入 OSAP 面板直算。
3. **非固定公式研究无 train/valid/test 分段**:RD-Agent/提案批的「最高 Sharpe」不能称样本外(2026-09-06 自审结论);Qlib RollingGen/SigAnaRecord 已于 09-07 接成只读评价,未进准入链路。
4. **上线因子无滚动 IC/衰减监控**:McLean-Pontiff 式衰减预期 1/4-1/2,但没有机制触发下线;三个成交观察点以下的 sleeve 在线表现未知。
5. **ML 模型训练未进准入链路**(DatasetH/Ridge 只是评价件;「原因子集 vs +新因子增量价值」比较未实施)。
6. 其他已知:promoted 因子库仅 2 个遗留因子;universe 非点时(幸存者偏差已如实标注);期权策略无 paper 执行路由;universe/组合构造原始(固定 $10k、月度 Top-N 等权)。
7. 注意混淆风险:hqa 侧 D-21 遗留三件套(gate.py/holdout.py/trials.py)孤立未接线,与 Platform 现役 research/trials.py 语义重叠。

**佐证**:2026-09-07 实测「RD-Agent 冻结 3 条公式 2025 年起全部跑输同池等权」——与调研结论一致:冷启动 LLM 提案(纯靠模型内部知识)precision 太低;修复方向不是「更多提案」而是「intake 喂假设 + 正确分段评估 + 便宜模型多轮」(MCTS 论文成本证据:$7.5/轮 即可,贵模型无增益)。

---

## 8. 落地路线图(建议,不动任何现有红线)

**P0(零代码/低成本,本周可做)**
- 建**假设登记簿**(hypothesis registry,仓内一个 markdown/yaml):每条 = 编号/机制一句话/谁在亏钱给你/预期量级与方向/数据需求/kill criteria/测试窗口/git 时间戳即预注册。第一梯队 5 个 edge(§5)先手工建档。
- 订阅第一批免费 intake:arXiv q-fin RSS、Carver/Chan/Edge Alchemy/Flirting with Models RSS、r/algotrading 周榜。每周一次人工分拣(30 分钟),只产出假设卡。
- 下载 OSAP v2.0.0 面板 + jkpfactors.com 数据,存为只读参考数据集(注意 OSAP 代码 GPL-2.0、JKP 数据 CC BY-NC,**数据可读,代码别抄进仓**)。

**P1(工程小步,2-4 周)**
- intake lane 自动化:新增只读 cron(对齐现有 premarket_digest 模式),每周汇总新论文/博文标题 → 假设卡草稿(主人审批后才允许转成 chat-research 材料;遵守「没有授权禁止发明研究作业」)。
- 非固定公式研究接 train/valid/test 分段(启用已就位的 Qlib RollingGen),杜绝「最高 Sharpe 冒充样本外」。
- 上线因子滚动 IC/命中率监控挂进 signal_watchdog/ops_digest;跌破 kill 线进观察名单,不边跑边找理由。
- 台股 FinMind + 日股 J-Quants 数据源评估接入(免费/低价),优先服务事件类假设。

**P2(挖掘产能,1-2 月后按需)**
- 把 RD-Agent 窄接入升级为「假设驱动」模式:intake 的假设卡作为提案种子(而非冷启动),提案批 3→10+,模型换便宜档(MCTS 证据:$7.5/轮即可);或按 MCTS 范式自建轻量进化循环。
- DSL 扩展评估:先加财报日历/市值两个字段即解锁第一梯队大部分事件类策略;基本面因子走 OSAP 面板直算绕开 DSL。
- 视兴趣注册 WorldQuant BRAIN 当免费验证沙盒(注意 IP 归属与数据不出平台)。

**节奏建议**:每周 intake 分拣一次;每月 1-2 个假设公式化进闸门;每季按 §5 清单重排优先级并重新验证已上线信号(turn-of-month 2015 还能做、2025 已死——证据状态是动态的)。

---

## 9. 假设 backlog 管理方法论(8 步,与现有管道对齐)

1. 假设登记簿 + git 时间戳预注册(含 kill criteria);
2. 记录每次回测尝试(含失败),同族假设算一族;通过线 t>3 或 DSR 校正(你已有 DSR 家族账本,继续严格执行);
3. 样本冻结:全历史只许碰一次,最后 2-3 年封存到通过门槛后(现有 holdout 纪律);
4. Carver 四阶段上线:历史回测 → paper(你的 $10k sleeve)→ 小额实盘 → 加仓;每阶段预设晋级条件与最长观察期;
5. paper 每日实际 vs 回测预期差异做成常规监控(signal_watchdog 可挂);
6. 衰减监控:滚动 IC/命中率,跌破 kill 线即下线(预期衰减基线 1/4-1/2);
7. 组合层面控预算:单 edge 容量小且互相关(动量×52WH×反转),用相关性矩阵管总敞口;低波倾斜当底仓、事件类当卫星;
8. 每季重排优先级 + 重验上线信号。

---

## 10. 精选来源

- McLean & Pontiff 2016:https://onlinelibrary.wiley.com/doi/10.1111/jofi.12365
- Harvey, Liu, Zhu 2016(t>3.0):https://blog.oup.com/2016/01/investment-facts-from-flukes/
- Hou-Xue-Zhang 复现危机:https://www.nber.org/papers/w23394;反方 JKP:https://doi.org/10.1111/jofi.13249 + https://www.jkpfactors.com/
- Feng-Giglio-Xiu Taming the Factor Zoo:https://www.nber.org/papers/w25481
- Open Source Asset Pricing(212 特征免费面板):https://www.openassetpricing.com/data/ + https://github.com/OpenSourceAP/CrossSection
- Wiecki et al. 888 社区算法:https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2745220
- RD-Agent(R&D-Agent-Quant,NeurIPS 2025):https://arxiv.org/html/2505.15155 + https://github.com/microsoft/RD-Agent
- LLM+MCTS 挖因子(AAAI 2026,$7.5/轮):https://arxiv.org/html/2505.11122
- AlphaBench(ICLR 2026):https://alphabench.cc/
- AlphaAgent(KDD 2025,抗衰减):https://arxiv.org/html/2502.16789v2
- Alpha101:https://arxiv.org/abs/1601.00991;Alpha191:https://docs.dolphindb.com/zh/modules/gtja191Alpha/191alpha.html;qlib:https://github.com/microsoft/qlib
- OpenEvolve(AlphaEvolve 开源复刻):https://github.com/algorithmicsuperintelligence/openevolve;PySR:https://github.com/MilesCranmer/PySR
- WorldQuant BRAIN:https://worldquantbrain.com/consultant
- Quantpedia:https://quantpedia.com/pricing/;QuantConnect Library:https://www.quantconnect.com/docs/v2/writing-algorithms/strategy-library;Quantopian 教材:https://github.com/quantopian/research_public
- PEAD 已死综述(UCLA Anderson):https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again/
- 指数效应崩塌(Greenwood & Sammon, JF 2025):https://www.hbs.edu/ris/Publication%20Files/ssrn-4294297_7112837f-ac0f-4b90-a4d0-802c3f79b462.pdf
- 指数 VRP 归零(芝加哥联储 WP 2025-17):https://www.chicagofed.org/publications/working-papers/2025/2025-17
- 财报 IV crush 结构(FlashAlpha):https://flashalpha.com/articles/earnings-vrp-harvesting-systematic-backtest-short-straddles
- 13F/国会跟单逐年回测(SmartMoneyDB):https://smartmoneydb.com/research/cloning-13f-funds-year-by-year
- 台湾 FinMind:https://finmind.github.io/en/;日本 J-Quants:https://jpx-jquants.com/en
- Rob Carver:https://qoppac.blogspot.com/;Ernie Chan:http://epchan.blogspot.com/;Edge Alchemy:https://edgealchemy.robotwealth.com/;Flirting with Models:https://www.flirtingwithmodels.com/

## 局限性

- Polygon/Massive 期权档现价、Sharadar 现价、J-Quants 各档限额未逐一拿到官方数字(官网 403/JS 渲染),以官网为准。
- AlphaEvolve 官方金融应用披露、RD-Agent 第三方独立实测全文、Deflated-RankICIR 论文全文、WorldQuant pre-consultant 数据权限细节:未找到。
- JKP 期刊版精确复制率百分比、AlphaGen 论文 CSI300 具体 IC:公开摘要页未含,标注未核实。
- SSRN 对自动化抓取 403,相关条目以浏览器可读为前提。

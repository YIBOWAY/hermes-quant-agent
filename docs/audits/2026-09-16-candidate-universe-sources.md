# 候选股票池来源盘点（alpha-reset v2 · T1.1 交付）

日期：2026-09-16
编制：Claude Phase 1 workflow（研究 A 数据集 / B 券商退市可得性 / C 字段侧三路并行 + 撰写员独立复验）
对应计划行：alpha-reset v2（已转正）**T1.1** ——「列出能给出"当时存在的股票"的来源（公开 S&P 500 历史成分数据集、Futu/Longbridge 证券列表、security_catalog.json、FinanceDatabase），明确退市/改名/合并处理规则」

口径与纪律：

- 外部声称一律附 URL 与截至日期；未取到的一律写「未证实」，宁缺不编。
- 三级可信度标注：**verified**（本轮亲自抓取/下载复验通过）／**reported**（仅研究阶段读取原始页面摘录，本轮未逐条复跑）／**unverified**（来源不可达或仅存在性）。
- 本仓代码与数据只读；全程未执行 git 命令；网络仅公开只读页面（Wikipedia / GitHub / 官方文档 / 公开数据集），未登录、未提交任何表单。
- 本文件是**来源盘点**，不是数据接入方案；凡写「待 T1.2 实测」的条目都不得在 T1.2 之前当作可用能力。

---

## 0. 结论摘要（先读这七条）

| # | 结论 | 强度 |
|---|---|---|
| S1 | 免费 S&P 500 历史成分源**主流同源 Wikipedia**（joeyfife / hanshof 及全部 fork / riazarbi 的 Wikipedia 支线；fja05680 的 2019 起更新段亦然）。Wikipedia 的结构性事故会同时命中这些源的**更新路径**，**免费源之间不存在独立冗余**。⚠️ 一处限定（对抗复核 2026-09-16 修正）：fja05680 的 **1996–2019 冻结段并非 Wikipedia 产物**，而是作者从 Andreas Clenow《Trading Evolved》随书文件取得（README 原文），因此 Wikipedia 2026-08 搬家**不会**污染该段——把"全部同源"写成绝对命题是越界 | verified（含 2026-09-16 限定） |
| S2 | Wikipedia 的变更表在 2026-07/08 **搬了家**：主条目已 grep 不到 `selected changes`（0 命中，86,866 字节），变更表整体迁至新条目 `Historical components of the S&P 500`（创建 2026-08-11）。按老位置解析的抓取器会**静默拿到 0 行而不是报错** | verified（本轮独立复验） |
| S3 | 免费源**都不解决退市标的的价格**。所有候选只回答「当时存在哪些股票」，不提供「离场前后的收益序列」。fja05680 README 原文直说需要买 Norgate/eoddata，因为 "Yahoo Finance only keeps current stock history" | verified |
| S4 | **改名（ticker change）在免费源里无法闭环**：Wikipedia 表按编辑器注释明确排除改名（但实际残留 5 行）；fja05680 与 joeyfife 都只有 add/remove；joeyfife 的 `current` 与 `changes` 甚至自相矛盾（current 有 META 无 FB，changes 只有 FB 的 add） | verified（本轮独立复验） |
| S5 | 退市/改名标的在**券商侧不可依赖**：Futu 历史 K 线文档对退市零提及，`GetCodeChange` 仅港股；Longbridge 只实时行情暴露 `trade_status`，K 线/静态信息面不暴露，且本账户历史区间额度 0/0 | verified / 待 T1.2 |
| S6 | futunn.com 网页端实测：旧码普遍 302→/404，且 **`FB-US` 与 `ANSS-US` 两个旧码已被复用为 ETF 路由**（301→`/etfs/...`）。旧 ticker 会被静默解析成**另一个证券**，是本类工程最危险的失败形态 | verified（本轮独立复验） |
| S7 | 推荐**双主源**：fja05680(Updated).csv（成员快照）+ Wikipedia 新变更表（事件与原因）。但两者都不含退市价、都不含完整改名史，**T1.3 之前必须先定付费源预算** | 结论见 §4 |

---

## 1. 本仓 2026-09-16 复核已证（直接引用，本轮未复验）

| # | 事实 | 对 T1.1 的含义 |
|---|---|---|
| E1 | `security_catalog` 主动剔除退市标的（`security_catalog.py:50` 丢弃 `delisted=="true"`；数据源为 FinanceDatabase 固定 commit `5865ce3b26e6f393dc0600cad1ae02339bd7d52d`） | 它是**当前存续**列表，结构上不可能是 PIT 来源 |
| E2 | FinanceDatabase 的 `delisted` 标志不可靠：TWTR/SIVB/FRC/ATVI/SGEN/FB/CREE/ANTM/VMW/SPLK 均**缺失**，而 XLNX/NLOK **残留** | 退市判据不能取该标志位；且其"残留边界"与 Futu 网页端不一致（XLNX/NLOK 在 Futu 已是 404） |
| E3 | 库内无任何历史成分来源；`universes/pit.py` 的 `point_in_time` 枚举未实现（`UniverseMembershipMode` 仅 `static_snapshot/dated_snapshot/adhoc`；`universes/seed/universes.jsonl` 只有 2 条手写快照，note 自述 `membership churn not tracked ... not survivorship-free`） | 容器在、枚举在，**没有数据源喂它**；即使拿到历史成员表也需先扩枚举与 seed 注入路径 |
| E4 | Longbridge 历史区间额度两次实测 **0/0**（仅最近 K 线可用）。证据：`docs/audits/2026-09-11-longbridge-futu-data-sources.md`、`docs/receipts/2026-09-15-research-progress-and-longbridge.md` | 券商历史 K 线在本账户当前授权下**不可用**；退市标的可得性无从谈起 |

---

## 2. 本轮撰写阶段的独立复验（撰写员亲自抓取/下载，2026-09-16）

研究阶段的三份原始记录在 `evidence/phase1-sources/`（`research-a-sp500-historical-constituents.md`、`topic-b-delisted-rename-kline.md`、`researcher-c-fields.md`）。下列为本轮**重新执行**的关键复验，可独立复现：

| # | 复验项 | 方法 | 结果 |
|---|---|---|---|
| R1 | 主条目已无变更表 | `List_of_S%26P_500_companies` `action=raw`，86,866 字节 | `grep -i 'selected changes'` = **0 命中** ✅ 与研究报告一致 |
| R2 | 新条目是变更表唯一载体 | `Historical_components_of_the_S%26P_500` `action=raw`，139,938 字节；分节 API | `class="wikitable sortable" id="changes"`；解析出 **407 个带日期的行**，1976-07-01 → 2026-08-18；分节 API 只剩 See also / References / External links |
| R3 | 表列定义 | python 解析 | `Effective Date \| Added Ticker \| Added Security \| Removed Ticker \| Removed Security \| Reason \| Refs` |
| R4 | **空单元格缺陷** | 保留空格的解析 + 计数 | 407 行中 **42 行（10.3%）** 的 Added 或 Removed ticker 为空 → 直接推翻编辑器置顶注释第 1 条「S&P never adds or removes a stock in isolation」。**丢弃空单元格的解析器会发生列位移，把"CAG 被剔除"读成"加入 CAG"**（本轮第一次解析即复现此 bug） |
| R5 | 改名行覆盖 | 宽松 Reason 正则 `ticker symbol\|changed its name\|renamed`（对抗复核 2026-09-16 复跑） | **命中 10 行**——其中 5 行是"伴随并购/分拆的连带改名"（IR/XEC 2020-03-02、AMCR/BMS 2019-06-11、DWDP/DOW 2017-09-01、WLTW/FOSL 2016-01-05、AAL/AGN 2015-03-23）。**同实体"旧码→新码"的纯换码/改名只有 5 行**：CDAY→DAY(2024-02-01)、WLTW→WTW(2022-01-10)、FLT→CPAY(2024-03-25)、Q→IQV(2017-11-15)、KFT→MDLZ(2012-10-02)（5 个日期均已逐条核对无误）。**FB→META、ANTM→ELV、CREE→WOLF、NLOK→GEN 在两种口径下均 0 命中**。⚠️ 原稿把"纯换码 5 行"写成了宽松正则的输出，方法与结果对不上（对抗复核已就地修正） |
| R6 | fja05680 (Updated).csv **不是逐日表** | 亲自下载 5,530,907 字节 + python 解析 | 2720 行**快照**（非"2720 个交易日"）。1996–2018 约 90–133 行/年；**2019 起降到 13–27 行/年**；33 处相邻间隔 >30 天，**最大间隔 91 天（2024-12-23 → 2025-03-24）**。→ 修正研究报告"2720 个交易日"的表述 |
| R7 | fja05680 ticker 覆盖 | 逐 ticker 计数（2720 行 / 1209 个不同 ticker） | FB 641 天、META 68 天、ANTM 1872 天、ELV 66 天、NLOK 49 天、GEN 61 天；**VMW / SPLK / SGEN / CREE / WOLF = 0 天** |
| R8 | fja05680 改名捕捉 | `sp500_ticker_start_end.csv` 28,058 字节 | 改名被记录为**同一天的交棒**：WLTW 止 2022-01-10 / WTW 起 2022-01-10；CDAY 止 2024-02-01 / DAY 起 2024-02-01；FLT 止 2024-03-25 / CPAY 起 2024-03-25；FB 止 2022-06-09 / META 起 2022-06-09；ANTM 止 2022-06-28 / ELV 起 2022-06-28；NLOK 止 2022-11-08 / GEN 起 2022-11-08。另：**`Q` 出现两段**（2000-07-06→2011-04-01 与 2025-11-03→）= 同一代码被两个实体复用的实锤 |
| R9 | joeyfife `current` 与 `changes` 自相矛盾 | 下载 27,029 字节 + 比对 | `current`(503) 含 META、ELV，不含 FB、ANTM；`changes`(402) 里 **FB 只有 add(2013-12-23)、无 remove、无 META 的 add**；WLTW / CDAY / FLT 同样只有 add 无 remove。→ 按该文件回放会得到"FB 一直是成员、META 从未加入但今天在册"的**不可能状态**。VMW/SPLK/SGEN/CREE/WOLF/NLOK/GEN/ANTM/ELV 在其事件日志中 **0 命中** |
| R10 | futunn.com 网页端 | 22 只只读 GET（`curl -D -`，看 HTTP + Location；对抗复核 2026-09-16 复跑并扩到 24 只，结论一致） | 现挂牌 META/ELV/WOLF/GEN/TWTR → **200**；ATVI/SIVB/XLNX/VMW/SPLK/SGEN/ANTM/CREE/NLOK/FRC/ABMD/JNPR/HES/MRO/CTLT → **302 → /404**；**FB-US → 301 → `/etfs/FB-US`**、**ANSS-US → 301 → `/etfs/ANSS-US`**（旧码被复用为 ETF 路由，研究阶段只发现了 FB 一例） |
| R11 | 主条目"迁出前"版本 | oldid 1329075976(**2025-12-23T15:18:59Z**)、1265285344(**2024-12-26T04:36:28Z**，对抗复核订正：原稿误标 2024-12-31，系撰写阶段按 `rvstart=2024-12-31` 取"该日或之前"修订所致) | **三个历史版本都不含 VMW/SPLK/SGEN/CREE/NLOK/ANTM** → 这些缺失是长期缺口，**不是** 2026-08 搬家造成的回归；`selected changes` 在 2025-12-23 版本里尚存（2 命中） |

> R6/R7/R9/R10/R11 是研究阶段未做或做错的部分，本文以下内容以本轮复验为准。

---

## 3. 来源清单

### 3.1 免费 S&P 500 历史成分数据集

| 名称 | URL | 格式 | 覆盖 | 版本化 | 缺口 | 许可 | 可信度 |
|---|---|---|---|---|---|---|---|
| **Wikipedia「Historical components of the S&P 500」**（新条目） | https://en.wikipedia.org/wiki/Historical_components_of_the_S%26P_500 | HTML `wikitable id="changes"`；亦可 `action=raw` 取 wikitext | 名义 1976-07-01 起（首年 **2 行**，均为 1976-07-01：BUD/Anheuser Busch、DIS/Disney；对抗复核 2026-09-16 订正，原稿写"3 行"——3 是"含正文与 ref 的日期串 grep"上界，不是表行数），**实质密集 ~2007 起**，至 2026-08-18；407 行 | MediaWiki 修订史；创建 2026-08-11，最新修订 2026-08-23T16:26:12Z | ① 42/407 行有空白 ticker（R4）；② 改名仅残留 5 行（R5）；③ 无退市价；④ 页面仅存在 1 个月，单一编者主导；⑤ 主条目与新条目失同步风险 | CC BY-SA 4.0（页脚逐字为 "Creative Commons Attribution-ShareAlike 4.0 License"，**2026-09-16 对抗复核已由"未逐字证实"升级为逐字证实**） | **verified**（R1/R2/R3/R4/R5 本轮复验） |
| **fja05680/sp500 — (Updated).csv** | https://github.com/fja05680/sp500 | CSV：`date,tickers`（当日全部成分串在单引号字段内） | 1996-01-02 → 2026-08-18，**2720 个快照**（非逐日，2019 起月度级） | git；文件名固定含 "(Updated)"，无 tag，需靠末行日期判新鲜度 | ① 无 Reason；② **2019 起稀疏、最大间隔 91 天**（R6）；③ VMW/SPLK/SGEN/CREE 完全缺席（R7）；④ 无退市价（README 自认需买 Norgate/eoddata）；⑤ **1996–2019 段源自 Andreas Clenow《Trading Evolved》随书文件、2019 起才由作者据 Wikipedia 手工续更**（README 原文，对抗复核 2026-09-16 订正：原稿写"源头同为 Wikipedia"是把段与段混同；Wikipedia 2026-08 搬家只影响更新段） | MIT | **verified**（R6/R7 本轮下载解析） |
| **fja05680/sp500 — `sp500_ticker_start_end.csv`** | https://raw.githubusercontent.com/fja05680/sp500/master/sp500_ticker_start_end.csv | CSV：`ticker,start_date,end_date` | 28,058 字节；同一 ticker 可多段；`end_date` 空 = 仍在指数 | 同仓 git | ① 无 Reason；② 不给改名映射（只能从"旧止/新起同一天"间接推断）；③ 代码复用会混淆（Q 两段） | MIT | **verified**（R8） |
| **joeyfife/point-in-time-sp500** | https://github.com/joeyfife/point-in-time-sp500 | JSON：`{current:[503], changes:[{date,added,removed}×402]}` + stdlib 加载器 | 事件 1976-07-01 → 2026-06-30；current 快照 2026-06-30 | git；快照日期写在数据里 | ① **current 与 changes 自相矛盾**（R9）；② 滞后 ~2.5 个月；③ 无 reason；④ README 自认 Wikipedia 日期可能是公告日而非生效日 | 代码 MIT / 数据 CC BY 4.0 | **verified**（R9 本轮复验） |
| Zenodo「Point-in-Time S&P 500 Membership Dataset」(Juranek) | https://zenodo.org/records/20543614 | CSV `sp500_membership.csv`(27.2 kB) + `fetch_prices.py` | PIT 自 2015-01-01；更早回填至 1976-07-01 但自述 **"not PIT-accurate before 2015"**；756 个 ticker | Zenodo DOI 版本化，v1.0.0（2026-06-04） | ① 一次性冻结快照；② 2015 前非 PIT 准确；③ 无 reason；④ 与 SSRN 6878588 同作者同源，不构成独立冗余 | CC BY 4.0 | reported |
| unliftedq/index-constitution | https://github.com/unliftedq/index-constitution | CSV（history/latest/event）+ pip 包 | 覆盖含 S&P 500 五指数；**起始日 README 未载（未证实）** | git（仅 23 commits） | ① 起始日与更新频率均未载；② 全时段统一用"当前 ticker"表示，早期代码与当时实际不符；③ `is_member()` 严格匹配、不解析旧 ticker | MIT | reported |
| hanshof/sp500_constituents + 自动 fork（chinobing/hpitta26/jec324） | https://github.com/hanshof/sp500_constituents | CSV（hanshof 本体实测只有 `sp500_constituents.csv` / `sp_500_historical_components.csv` + `sp500.py`；原稿列的 `changes_since_1996` **在 hanshof 并不存在**，那是 chinobing fork 的文件——对抗复核 2026-09-16 就地修正） | 自述 1996 → present | git（hanshof 833 commits；chinobing 1,990 commits，Actions 日更，页面显示 2026-09-15 16:31:31） | ① fork 谱系混乱、上游与 fork 可能不同步；② 同源 Wikipedia；③ 无 reason；④ 无价格 | hanshof MIT（repo 页实测）；chinobing LICENSE 实测为 **MIT**（对抗复核 2026-09-16 由"内容未取到"升级） | reported |
| riazarbi/sp500-scraper | https://github.com/riazarbi/sp500-scraper | CSV + parquet，按 `YYYYMMDD` 命名 | iShares 起 2006-10-31（**含 ISIN**）／Wikipedia 起 2007-03-07（CIK 自 2014-05-12）／tidyquant 起 2022-11-08（**含 SEDOL/CUSIP**） | git；每工作日各源抓一次 | ① **页面未声明任何 license → 法务上不可直接入仓**；② 无 reason；③ Wikipedia 支线剔除了会大幅改动符号的修订，可能漏掉真实批量换手 | **无许可（缺口）** | reported |
| bkestelman/sp500_historical_components | https://github.com/bkestelman/sp500_historical_components | CSV（`sp500_monthly.csv`，月度粒度） | 未载（推断停更） | git（仅 15 commits，页面未显示最后提交日期） | ① 月度粒度；② 停更；③ **方法前置假设（变更表在主条目）已于 2026-07/08 失效** | MIT | reported |
| yfiua/index-constituents | https://github.com/yfiua/index-constituents | CSV/JSON 双份 + GitHub Pages 直链 | **S&P 500 仅 ~2023-07 起 → 实质约 3 年**（本清单覆盖最短） | 按 `$YYYY/$MM/` 路径 + git；Actions 月度 | ① 历史太短；② 月度粒度；③ 依赖第三方快照站（Slickcharts） | Apache-2.0 | reported |
| datasets/s-and-p-500-companies | https://github.com/datasets/s-and-p-500-companies | CSV（`Symbol,Security,GICS Sector,GICS Sub-Industry,Headquarters Location,Date added,CIK,Founded`） | **仅当前 500 成分**，`Date added`/`CIK` 可作部分 PIT 信号 | git 提交史 | 无剔除日期 → 不能单独构成 PIT；本仓 `data_refresh.py:663-667` 只读了 Symbol/Security/GICS Sector 三列 | 数据 PDDL、代码 MIT/BSD（README 原文 "Open Data Commons Public Domain Dedication and License … All code is licensed under the MIT/BSD license"；对抗复核 2026-09-16 由"未证实"升级） | verified（本仓在用） |
| ozkanpakdil/top-us-stock-tickers（**降级为"窗口过短的日更源"**） | https://github.com/ozkanpakdil/top-us-stock-tickers | CSV（`tickers/sp500.csv` 当前成分 + `tickers/all.csv`） | 仅当前成分（README 原文 "Wikipedia is used only to determine current S&P 500 membership."），**但其 git 历史是逐交易日快照**（README 原文 "That git history **is** the time series: one commit per trading day, each holding a full snapshot of every US ticker"） | 每日 10:00 UTC（README 原文，非"工作日"）；实测 `tickers/sp500.csv` 于 2026-08-10→2026-09-15 有连续提交 | 建仓 **2026-07-17**，窗口仅 ~2 个月 → 仍不作 PIT 来源；但原稿"**无任何历史** → 明确排除"不成立（对抗复核 2026-09-16 就地修正：有日更历史，只是太短） | MIT（repo 页实测，对抗复核升级） | reported |

### 3.2 付费 / 学术 / 官方源（各一行，不深入）

| 名称 | URL | 覆盖 | 门槛与形态 | 可信度 |
|---|---|---|---|---|
| EODHD | https://eodhd.com/financial-apis-blog/sp-500-historical-constituents-data | 连续历史自 **2012-04-04**；更早离场者缺失（唯一例外 Lehman 2008）。字段含 `IsDelisted` | 含在任意 Fundamental Data 套餐内；历史权重需另购 Indices API | reported |
| Sharadar（Nasdaq Data Link）`sp500` 表 | https://sharadar.com/docs/sp500 | 自 **1998-01**；列 `date/action/ticker/name/contraticker/contraname/note`（**天然成对，含对手方**）；每日 19:00 ET | Fundamentals / Prices / Bundle 订阅 | reported |
| Norgate Data（US Historical Index Constituents） | https://norgatedata.com/data-content-tables.php | `$SPX` 成分自 **1957-03（指数成立）**；退市证券用 `ALOG-201806` 带最后交易日后缀的代码 | 需 US Stock Market 订阅的 Platinum 或 Diamond 档；**零售源里覆盖最深** | reported |
| xfinlink（freemium） | https://xfinlink.com/pricing ；博客 https://xfinlink.com/blog/sp500-membership-tenure-survival-python | `/v1/index/{index}?as_of=`；博客原文 "The S&P 500 membership event log runs from 3 July 1957 to 7 May 2026 and holds 2,605 dated additions and removals."（对抗复核 2026-09-16 逐字核对：两 URL 分工——覆盖面在博客、定价在 pricing 页；原稿只挂 pricing，属出处不完整，已补） | Free $0（**仅 1 年历史**、100 req/日）/ Pro $29 / Max $79 / Redistribution $249 | reported |
| CRSP via WRDS —— 学术金标准 | https://wrds-www.wharton.upenn.edu/pages/grid-items/downloading-the-sp-500-constituents/ | 教程页未载日期覆盖；页面自述 `_Requires a subscription to CRSP_` 且需登录 | 机构级门槛 | reported |
| S&P DJI 官方（一手权威） | https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-us-indices.pdf | 方法学 PDF（June 2026）+ press.spglobal.com 逐条变更公告（Wikipedia 的 ref 多指向此） | **spglobal.com 从本沙盒返回 HTTP 403**，授权形态与历史成分可否单独购买**未证实** | unverified |
| Financial Modeling Prep「Historical S&P 500」 | https://site.financialmodelingprep.com/developer/docs/stable/historical-sp-500 | 文档页 **2026-09-16 对抗复核实测可达（HTTP 200，非 403）**：自述含"增删 + 日期 + 原因"与市值变化，端点为 `https://financialmodelingprep.com/stable/historical-sp500-constituent`；**覆盖起点与是否含退市标的的价格仍未载**（该页自述无起止年份） | 商业订阅（免费档存在，粒度未载） | reported（由 unverified 上调；覆盖起点仍 unverified） |
| Kaggle「S&P 500 Holdings and Weights (SPY, 2000–2024)」 | https://www.kaggle.com/datasets/devaangbarthwal/s-and-p-500-holdings-and-weights-spy-2000-2024 | 页面正文未渲染，仅剩标题；**且 SPY 持仓 ≠ 指数成分**（含现金与衍生品残差） | 未证实 | unverified |

### 3.3 券商证券列表与行情通道（Futu / Longbridge）

| 能力 | URL | 事实 | 对本任务的意义 |
|---|---|---|---|
| Futu `request_history_kline` | https://openapi.futunn.com/futu-api-doc/en/quote/request-history-kline.html | **v10.10**（对抗复核 2026-09-16 实测页头为 "Futu API Doc v10.10"；原稿 v10.9 已过时）；美股日线近 20 年、≤60 分钟近 8 年、turnover 仅 2015-10-12 后；60 次/30 秒。**全页无 delisted/delisting/suspended 任何字样**（中英两次抓取） | 退市标的是否可请求**官方零文档 → 待 T1.2 实测** |
| Futu `get_stock_basicinfo` | https://openapi.futunn.com/futu-api-doc/en/quote/get-static-info.html | 有 bool `delisting`（原文 "Whether is delisted or not."）；Tips 原文：对程序无法识别的标的（含 "stocks that have been delisted a long time ago and non-existent stocks"）本接口仍返回信息、name 显示 `unknown stock`；对照句**逐字**为 "This interface is different from other market information interfaces. When other interfaces get input stocks that the program cannot recognize, they will reject the request and return the error description 'unknown stock'."（对抗复核 2026-09-16 订正：原稿引文 "Other market data interfaces will reject…" 是意译而非原文） | 最接近官方说法的证据；**"长期退市"与"已退市但被识别"边界未定义** |
| Futu `SecurityStatus` 枚举 | https://openapi.futunn.com/futu-api-doc/quote/quote.html | `SecurityStatus_Delisted=13`、`SecurityStatus_ChangedCodeTradeEnd=17`（旧代码交易关闭）、`ChangedPlateTradeEnd=16` | 数据模型承认退市与旧码存在；**但不说明能否取历史 K 线** |
| Futu `GetCodeChange` | https://hex.pm/packages/futu/2.10.0/files/lib/futu/protobuf/Qot_GetCodeChange.proto | Proto 注释「股票代码更换信息，**目前仅有港股数据**」；类型仅 GemToMain/Split/Joint 等，**无美股、无 delisting** | 美股改名在 Futu 侧**无权威映射**，须自建 |
| Longbridge 历史 K 线 | https://open.longbridge.com/zh-CN/docs/quote/pull/history-candlestick | US 日/周/月/年自 **2010-06**、分钟自 2003-09；月度标的额度 100–3000；错误码 301603 无行情 / 301604 无权限 / 301607 超额度。**无退市字样** | 即使额度恢复，**2010 前美股 PIT 在 Longbridge 侧不可行**；本账户实测 0/0（E4） |
| Longbridge 最近 K 线 | https://open.longbridge.com/docs/quote/pull/candlestick | 单次 count ≤1000 | 退市标的是否返回空：**无文档 → 待 T1.2 实测** |
| Longbridge `TradeStatus` | https://github.com/longbridge/openapi-protobufs/blob/main/quote/api.proto | `DELISTED=2`、`CODE_MOVED=5`、`SUSPEND_TRADE=10`；**仅 `SecurityQuote`（实时行情）暴露 `trade_status`，`SecurityStaticInfo` 与 K 线均不含** | 不能据此判定历史数据可得性 |
| Longbridge `security-list` / `constituent` | https://open.longbridge.com/zh-CN/docs/cli/market-data/security-list | `security-list [US\|HK\|CN\|SG] [--page N] [--count N]`；**"夜盘可交易证券 / overnight-eligible securities"的措辞出自本机 CLI `--help`（v0.28.5），该文档页本身只说"列出指定市场的证券标的…会随标的资格变化而更新"**（对抗复核 2026-09-16 就地修正出处）；`constituent .SPX.US` 给**当前**成分（美股 ETF 走 SEC EDGAR N-PORT）。两者都不在 provider 白名单（`longbridge.py:29-47`） | 只能取当前截面；**无历史成分** |
| Longbridge `static`（股本） | https://open.longbridge.com/docs/quote/pull/static | CLI v0.28.5 `--schema` 实测字段 `total_shares / circ._shares / lot_size / eps / bps / dividend`。**白名单里有 `static`（longbridge.py:31），全仓无调用方** | 股本主源的现实候选；**是否同受"历史区间额度 0/0"限制未实测（未证实）** |

### 3.4 字段与目录源（EDGAR / 本仓）

| 名称 | URL | 事实 | 缺口 |
|---|---|---|---|
| SEC EDGAR `companyconcept` / `companyfacts` | https://www.sec.gov/search-filings/edgar-application-programming-interfaces | 实测 AAPL 四端点全 200；`dei:EntityCommonStockSharesOutstanding` 70 条 fact（10-Q 52 / 10-K 17 / 10-K/A 1）；官方原文 "do not require any authentication or API keys"；速率 **10 req/s** + 必须声明 User-Agent | **Alphabet(CIK0001652044) 的 dei 端点实测 404**；BRK dei 仅 7 条、止于 2011-04-29 且含 `val=0`；多类股分类维度在 JSON 里不可见 |
| SEC EDGAR `submissions` | https://data.sec.gov/submissions/CIK0000320193.json | 含 `formerNames` **带起止日期的改名历史**（AAPL：APPLE INC 2007-01-10..2019-08-05 / APPLE COMPUTER INC 1994-01-26..2007-01-04）+ `tickers` + `exchanges` | **合并事件不直接给**，需靠 8-K/并购申报解析；无退市日期字段 |
| `security_catalog.json` | 生成器 `src/quant_system/data/security_catalog.py` | 见 E1；字段含 `sector`/`industry` | 结构性剔除退市标的 → 只能当 ticker 主数据/行情通道 |
| FinanceDatabase | https://github.com/JerBouma/FinanceDatabase | CSV 列含 `sector,industry_group,industry,...,isin,cusip,figi,delisted`；本仓 pin 到 commit `5865ce3b…` | 见 E2；只有当前截面 |
| `universes/pit.py` | `src/quant_system/universes/pit.py`（77 行） | 已有 `PitUniverseStore.universe_at()` 与 `UniverseMembershipMode` 三值 | **不承载"逐日历史成员"**；拿到 fja05680 数据也需先扩枚举与 seed 注入路径 |

---

## 4. 退市 / 改名 / 合并处理规则（v1）

以下规则是**可执行定义**，每条注明依据；凡依据为空的一律标「待 T1.2 实测」。

| # | 规则 | 可执行定义 | 依据 |
|---|---|---|---|
| **R-1** | **改名（ticker change，同一上市实体）** | 历史**归并到新代码**（同一 `entity_id` 下挂 `symbol_history`），旧代码保留为 **alias 记录**（`alias_of = 新代码`，`alias_valid_from/to` 记录换码生效日）。禁止把改名当作两次成分事件（不得产生"旧码离场 + 新码入场"两条独立事件） | fja05680 `sp500_ticker_start_end.csv` 已按"旧止日 = 新起日 == 换码日"记录交棒（R8：WLTW→WTW 2022-01-10、CDAY→DAY 2024-02-01、FLT→CPAY 2024-03-25、FB→META 2022-06-09、ANTM→ELV 2022-06-28、NLOK→GEN 2022-11-08）；SEC `submissions.formerNames` 提供带起止日期的改名史（CIK 恒定） |
| **R-2** | **改名事件的权威锚** | 换码生效日以「新代码在数据集中首次出现日 = 旧代码最后出现日」为准；冲突时以 **SEC CIK** 为实体主键而不是 ticker | 同上；fja05680 的"旧止=新起"在 6 组样本上一致；joeyfife 因缺 rename 事件而自相矛盾（R9），故不能作为 rename 依据 |
| **R-3** | **收购退市（acquisition-delisted）** | 历史**截止于最后交易日**（`delisting_date`），样本中**保留为 survivorship 对照**（不得从历史池中静默剔除）；离场后不再产生成分事件，但保留在"曾存在"集合中用于生存偏差校验 | Wikipedia 变更表成对记录（"AMD acquired Xilinx" / "Elon Musk acquired Twitter" / "Johnson & Johnson acquired Abiomed"…）；fja05680 的 `end_date` 与之逐条吻合（R8） |
| **R-4** | **破产 / 接管（bankruptcy-receivership）** | 同 R-3（历史截止于最后交易日、保留为对照），但**归因码单列** `delist_reason=bankruptcy`，不并入 acquisition | Wikipedia 表原文：SIVB/SBNY/FRC 三行均写明 "The FDIC placed ... into receivership"（2023-03-15 / 2023-03-15 / 2023-05-04） |
| **R-5** | **并购中"被收购方"的方向判定** | 表中每行 Removed 侧 = 离场方；**解析必须按列索引绑定，禁止丢弃空单元格**（否则 42/407 行会位移，把"离场"读成"加入"） | R4 本轮复验：`June 30, 2026 / 空 / 空 / CAG / [[Conagra Brands]] / Market capitalization changes.` |
| **R-6** | **代码复用（ticker reuse）** | ticker **不是唯一键**。同一代码在不同区间可指向不同实体（`Q`：2000-07-06→2011-04-01 与 2025-11-03→；`FB`/`ANSS` 在 Futu 命名空间已指向 ETF 路由）。所有 join 必须以 `(entity_id, date)` 为键 | R8（Q 两段）；R10（FB-US → `/etfs/FB-US`、ANSS-US → `/etfs/ANSS-US`） |
| **R-7** | **合并（merger，双方均存续）** | 无事件时按两个独立实体处理，合并生效日两侧均在册（`Added` 与 `Removed` 同行的情形按 R-5 判向）。机器可读来源**缺位** → 规则 v1 只做到"不误删" | 本次未盘点合并的机器可读来源（SEC `submissions` 只覆盖改名）；**待 T1.2 实测** |
| **R-8** | **指数除名但仍在交易**（对照类，如 **WHR 2024-03-18** "Market capitalization changes"） | **不得**标为 delisted；只是成分资格结束，行情通道应仍可取（WHR 在 futunn.com 实测 HTTP 200） | Wikipedia 表原文（"Market capitalization changes."）；fja05680 `sp500_ticker_start_end.csv` 为 `WHR,1996-01-02,2024-03-18` 与之一致；futunn 实测 2026-09-16。⚠️ **原稿举 DISH 有误**：DISH 于 2023-06-20 除名时确实仍在交易，但该 ticker 其后并入 EchoStar，**2026-09-16 实测 `DISH-US` → 302→/404、`SATS-US` → 200**，作"仍在交易"对照已失效 → 换成 WHR（对抗复核就地修正） |
| **R-9** | **券商侧的可用性判定** | 空结果一律按「不可用」处理，**禁止跨源静默补洞**；每条记录须带 `source / interface / as_of / ret_str` | Futu 文档对退市零提及、`unknown stock` 兜底语义；Longbridge `trade_status` 只在实时行情面；本仓既有口径（`docs/audits/2026-09-11-longbridge-futu-data-sources.md`「exit0+空list 必须按数据不可用处理」） |

> **规则 v1 的已知不可闭环项**：改名在免费源里只有 ~6 组样例级的交棒记录，**没有一份完整的 ticker→ticker 映射表**；合并没有任何免费机器可读来源；退市日期没有权威结构化字段（`datasets` 与 FinanceDatabase 都只有"是否退市"标志且后者不可靠）。→ 这三项都必须靠 R-2 的 CIK 主键 + 自建 `symbol_history` 表来兜，**T1.2 需把这三项列为验收项**。

---

## 5. 推荐主 / 备来源

**主来源（配对使用，缺一不可）：**

1. **成员快照主档 = `fja05680/sp500` 的 `S&P 500 Historical Components & Changes (Updated).csv`**
   满足全部四项硬条件：公开可得 ✅（raw.githubusercontent，无需认证）、版本化 ✅（MIT + git，文件名内嵌更新日）、含被剔除成分 ✅（AAMRQ/ABKFQ/WNDXQ/TWTR/FRC/ATVI/SIVB/XLNX 均在）、能给出事件日期 ✅（快照日期 + `sp500_ticker_start_end.csv` 的 start/end）。
   理由：它是唯一同时提供**逐快照全员名单 + 逐 ticker 起止区间**的免费产物，是 PIT 重建的直接输入。
   **必须同时记录的三条保留意见**：① 2019 起密度降到 13–27 快照/年、最大间隔 91 天（R6）→ 只能支持"低频 PIT"，**不得声称逐日精度**；② VMW/SPLK/SGEN/CREE 完全缺席（R7）；③ 无 Reason、无退市价。

2. **事件与原因主档 = Wikipedia「Historical components of the S&P 500」**
   提供 fja05680 缺失的 `Reason`（并购/分拆/破产/市值变化）与官方公告 ref，是 R-3/R-4 归因码的**唯一免费依据**。
   **必须同时记录的保留意见**：页面 2026-08-11 才创建、42/407 行空白、改名只残留 5 行、主条目已无此表 → 抓取器必须打新地址，且**解析为空时必须报错**。

**备选：`joeyfife/point-in-time-sp500`（CC BY 4.0，独立实现，作第三方交叉校验）**
用途仅限**交叉校验**：它的 402 条事件与 Wikipedia 表可逐条比对以量化漏记率。**不可作 rename 依据**（R9 已证其 current/changes 自相矛盾）。滞后 ~2.5 个月。

**明确不推荐**：`riazarbi/sp500-scraper`（无 license，法务不可入仓，但其 ISIN/CUSIP/SEDOL/CIK 多源归档是未来做 ID 归一的最现实素材，**若要使用必须先取得许可**）、`yfiua`（S&P 500 仅约 3 年）、`bkestelman`（月度 + 方法前置假设已失效）、`ozkanpakdil`（git 历史仅 ~2 个月，2026-07-17 建仓）。

**跨源硬约束（写进 T1.2 验收条件）**：上述免费源的**更新路径同源 Wikipedia**（S1；fja05680 的 1996–2019 冻结段除外，见 §3.1 ⑤），因此「多源交叉」**不能**对冲 Wikipedia 的结构性事故与 2026-08 搬家类回归。要取得真正的冗余，必须引入至少一个非 Wikipedia 上游：**EODHD（2012 起，门槛低）或 Sharadar（1998 起，含对手方）**；若 T1.3 需要 2012 年前或退市标的**价格**，则只有 **Norgate（1957 起，退市码带日期后缀）** 或 CRSP 可解。

---

## 6. 60 只抽样规则（供 T1.2 执行）

| 层 | 数量 | 定义 | 选取口径 |
|---|---|---|---|
| **A 层** | **40** | 当前高流动性大盘 | 以「基准快照日」的在册成分为准，取市值/成交额居前的成分；**强制跨 GICS 11 个 sector，每 sector ≥2 只、单 sector ≤6 只**（避免科技股独占）；40 只中至少 3 只是多类股/双代码结构（BRK.B、GOOG/GOOGL、FOX/FOXA）以测 ticker 口径归一 |
| **B 层** | **10** | 当前中盘 | 同快照内市值排名约 150–400 的成分为主，覆盖 ≥5 个 sector；至少 2 只为近期入指（`Date added` < 12 个月），用于测"新入指标的的历史深度" |
| **C 层** | **≥12（本文给 18 只，留冗余）** | 退市或改名标的 | **三类事件各 ≥3 只**：收购退市 9 / 破产接管 3 / 改名 5（=17 只）；另加 1 只"指数除名但仍在交易"的**对照**（**WHR**，取代原 DISH，见 §4 R-8）。⚠️ 对抗复核 2026-09-16 就地修正：原稿写"另加 1 只'旧码被复用'的负向判例（FB）"是**重复计数**——FB 已在改名类第 17 行、且第 8 行 ANSS 已是同型"旧码被复用"负向判例，无需另加 |
| 合计 | **60–68** | — | C 层 18 只占合计 68 只的 **26.5%**；⚠️ 原稿写"≥28% 为生存偏差敏感样本"是**算术错误**（18/68 = 26.47%；A+B=50 固定时该比例恒 <28%）——对抗复核 2026-09-16 就地修正。仍显著高于计划 T1.2 的下限要求（≥10 只退市/改名） |

**比例设计说明（本文自定，非计划建议）**：⚠️ 对抗复核 2026-09-16 就地修正——原稿写"相对计划建议的 40/10/10"，但计划 `docs/plans/2026-09-14-alpha-research-reset.md` 的 T1.2 只规定"60 只"与"含 ≥10 只退市或改名标的"，**并无 40/10/10 建议**；40/10/18 是本文的设计。C 层从 10 提到 18 的理由：研究阶段已证**改名在免费源里近乎不可解**（S4）——若 C 层只放 10 只，无法同时覆盖三类事件且留出实测失败冗余；A 层维持 40 以保证「跨 11 个 sector × ≥2」的分散度硬约束不被挤压。

**基准快照日（必须写进产物）**：A/B 层以 **fja05680(Updated).csv 的最后一个快照日**为基准（当前为 **2026-08-18**），并同时记录 Wikipedia 新表的最后一次修订时间戳（当前 **2026-08-23T16:26:12Z**）；两值不一致时以较晚者为"数据新鲜度上界"并显式标注滞后天数。C 层不使用统一快照日，而是**每只标的以"其退市/换码前最后一个交易日"**为观察窗起点，窗长为退市前 12 个月。

**取数纪律**：每只标的记录 `symbol / entity_id / as_of / 来源 / 接口 / ret_str / 复权锚 / 是否扣额度`；A/B 层与 C 层的失败**分开统计**，C 层空结果按「不可用」处理（R-9）。

---

## 7. C 层候选清单（18 只，每只附事件、日期与出处）

**日期置信说明**：标 ✅ 的日期已在 **Wikipedia 变更表原文**与 **fja05680 `sp500_ticker_start_end.csv`** 两处对上（同一日期；对抗复核 2026-09-16 逐条复跑，18 只中 17 只成立）；标 △ 的**只有单源**（第 16、17 行：第 17 行只有 fja05680 交棒记录、第 16 行只有 Wikipedia 且两源日期不符）；标 ⚠️ 的事件日期**未取到一手来源**，仅作负向判例使用。

> 对抗复核 2026-09-16 附注：第 18 行原为 DISH（⚠️ 该 ticker 已失效，改 WHR）；第 8 行 ANSS 已实测**两源同日**（Wikipedia 2025-07-18 "Synopsys acquired Ansys." 与 fja05680 `ANSS,2017-06-19,2025-07-18`），故 ✅ 成立。

| # | symbol | 事件类型 | 事件日期 | 日期置信 | 预期可取性（研究推断，**全部待 T1.2 实测**） | 出处 |
|---|---|---|---|---|---|---|
| 1 | **ATVI** | acquisition-delisted（Microsoft 收购） | 2023-10-18 | ✅ | Futu 网页端 404；历史 K 线**未知**；fja05680 有完整区间 2015-08-31→2023-10-18 | Wikipedia 表原文 "Acquisition of Activision Blizzard by Microsoft."；fja05680 start_end |
| 2 | **SIVB** | bankruptcy-receivership（FDIC 接管） | 2023-03-15 | ✅ | 同上；破产类应单独归因（R-4） | Wikipedia 表 "The FDIC placed SVB's main subsidiary, Silicon Valley Bank, into receivership."；fja05680 start_end |
| 3 | **SBNY** | bankruptcy-receivership（FDIC 接管） | 2023-03-15 | ✅ | 同日双破产样本，可测接口是否对"同日多标的"有额度差异 | Wikipedia 表 "The FDIC placed Signature Bank into FDIC Receivership."；fja05680 start_end |
| 4 | **FRC** | bankruptcy-receivership（FDIC 接管） | 2023-05-04 | ✅ | 同上 | Wikipedia 表 "…placed First Republic Bank into receivership."；fja05680 start_end |
| 5 | **XLNX** | acquisition-delisted（AMD 收购） | 2022-02-15 | ✅ | **FinanceDatabase 仍标未退市（E2）** → 交叉验证两库边界 | Wikipedia 表 "Advanced Micro Devices acquired Xilinx."；fja05680 start_end |
| 6 | **TWTR** | acquisition-delisted（私有化退市） | 2022-11-01 | ✅ | **唯一在 futunn.com 仍返回 200 的退市码**（R10）→ 优先判例，最可能可查 | Wikipedia 表 "Elon Musk acquired Twitter."；fja05680 start_end；futunn 网页实测 |
| 7 | **ABMD** | acquisition-delisted（J&J 收购） | 2022-12-22 | ✅ | 语义判例：unliftedq 明确说 ABMD "历史成员身份仍有效但代码已停止交易" → 测"资格 vs 交易"分离 | Wikipedia 表 "Johnson & Johnson acquired Abiomed."；fja05680 start_end |
| 8 | **ANSS** | acquisition-delisted（Synopsys 收购） | 2025-07-18 | ✅ | **旧码已被 Futu 复用为 ETF 路由（301→/etfs/ANSS-US）** → 负向判例，测"静默取到错误标的" | Wikipedia 表 "Synopsys acquired Ansys."；futunn 实测（本轮新增） |
| 9 | **JNPR** | acquisition-delisted（HPE 收购） | 2025-07-09 | ✅ | 最近期退市样本，测"刚退市标的"的滞后 | Wikipedia 表 "Hewlett Packard Enterprise acquired Juniper Networks."；fja05680 start_end |
| 10 | **HES** | acquisition-delisted（Chevron 收购） | 2025-07-23 | ✅ | 同上 | Wikipedia 表 "Chevron acquired Hess."；fja05680 start_end |
| 11 | **MRO** | acquisition-delisted（ConocoPhillips 收购） | 2024-11-26 | ✅ | 2024 样本，补年份分散 | Wikipedia 表 "ConocoPhillips acquired Marathon Oil."；fja05680 start_end |
| 12 | **CTLT** | acquisition-delisted（Novo Holdings 收购） | 2024-12-23 | ✅ | 2024 样本 | Wikipedia 表 "Novo Holdings A/S acquired Catalent."；fja05680 start_end |
| 13 | **WLTW → WTW** | rename（换代码） | 2022-01-10 | ✅ | 测"历史跟新码还是旧码"；fja05680 记为同一天交棒 | Wikipedia 表 "Willis Towers Watson changed its ticker symbol from WLTW to WTW."；fja05680 start_end |
| 14 | **CDAY → DAY** | rename（换代码） | 2024-02-01 | ✅ | 同上；注 DAY 已于 2026-02-09 再次离场（fja05680）→ 可测**二次事件** | Wikipedia 表 "Ceridian changed its ticker symbol from CDAY to DAY."；fja05680 start_end |
| 15 | **FLT → CPAY** | rename（公司改名） | 2024-03-25 | ✅ | 同上（公司改名 + 换码） | Wikipedia 表 "FLEETCOR Technologies changed its name to Corpay."；fja05680 start_end |
| 16 | **Q → IQV** | rename（换代码） | 2017-11-15 | △（**对抗复核 2026-09-16 由 ✅ 降级**：fja05680 `sp500_ticker_start_end.csv` 里 `Q,2000-07-06,2011-04-01` 与 `IQV,2017-08-29,`（外加 `Q,2025-11-03,`），**两处都没有 2017-11-15**，故该日期只有 Wikipedia 一源，且 fja05680 并未把 Q→IQV 记成"同一天交棒"） | **`Q` 于 2025-11-03 被另一实体（Qnity 分拆）复用** → ticker 复用负向判例（R-6） | Wikipedia 表 "QuintilesIMS changed its name to IQVIA and ticker symbol from Q to IQV."；fja05680 start_end（Q 两段，但与 2017-11-15 不符）；Wikipedia 表 2025-11-03 行 |
| 17 | **FB → META** | rename（换代码） | 2022-06-09 | △（**不在 Wikipedia 表**） | 负向判例：`FB-US` 在 Futu 已指向 **ETF** 路由；joeyfife 的 current/changes 因此自相矛盾（R9） | fja05680 start_end（FB 止 / META 起同日）；futunn 实测 301→/etfs/FB-US；joeyfife membership.json 比对 |
| 18 | **WHR**（原 DISH，对抗复核 2026-09-16 就地替换） | index-removal-但**仍在交易**（对照，**非退市**） | 2024-03-18 | ✅（Wikipedia 与 fja05680 `WHR,1996-01-02,2024-03-18` 同日期；另有 futunn 实测） | 对照组：测"指数除名 ≠ 退市"，行情通道应仍可取——**futunn 实测 `WHR-US` → 200** ✅。⚠️ 原稿用 DISH：DISH 除名时固仍在交易，但该 ticker 2023 年后并入 EchoStar，**2026-09-16 实测 `DISH-US` → 302→/404（`SATS-US` → 200）**，已不能作"仍在交易"对照 | Wikipedia 表 "Market capitalization changes."（2024-03-18 行，removed WHR）；fja05680 start_end；futunn 实测 2026-09-16 |

**⚠️ 仅登记为未证实的研究记录（不作实测判例，除非 T1.2 先拿到一手日期）**：ANTM→ELV、NLOK→GEN、CREE→WOLF（改名；均不在 Wikipedia 表，fja05680 只有 ANTM/NLOK 的交棒、CREE/WOLF 全缺席）；VMW / SPLK / SGEN（研究阶段记为 2023–2024 收购退市，但 **本轮在 Wikipedia 新表、fja05680 两个 components 文件、joeyfife membership.json 中 grep 均 0 命中**，且 2025-12 与 2024-12 的主条目历史版本同样不含，**其 S&P 500 成分身份与移除生效日未能用一手来源证实**；futunn 网页端均为 404）。→ 这三组说明「免费源的事件库不完整」这一事实本身，值得 T1.2 用官方公告单独核。

---

## 8. 解析纪律与已知失败模式（写进 T1.2 实现约束）

| # | 失败模式 | 现象 | 约束 |
|---|---|---|---|
| F1 | **静默 0 行** | 按老位置解析主条目会拿到空表而不报错（R1） | 解析结果行数 < 阈值时必须**抛错**；把"预期最小行数"写成断言 |
| F2 | **列位移** | 丢弃空单元格会把 `CAG 离场` 读成 `加入 CAG`（R4，本轮已复现） | 按**列索引**绑定；空单元格保留；写单元测试覆盖 `June 30, 2026` 这类行 |
| F3 | **ticker 复用** | `Q` 两段；`FB-US`/`ANSS-US` 指向 ETF（R6/R10） | 主键用 `(entity_id, date)`；join 前做"该 ticker 在目标日是否属于同一实体"的校验 |
| F4 | **代码口径不一** | 至少 4 种：点号（BRK.B/BF.B）、连字符（BRK-B，Yahoo/yfiua）、破产 Q 后缀（AAMRQ/ABKFQ/WNDXQ/RSHCQ）、Norgate 日期后缀（ALOG-201806） | 建统一归一映射层；**本次未找到任何现成跨口径映射表（未证实其存在）** |
| F5 | **快照稀疏被当成逐日** | fja05680 2019 起 13–27 快照/年、最大间隔 91 天（R6） | 产物必须写 `snapshot_coverage` 与 `max_gap_days`；不得声称逐日精度 |
| F6 | **current 与 changes 不一致** | joeyfife：current 有 META 无 FB，changes 无 rename（R9） | 用 current 快照与事件日志回放对账；不一致即报错 |
| F7 | **同一实体被计成两次成分事件** | 改名若按老表当成"旧码离场 + 新码入场"会灌水成分换手率 | 先做 R-1 的实体归并，再统计换手 |

---

## 9. 待 T1.2 实测确认清单

**券商侧（判例集见 §7）**

1. Futu `get_stock_basicinfo` 对 TWTR/SIVB/FRC/ATVI/XLNX/VMW/SPLK/SGEN 的 `delisting` 取值与 `name` 是否为 `unknown stock`；"长期退市"与"已退市但被识别"的边界。
2. Futu `request_history_kline` 对上述标的：退市前区间 + **跨退市日区间**是否返回数据；`ret/str` 取值；**是否扣额度**（前后跑 `get_history_kl_quota` 对比）。
3. Longbridge `kline --count N`（最近 K 线，不耗历史区间额度）对退市标的是否返回空；`quote` 的 `trade_status` 是否返回 DELISTED=2 / CODE_MOVED=5。
4. Longbridge `static`（股本）**是否同受"历史区间额度 0/0"限制** → 若受限，股本主源改走 SEC EDGAR。
5. 三类事件各至少一例（纯改名 CDAY→DAY / 纯退市 FRC / 退市+改名 ANTM→ELV）逐例记录：接口、ret/str、日期范围、复权锚、是否扣额度。
6. **FB→META 历史挂在旧码还是新码**：Futu/Longbridge 均无官方说法；Futu 网页端已证 FB-US 被解析为 ETF，**不能依赖 Futu 做改名解析**。

**数据集侧**

7. 用 Wikipedia 新表 407 行与 joeyfife 402 条事件**逐条比对**，量化漏记率与公告日/生效日偏移。
8. 用 S&P DJI 官方公告（press.spglobal.com，**本沙盒 403，需另找可达路径或人工核**）核 Wikipedia 表的漏记，重点核 VMW/SPLK/SGEN 与 42 个空白行。
9. 确认 fja05680 的 `(Updated).csv` 与 `sp500_ticker_start_end.csv` 之间的自洽性（本轮 R6/R8 只做了抽样）。
10. `riazarbi/sp500-scraper` 的许可状态（**当前无 license → 未取得许可前不得入仓**）。

**本仓侧**

11. `universes/pit.py` 的 `UniverseMembershipMode` 需新增承载"逐日历史成员"的枚举值 + seed 注入路径（E3）。
12. 退市标的**价格**来源决策（免费路线到此为止，S3）→ 需在 T1.3 前定 Norgate / Sharadar / CRSP 的采购与预算。
13. ticker 归一映射层的落点与 `symbol_history` 表结构（R-1/R-2/R-6），以及它与 `security_catalog` 的关系（后者结构上剔除退市标的）。

---

## 10. 引用来源（截至 2026-09-16）

Wikipedia：`Historical components of the S&P 500`（action=raw，139,938 字节）／`List of S&P 500 companies`（action=raw，86,866 字节；历史版本 oldid 1329075976、1265285344）／MediaWiki API（revisions、sections）。
GitHub：fja05680/sp500（(Updated).csv、`S&P 500 Historical Components & Changes.csv`、sp500_ticker_start_end.csv、sp500_changes_since_2019.csv、README）／joeyfife/point-in-time-sp500（data/membership.json）／hanshof、chinobing、hpitta26、jec324／riazarbi/sp500-scraper／bkestelman／yfiua／unliftedq/index-constitution／datasets/s-and-p-500-companies／ozkanpakdil／JerBouma/FinanceDatabase（pinned commit `5865ce3b…`）／longbridge/openapi-protobufs（quote/api.proto）。
官方文档：Futu OpenAPI（request-history-kline / get-history-kl-quota / quote.html / get-static-info / moomoo 镜像）／Longbridge OpenAPI（history-candlestick / candlestick / objects / quote / static / security-list）／SEC EDGAR（edgar-application-programming-interfaces、sec-api-documentation、accessing-edgar-data、webmaster-faq、data.sec.gov 四端点实测）。
商业源：EODHD blog／Sharadar docs／Norgate data-content-tables／xfinlink pricing／WRDS 教程／S&P DJI methodology PDF（June 2026）。
本仓证据：`docs/audits/2026-09-11-longbridge-futu-data-sources.md`、`docs/receipts/2026-09-15-research-progress-and-longbridge.md`、`evidence/phase1-sources/`（三份研究原始记录）。

**环境限制（影响可核性，未做任何绕过）**：撰写阶段的 `api.github.com` 与 `gh api` 因 TLS 证书校验失败（`x509: OSStatus -26276`）不可用，仓库元信息改由 GitHub HTML 与 WebFetch 取得；`spglobal.com` 返回 HTTP 403；`tickericons.com/changes` 返回 HTTP 429；Kaggle 数据集页正文未渲染。

⚠️ **对抗复核 2026-09-16 对上述环境结论的订正**：① `api.github.com` 在复核沙盒**可用**（返回 `403 API rate limit exceeded` 的 JSON，而非 TLS 失败）——该限制属撰写环境特有，非稳定事实，不应写成通用结论；② `site.financialmodelingprep.com` 复核实测 **HTTP 200**（见 §3.2）；③ `www.sec.gov/os/accessing-edgar-data` 对 `curl` 返回 403，但经 WebFetch 可读并已逐字取到速率原文（见 §3.4）；④ `spglobal.com` 403 在复核中复现 ✅；⑤ Kaggle 正文未渲染复现 ✅✅。

---

## 11. 对抗复核修订记录（2026-09-16，独立复核员）

复核方法：对本文**每一个带 URL 的事实性声称**逐一用只读 GET 重取原始页面/文件对照（非抽查），并复跑 R1–R11 的可复现命令；C 层 18 只逐只重核事件/日期/出处；抽样规则与计划 T1.2 比对。**下表全部为已就地修正项**。

| # | 位置 | 原稿 | 复核结论 | 处理 |
|---|---|---|---|---|
| A1 | §0 S1 / §3.1 fja05680 行 | "免费源**全部**同源 Wikipedia" | fja05680 的 1996–2019 段来自 Andreas Clenow 随书文件（README 原文），非 Wikipedia；越界 | 已就地修正（S1 加限定、§3.1 ⑤ 重写） |
| A2 | §2 R5 | "Reasons 正则 `ticker symbol\|changed its name\|renamed` → 仅 5 行" | 该正则实际命中 **10 行**；5 是"纯换码/改名"子集；方法与结果对不上 | 已就地修正（列全 10 行并区分口径） |
| A3 | §2 R11 | oldid 1265285344 = 2024-12-31 | 实为 **2024-12-26T04:36:28Z** | 已就地修正 |
| A4 | §3.1 Wikipedia 行 | "首年仅 3 行"；license "未逐字证实" | 首年表行实为 **2 行**；页脚逐字有 CC BY-SA 4.0 | 已就地修正 |
| A5 | §3.1 datasets 行 | "LICENSE 未证实" | README 载明数据 PDDL、代码 MIT/BSD | 已就地修正 |
| A6 | §3.1 hanshof 行 | 列 `changes_since_1996`；chinobing license 未证实 | hanshof 无该文件（是 chinobing 的）；chinobing LICENSE 实测 MIT | 已就地修正 |
| A7 | §3.1 ozkanpakdil 行 | "**无任何历史** → 明确排除" | 其 git 历史即逐交易日快照（README 原文；建仓 2026-07-17、`sp500.csv` 逐日提交）——有历史，只是 ~2 个月。属**把研究推断写过头** | 已就地修正（改判"窗口过短"，非"无历史"） |
| A8 | §3.2 FMP 行 | "文档页 HTTP 403，全部未证实" | 页面实测 **200** 且载有端点与"增删+日期+原因"；仅覆盖起点仍缺 | 已就地修正（unverified → reported） |
| A9 | §3.2 xfinlink 行 | 只挂 pricing URL | "1957→2026 / 2,605 条"逐字出自博客页 | 已就地修正（补博客 URL） |
| A10 | §3.3 Futu kline 行 | v10.9 | 页头实测 **v10.10** | 已就地修正 |
| A11 | §3.3 Futu basicinfo 行 | 引文 "Other market data interfaces will reject…" | 系意译；原文为 "This interface is different from other market information interfaces. When other interfaces…" | 已就地修正（改为逐字） |
| A12 | §3.3 security-list 行 | 出处挂文档页，称"夜盘可交易" | 文档页无此措辞（0 命中）；该措辞出自本机 CLI `--help` | 已就地修正（出处改为 CLI help） |
| A13 | §4 R-8 / §6 / §7 第 18 行 | 对照样本用 **DISH** | `DISH-US` 实测 302→/404（ticker 已并入 EchoStar/SATS），不能作"仍在交易"对照 | 已就地修正（换 **WHR** 2024-03-18，futunn 200） |
| A14 | §6 合计行 | "≥28% 为生存偏差敏感样本" | 18/68 = **26.5%**，算术错误 | 已就地修正 |
| A15 | §6 说明段 | "相对计划建议的 40/10/10" | 计划 T1.2 **无** 40/10/10 建议（只有"60 只"与"≥10 只退市/改名"）；把自定设计写成计划建议 | 已就地修正 |
| A16 | §6 C 层行 | "另加 1 只负向判例（FB）" | FB 已在改名类（第 17 行）、ANSS 已是同型判例 → 重复计数 | 已就地修正 |
| A17 | §7 第 16 行（Q→IQV） | 日期置信 ✅ | fja05680 start_end 无 2017-11-15（`Q` 段止 2011-04-01、`IQV` 起 2017-08-29）→ 只有一源 | 已就地修正（✅ → △） |
| A18 | §10 环境限制 | api.github.com TLS 失败；FMP 403 | api.github.com 复核可用（403 限流 JSON）；FMP 200 | 已就地修正 |
| A19 | §2 R10 | "21 只只读 GET" | 所列标的实为 22 只（200×5 + 302×15 + 301×2） | 已就地修正（并注明复核扩到 24 只结论一致） |

**复核确认无问题的重要声称（抽样列举）**：fja05680 (Updated).csv 5,530,907 字节 / 2720 快照 / 1996-01-02→2026-08-18 / 1209 tickers（FB 641、META 68、ANTM 1872、ELV 66、NLOK 49、GEN 61、VMW/SPLK/SGEN/CREE/WOLF 全 0）/ 最大间隔 91 天（2024-12-23→2025-03-24）/ 33 处 >30 天；start_end 的 6 组同天交棒 + `Q` 两段；joeyfife 27,029 字节 / current 503 / changes 402 / META∈current∉FB / FB 只有 add / 7 个 ticker 事件 0 命中；Wikipedia 新条目 407 行 / 42 空白 / 1976-07-01→2026-08-18 / 创建 2026-08-11 / 末修 2026-08-23T16:26:12Z / 主条目 0 命中 "selected changes"；futunn 23 只探测（META/ELV/WOLF/GEN/TWTR 200、FB/ANSS 301→/etfs、其余 302→/404）；SEC 四端点、AAPL dei 70 条（52/17/1）、Alphabet dei 404、BRK dei 7 条止 2011-04-29 含 val=0、formerNames 逐条；EODHD 2012-04-04 + Lehman 例外 + IsDelisted；Sharadar January 1998 + contraticker/contraname + 19:00 ET；Norgate Mar 1957 + ALOG-201806 + Platinum/Diamond；xfinlink 定价四档 + 1 年历史；WRDS CRSP 订阅；SEC 10 req/s + declare UA；Futu 20 年/8 年/2015-10-12/60 次 30 秒且全页无 delist；Futu SecurityStatus Delisted=13/ChangedCodeTradeEnd=17/ChangedPlateTradeEnd=16；GetCodeChange「目前仅有港股数据」；Longbridge 2010-06/2003-09、错误码 301603/301604/301607、额度 100–3000、count≤1000、proto DELISTED=2/CODE_MOVED=5/SUSPEND_TRADE=10 且 SecurityStaticInfo 无 trade_status；C 层 18 只日期**全部**在 Wikipedia 表逐条对上，其中 17 只（除 Q→IQV）亦与 fja05680 start_end 对上。

**复核未证伪但需 T1.2 实测的**：免费源均不含退市价；VMW/SPLK/SGEN/CREE/WOLF 在三份免费产物中 0 命中（复核复现）；C 层端到端机器可取性。

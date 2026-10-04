# T1.3 缺口补源探针收据（Tiingo 免费档 · T1.2 同一 68 只样本 + 7 个继承/新码）

日期：2026-09-16 ｜ 编制：Claude（Cursor）单 lane ｜ 对应计划行：**T1.3**（续 `2026-09-16-t13-longbridge-skill-check.md` 的"付费源是唯一通路"结论；本收据检验主人当日提供的 Tiingo Starter 免费 key）

口径与纪律：Tiingo token 只放在本会话 shell 环境变量 `QS_TIINGO_API_TOKEN`，**未写入任何 `.env`/配置/产物**（产物目录 `rg` 全文核对 0 命中）；未改 Platform provider 代码、未部署/重启、未触发任何模拟周期；Futu / Longbridge 本轮零调用；Tiingo 只用两个只读端点（`/tiingo/daily/<sym>` meta、`/tiingo/daily/<sym>/prices` CSV 全历史）。累计 **153 次请求**，分 3 个小时窗完成，HTTP 429 命中 1 次（见 §七判例 8）。所有数字照搬 `analysis/analysis.json` 与 `master/master_coverage.json`，未润色。

> 安全注记：该 token 以明文出现在主人的聊天消息里（因此也在会话记录里）。本收据不复制它；建议主人在 Tiingo 后台轮换。

产物根（Platform 侧，**不 git 提交**）：

【路径作废更正，2026-09-17】本收据原引用的 worktree 路径（`${HOME}/programs/.worktrees/phase1-data-readiness/ai-quant-platform/artifacts/t13-tiingo-probe-2026-09-16/`）已 404：worktree 已删。全部探针产物（149 个 tiingo 文件 + master/ + analysis/ + 3 个 .py，与下表逐项吻合）已整体归档于 `ai-quant-platform/.agent-audit/worktree-integration-20260917/archives/phase1-data-readiness--ai-quant-platform/local-files.tar.gz`（40,281,792 B，manifest 含逐文件 sha256）。回填线所用脚本为按本收据契约重建的 `ai-quant-platform/artifacts/t13-tiingo-panel-2026-09-17/probe_tiingo.py`（sha256 08d08d32），其回填产物在同一目录（不入 git）。

## 一、总结论

1. **在 T1.2 的 68 只样本口径下，Tiingo 让 T1.3 覆盖率门槛从 FAIL 变为 PASS**：同码 62/68 = **91.2%**（Futu 单源 75.0%），含继承码/新码映射 67/68 = **98.5%**（Futu 任一源并集 86.8%）。C 层 18 只退市/改名旧码里 13 只直接可得完整历史，4 只经改名新码（WTW/DAY/IQV/META）、1 只经破产继承码（FRCB）可得，合计 18/18；唯一失败是 **OKE（在册 B 层）——Tiingo 母表 2026-09-15 把它切成两段，40 年历史当天起按 ticker 不可达**。
2. 其余四门全部 PASS，而且第五门这次是**真正独立上游**的校验：50 只 A+B 47,180 对收盘价与 Futu 裸价逐位相同（唯一例外 AMD 2024-11-29 半美分），但 volume 有 3.0% 的日子不同、且 Futu 在 2023-01-24（NYSE 开盘故障日）保留了 10 只 NYSE 标的被撤销的错误成交而 Tiingo 已清洗——两 broker（Futu/Longbridge）此前恒为 0 的价差证明的只是同上游。
3. **限制条件必须随结论引用**：样本 C 层事件全部落在 2022–2025。Tiingo 公开母表对 T1.4 全部 S&P 500 历史成员区间的原始 ticker 匹配显示，退市档案实质**从 2016 年起才完整**（离场 2017+ 78.9%、2013–2016 69.2%、2009–2012 34.5%、2009 前 14.9%；改名未归并，前两档偏低）。所以 Tiingo 支撑的是 **"2016 年起"的无幸存者偏差宇宙**，不支撑 1998 或 2010 起。
4. 免费档不能建全宇宙：小时配额约 50–60 次请求（实测 61 次成功后第 62 次 429）、每月 500 个唯一符号。全宇宙（每月末 ADV Top 300–500，累计上万符号）需要 **Power（$30/月或 $300/年，个人内部使用）**。**采购与预算仍是主人决策**，本 lane 未动。
5. 顺带回答主人的 FinanceMCP 问题（见 §十）：它不是数据库，是 Tushare `us_daily` 的 MCP 文本包装；Tushare 美股退市覆盖仍未实证（无 token），正式权限 ¥2000/年；即便选 Tushare 也应在 Platform provider 层直连，不经 MCP。

## 二、门槛对照表（沿用 T1.2 提案 v1 五条，禁止润色）

| # | 指标 | target | actual（Tiingo） | pass | T1.2 Futu/LB 对照 |
|---|---|---|---|---|---|
| 1 | 覆盖率（分母 68 可获 OHLCV） | ≥90% | 严格"旧码返回自身序列" 60/68 = 88.2%；同码含静默别名（SIVB→SIVBQ、FLT→CPAY）**62/68 = 91.2%**（A 40/40，B 9/10，C 13/18）；含继承码/新码映射 **67/68 = 98.5%**；未取到 0 | **PASS**（两种 ≥90% 口径）；严格口径 88.2% 差 1.8pt | 75.0% / 86.8% / 76.5% **FAIL** |
| 2 | C 层归因率 | 100% | 18/18 有确定性判定：ok 13、wrong_security 3（Q/FB/CDAY）、absent_404 1（FRC）、ghost_no_price_rows 1（WLTW） | PASS | PASS |
| 3 | OHLCV 完整性 | 100% | 66/66 已取样本符号 13 列齐全（raw+adj OHLCV、divCash、splitFactor）、窗口内零 null、日期单调、零重复、零非日历日 | PASS | PASS |
| 4 | 复权探针 | 5/5 | 5/5：adjClose 与 Futu qfq 日对数收益差**中位 0 bps**，最大 1.44 bps（AVGO 2024-03-20），>10 bps 天数 0；拆股锚 NVDA 2024-06-10 ×10 / AVGO 2024-07-15 ×10 / WMT 2024-02-26 ×3 **精确命中 3/3**；首日 raw/adj 比 NVDA 10.03582 vs Futu 10.03600、AVGO 10.58570 vs 10.58514、WMT 3.14326 vs 3.14329、META 1.00866 vs 1.00878（股息也已复权）、TSLA 1.0 vs 1.0 | PASS | PASS |
| 5 | 跨源价差 中位/p95 | 中位<1% 且 p95<3% | n=50 只、47,180 对：各符号中位 0.0000%、p95 0.0000%，全局最大 **0.00364%**（AMD 2024-11-29 137.18 vs 137.175）；日历零错位 | PASS | 0.0000% 但同上游 |

覆盖率三口径明细：A 40/40；B 9/10（OKE 见判例 5）；C 同码 13/18（ATVI、SIVB*、SBNY、XLNX、TWTR、ABMD、ANSS、JNPR、HES、MRO、CTLT、FLT*、WHR；*=静默别名到继承码），含映射 18/18（WLTW→WTW、CDAY→DAY、Q→IQV、FB→META、FRC→FRCB）。

## 三、C 层 18 只逐只（窗口 = 事件日前 400 自然日 → 事件日，与 T1.2 相同；预期交易日以 SPY 序列为日历）

| symbol | 事件 / 事件日 | meta 名称 (exch) | 序列 首→末 | 最后真实成交 | 窗口行/预期 | 末日滞后 | 事件后行 (vol0 / 尾部冻结跑长) | 身份 | 判定 |
|---|---|---|---|---|---|---|---|---|---|
| ATVI | acquisition / 2023-10-18 | Activision Blizzard Inc (NASDAQ) | 1993-10-25→2023-10-13 | 2023-10-13 | 274/277 98.9% | 3 | 0 | match | **ok** |
| SIVB | bankruptcy / 2023-03-15 | meta **404** | 1990-03-26→2026-09-15（与 SIVBQ 逐位相同） | 2024-11-07 | 276/276 100% | 0 | 562 (153 / **146**) | match_via_successor_series | **ok**（别名 SIVBQ；僵尸尾） |
| SBNY | bankruptcy / 2023-03-15 | Signature Bank (PINK) | 2004-03-23→2026-09-15 | 2026-09-15 | 276/276 100% | 0 | 878 (8 / 0) | match | **ok**（粉单仍真实交易） |
| FRC | bankruptcy / 2023-05-04 | meta 404，prices 空 | — | — | 0/276 | — | — | no_meta | absent_404 → **FRCB 276/276** |
| XLNX | acquisition / 2022-02-15 | Xilinx Inc (NASDAQ) | 1990-06-18→2022-02-14 | 2022-02-14 | 277/278 99.6% | 1 | 0 | match | **ok** |
| TWTR | acquisition / 2022-11-01 | Twitter Inc (NYSE) | 2013-11-07→2022-10-28 | 2022-10-27 | 276/278 99.3% | 2 | 0 | match | **ok**（LB 只有尾 40 根） |
| ABMD | acquisition / 2022-12-22 | Abiomed Inc (NASDAQ) | 1990-01-02→2023-01-03 | 2023-01-03 | 277/277 100% | 0 | 1 | match | **ok** |
| ANSS | acquisition / 2025-07-18 | Ansys Inc (NASDAQ) | 1996-06-21→2026-09-15 | **2025-07-16** | 273/274 99.6% | 1 | **149 (149 / 149)** 全部钉死 374.30、volume=0 | match | **ok**（窗口内真；**僵尸尾**） |
| JNPR | acquisition / 2025-07-09 | Juniper Networks Inc (NYSE) | 1999-06-25→2025-07-02 | 2025-07-01 | 270/274 98.5% | 4 | 0 | match | **ok**（LB 为僵尸） |
| HES | acquisition / 2025-07-23 | Hess Corporation (NYSE) | 1990-01-02→2025-07-18 | 2025-07-18 | 271/274 98.9% | 3 | 0 | match | **ok**（LB 为僵尸） |
| MRO | acquisition / 2024-11-26 | Marathon Oil Corporation (NYSE) | 1990-01-02→2024-11-22 | 2024-11-21 | 275/277 99.3% | 2 | 0 | match | **ok**（LB 301600） |
| CTLT | acquisition / 2024-12-23 | Catalent Inc (NYSE) | 2014-07-31→2024-12-18 | 2024-12-17 | 272/275 98.9% | 3 | 0 | match | **ok**（LB 301600） |
| WLTW | rename→WTW / 2022-01-10 | meta 200 但 name/start/end 全空 (NASDAQ) | 无行 | — | 0/276 | — | — | mismatch | ghost_no_price_rows → **WTW 276/276**（=Futu 276） |
| CDAY | rename→DAY / 2024-02-01 | **Hamilton Enhanced Canadian Equity DayMAX ETF (NEOE)** | 2026-06-08→2026-06-10（3 行） | — | 0/275 | — | 3 | mismatch | wrong_security_non_us_exchange → **DAY 275/275**（Futu 0 行） |
| FLT | rename→CPAY / 2024-03-25 | Fleetcor Technologies Inc (NYSE) | 2010-12-15→2026-09-15（与 CPAY 逐位相同） | 2026-09-15 | 275/275 100% | 0 | 620 (0 / 0) | match | **ok**（别名 CPAY） |
| Q | rename→IQV / 2017-11-15 | Qnity Electronics Inc (NYSE) | 2025-11-03→ | — | 0/278 | — | 217 | mismatch | wrong_security → **IQV 278/278**（Futu IQV 仅 1 行） |
| FB | rename→META / 2022-06-09 | PROSHARES S&P 500 DYNAMIC DAILY BUFFER ETF (BATS) | 2025-06-26→ | — | 0/278 | — | 307 | mismatch | wrong_security → **META 278/278** |
| WHR | index-removal 对照 / 2024-03-18 | Whirlpool Corp (NYSE) | 1990-01-02→2026-09-15 | 2026-09-15 | 275/275 100% | 0 | 625 (0 / 0) | match | **ok** |

末日滞后 1–4 个交易日 = "最后成交日 vs Wikipedia 指数除名生效日"的真实差（窗口终点沿用 T1.2 事件日），**不是数据缺口**。

## 四、跨源与复权（A+B 50 只，2022-11-01→2026-09-15）

- **收盘价**：47,180 对里 47,179 对逐位相同；唯一差异 AMD 2024-11-29（Tiingo 137.18 / Futu 137.175，0.0036%）。
- **日历**：两源交易日集合完全一致（除 OKE，见判例 5）。
- **Volume**：1,435 对不同（3.0%），Tiingo 更低占 98.8%，相对差中位 0.735%、p90 5.4%、最大 43.3%，集中在 2024-03/04（530 对）、2023-12、2025-12–2026-01。49/50 只各有 19–32 天不同 → 两源成交量口径不同（推测为盘后/场外修正的纳入差异），**成交额类因子（`$adv`）跨源不可逐位对账，必须固定单一 volume 源**。
- **OHL 异常日 2023-01-24**（NYSE 开盘故障、交易所事后撤销错误成交）：Futu 在 LLY（open 384.44 vs Tiingo 346.00，low 302.14 vs 341.36）、V（high 250.58 vs 230.00）、MA（low 349.00 vs 375.22）、RTX（open 108.84 vs 98.87）、WMT（high 159.88 vs 146.55）、MRK（low 96.36 vs 106.39）及 NEM/PLD/SO/XOM 共 10 只 NYSE 标的保留了被撤销的成交；两源当日 close 相同。任何用 high/low 的因子（`Max/Min`、真实波幅）在 Futu 源上该日失真。
- **复权**：见 §二第 4 门；Tiingo 同时给 raw 与 adj 全列 + `divCash` + `splitFactor`，比 Futu 只能取 qfq 或 none 更利于复算与前视检查。

## 五、Tiingo 母表 × T1.4 成员区间（公开文件，无需 key；`master/master_coverage.py` 可复算）

母表 `supported_tickers.csv`（108,712 行，sha256 `6f08c5fa…`）对 T1.4 `aliases.csv` 1,282 个成员区间做**原始 ticker 字串匹配**（`BRK.B→BRK-B`，改名未归并，单段重叠 ≥90% 记 covered）：

| 离场年代 | n | covered | 备注 |
|---|---|---|---|
| 现役 | 511 | 499 = 97.7% | 2 缺席为近期改名 |
| 2017+ | 227 | 179 = **78.9%** | 48 未覆盖里约 35 个改名（历史在新码下，如 ANTM→ELV、UTX→RTX、SYMC→GEN）、2 个破产继承码（FRC→FRCB、SIVB→SIVBQ）、真缺口约 8–10 个：LLL、TSS、INFO、BBBY、MNK、ENDP；HAR/LLTC 序列从 2016-01-04 才开始 |
| 2013–2016 | 91 | 63 = 69.2% | |
| 2009–2012 | 84 | 29 = 34.5% | |
| 2009 前 | 369 | 55 = 14.9% | |

主板（NYSE/NASDAQ/ARCA/MKT/BATS）已终止序列按终止年计数：2012 年 56、2015 年 298、2016 年 426、2017 年 612、2021 年 883、2023 年 1,167 → **退市档案实质从 2016 起完整**。含义：Tiingo 支撑"2016 年起"的时点宇宙；更早的退市价仍只有 Sharadar（1998 起、permaticker）/ Norgate（1990 起、Windows）/ CRSP。

## 六、与 T1.2 / T1.3-LB 结论的关系

| T1.2/T1.3-LB 结论 | 本收据 |
|---|---|
| Futu 与 Longbridge 均无法提供退市标的历史价格 | 不变；Tiingo 可提供（样本 C 层 17/18，另 1 只经继承码） |
| "要建当时存在的股票面板必须采购退市价源" | **修正为**：2016 年起的面板可用 Tiingo（Power $30/月）；更早仍需 Sharadar/Norgate/CRSP |
| 改名不能一律按"新码查全历史"（IQV 只回 1 行、DAY 两头不可得） | Tiingo 下 IQV 278/278、DAY 275/275、WTW 276/276、META 278/278、CPAY 275/275 全部可得；但旧码本身或幽灵（WLTW）、或被复用（CDAY 为加拿大 ETF、Q、FB）、或静默别名（SIVB、FLT） |
| LB 僵尸行判例（JNPR/HES 钉死价 volume=0） | Tiingo 的 JNPR/HES/MRO/CTLT 干净截止；但 **ANSS 与 SIVB/SIVBQ 出现同类僵尸尾**（149 / 146 行）—— 检测器规则跨源必需 |
| 两 broker 价差恒 0 非独立校验 | Tiingo 是独立上游：close 一致、volume 3% 不同、2023-01-24 OHL 分歧 |

## 七、数据层判例增补（写进后续取数代码的校验清单，编号续 T1.3-LB 收据）

4. **身份门 = meta `name` 关键词 + `exchangeCode` ∈ 美国交易所集合**：CDAY 被加拿大 NEO 交易所的 ETF 复用，只查名称会被"Enhanced Canadian Equity **Day**MAX"这类字串骚扰，交易所门必须硬性。
5. **在册 ≠ 历史完整**：OKE（S&P 500 现役成员，2010 入选）在 Tiingo 母表于 2026-09-15 被切成 `1985-07-01..2026-09-14` 与 `2026-09-15..` 两段，`prices` 端点当天起只回 1 行，`endDate=2026-09-14` 查询回 0 行 → **每日增量必须比对行数与首行日期 vs 上市/入选日，差异即告警**，不能只看"有行"。
6. **僵尸尾 = 序列末端连续 ≥5 行 volume=0 且 close 不变**，截到最后真实成交日；仍在交易的粉单（SBNY、FRCB 末行 volume>0）不得误杀。ANSS 尾巴从最后真实成交 2025-07-16 之后钉死 374.30 一直"更新"到 2026-09-15，meta `endDate` 因而失真——**meta 的 endDate 不能当退市日**。
7. **静默别名**：旧码 `prices` 可能直接返回继承码/现行序列（SIVB→SIVBQ 且 meta 404；FLT→CPAY 且 meta 仍叫 Fleetcor），要用继承码序列逐位比对确认；但 WLTW 是"meta 200、全空、无行"的幽灵码——**不能假设别名总存在**，继承码映射表（T1.4 G6 的 1,117 对未证实交棒）仍是必须补的独立输入。
8. **免费档配额**：约 50–60 请求/小时（实测 61 成功后 429，Retry-After 头缺失，只能整点重试）、500 唯一符号/月、1 GB/月；一次全历史 CSV 拉取 A 层长历史约 0.6 MB/只。探针脚本必须带请求预算并可续跑（`probe_tiingo.py --max-requests`）。
9. **成交量不可跨源逐位对账**（§四），`$adv`/流动性过滤固定单一源并在冻结定义里记录 provider。
10. **Futu 的 2023-01-24 OHL 含被撤销成交**（10 只 NYSE），close 无此问题；Futu 源上用 high/low 的因子需该日修正或以 Tiingo 覆盖。

## 八、给 T1.3 决策门与主人的输入

- 在 T1.2 定义的样本与阈值下，五门 **5/5 PASS**（覆盖率 91.2% / 98.5%）。但按判例 5 与 §五，放行扩宇宙前必须在门里显式登记两条已知缺口：① **历史深度 = 2016 年起**（更早退市价不可得）；② **继承码/改名映射表缺失**（Tiingo EOD 无 permaTicker，靠旧码别名不可靠）。
- 采购项（主人决策，本 lane 未动）：Tiingo Power **$30/月或 $300/年**（个人内部使用）——全宇宙月末 ADV Top 300–500 需要的唯一符号数远超 500/月，且需 >60/小时的配额；免费档只够探针与小样本。
- 若需 1998/2010 起的深历史或 permaticker 级身份、并顺带解决 T1.4 的 G1/G4/G10 与 T4.3 行业字段，Sharadar 仍是"一笔采购解三件事"的选项（第三方报"低数百美元/月"，Nasdaq Data Link 页面需登录核价）。
- 平台侧现成的 `TiingoEODProvider`（`src/quant_system/data/providers/tiingo.py`）取 `adjOpen/adjHigh/adjLow/adjClose/adjVolume`，**未做**判例 4–7 的身份/僵尸/别名/行数校验；接入宇宙构建前需在其上加这四道门（属产品代码改动，本轮未做）。
- 本轮**未做**：未把 token 写入 `.env`、未改 provider、未跑扩宇宙、未做采购。

## 九、产物与复算入口

| 路径（相对产物根） | 内容 | sha256 前 16 |
|---|---|---|
| `probe_tiingo.py` | 取数脚本（可续跑、请求预算、token 只读环境变量） | `f93e4e98fccd6fb3` |
| `analyze_tiingo.py` | 五门分析、C 层判定、跨源/复权、僵尸/别名/交易所/截断规则 | `a15d71aff878052b` |
| `master_coverage.py` | 母表 × T1.4 成员区间年代覆盖表 | `42f446f4b021c924` |
| `tiingo/*.parquet`（73 个） | 全历史 raw+adj OHLCV + divCash + splitFactor，含 SPY 日历 | — |
| `tiingo/meta/*.json`（75 个） | meta 响应（Authorization 头已脱敏为文字说明） | — |
| `tiingo/fetch_summary.json` | 3 轮运行、153 次请求、429 与 OKE 复探记录 | `d36208ad3d14ed78` |
| `analysis/analysis.json` / `ANALYSIS.md` | 本收据全部数字 | `132e684da2ac48a7` |
| `master/supported_tickers.zip` / `master_coverage.json` | 公开母表副本（csv sha256 `6f08c5fa…`）与覆盖表 | `9bd177cd06bc575e` / `c1c64d7c83f370be` |

复算（只读，不再请求 Tiingo）：

```bash
PY=${HOME}/programs/ai-quant-platform/.venv/bin/python
A=${HOME}/programs/ai-quant-platform/artifacts/t13-tiingo-panel-2026-09-17   # 回填线目录（probe_tiingo.py 重建版）
cd $A && $PY analyze_tiingo.py && $PY master_coverage.py
```

> 【路径更正】原始 `analyze_tiingo.py` 与其数据在 `.agent-audit` 归档 tarball 内（见本收据首部更正段）；上面命令对回填目录内的重建脚本生效，归档原件需先解包到任意非生产目录再跑。

## 九之补、契约勘误（2026-09-17 回填批次 1 实测）

1. `prices?startDate=&format=csv` 的「空 startDate」写法**被上游拒绝**（"Start date format was not correct"）；**缺省 startDate 只回 1 行** — 全历史必须显式传早日期（回填脚本默认 `--start-date 1900-01-01`）。
2. 免费档**小时额度耗尽是 HTTP 200 + 正文 "Error: You have run over your hourly request allocation…"**，不是 429；`Ticker 'X' not found` 也是 HTTP 200。只认状态码的 429 刹车不触发，脚本必须解析正文。真实 429 也存在（共享负载下实测可用额 ≈35/小时，低于判例 8 的 61）。
3. 幽灵码（meta 200 全空）的 prices 是 **HTTP 200 + 2 字节空体**，应记 empty 而非 schema 错误。
4. **身份门不可省略**：批次 1 的 35 个已验 meta 中 10 个是复用码错证券（PCL/CAM/EMC/HOT/POM/SE/TE/CCE 等，含 ASX 非美交易所复用）——`--no-meta` 不能替代身份门，`span-flags`（series_starts_late / trades_past_departure）与 meta 互为旁证。
5. 判例 6 僵尸尾规则需扩：SPLK/SGEN 的末端桩行是**冻结 OHLC + 极小非零 volume（200/86）**，vol==0 规则会漏（判例 6 补充）。
6. 判例 7 别名故事需扩：**WOLF**（CREE→WOLF 改名后复用码）在 Tiingo 是**另一只证券**（Wolfspeed Inc (New)，startDate 2025-09-29），改名前段整体丢失（CREE meta 404，旧段非分段而是**整段弃用**）；VMW 全史可得（T1.4 G1 对 VMW 被证伪）。

## 十、附：FinanceMCP / Tushare 评估（主人同日提问）

- `guangxiangdebizi/FinanceMCP` 是 Node MCP 路由器，本地不存数据；`stock_data`（`market_type='us'`）= Tushare `us_daily`，字段 `open/high/low/close/pre_close/change/pct_change/vol/amount`，渲染为 Markdown 表（成交额取整到万美元）、未复权、不调 `us_daily_adj`/`us_basic`、单次 6000 行不分页、无按日全市场截面；公网托管端点已停。作为宇宙构建的数据层**不适用**，"MCP→模型→parquet"也不符合本仓取数收据纪律。
- Tushare 美股：`us_daily` 自称"全部股票全历史"、`us_basic` 有 `list_stauts=D`/`delist_date`、`us_adjfactor`/`us_daily_adj` 提供复权因子与股本/市值；正式"美股日线"单独 ¥2000/年，`us_basic` 正式权限 5000 积分档；文档自认"代码复用、变更、多市场交易可能重复"。退市覆盖深度**未实证**（本机无 token）。若要验证：注册 120 积分试用对本收据 C 层 18 只打 `us_daily`/`us_daily_adj`，与 Tiingo 对表。
- 不建议经 FinanceMCP 接任何一家；若选 Tushare，应在 Platform provider 层直连 HTTP 并复用本收据判例 4–7 的门。

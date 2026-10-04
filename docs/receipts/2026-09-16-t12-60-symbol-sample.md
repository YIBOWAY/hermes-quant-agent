# T1.2 60 只小样本取数收据（两 broker 合并，Futu 历史 K 线线 + Longbridge 最近 K 线线）

日期：2026-09-16 ｜ 编制：报告员（合并取数线 + 分析线） ｜ 对应计划行：**T1.2**（`docs/plans/2026-09-14-alpha-research-reset.md` §T1.2；阈值对 T1.3 §Phase 1 决策门提案 v1）

口径：本文结论照搬 `analysis/analysis.json` 与 `analysis/ANALYSIS.md`，**未润色**；所有数字均可由 `ai-quant-platform/artifacts/t12-60-symbol-sample-2026-09-16/` 内产物复算。全程只读——未 commit/push、未部署/重启、未手工触发模拟周期、未写任何生产缓存/账本/冻结历史。唯一写点：`check_futu_history_quota.py --record` 按设计向 `data/futu_quota_ledger.jsonl` 追加额度行。

同时段注记（范围复核发现，与本收据解耦）：兄弟执行线于 10:54–10:55 将额度脚本落到 Platform main（`b2c5a7eb`），并安装每日 16:47 的只读额度探针 LaunchAgent（`bdfc7792`，`--record --check-floor 120`）；Hermes 侧另有兄弟 lane 两个 docs 提交（`0eba686`/`c5636e8`）。以上均非本工作流所为；本收据仅覆盖本工作流的读数与产物。

平台侧产出目录：`ai-quant-platform/artifacts/t12-60-symbol-sample-2026-09-16/`（`REPORT.md` 为工程侧完整报告）。

## 一、总结论

**当前在册标的 A+B（50 只）Futu/Longbridge 均 100% 可得且干净；覆盖率缺口 100% 集中在 C 层退市/改名旧码，且“能返回行”的源会返回错误证券或僵尸序列。**

**T1.3 提案 v1 五条门槛：4 PASS / 1 FAIL；唯一 FAIL = 覆盖率**（三种 68 分母口径全部 <90%）。

## 二、阈值对照表（照搬分析，禁止润色）

| # | 指标 | target | actual | pass |
|---|---|---|---|---|
| 1 | 覆盖率（分母 68 可获 OHLCV） | ≥90% | Futu 单源 **75.0%**（A 40/40, B 10/10, C 1/18）；任一源并集 86.8%；真实标的可用历史 76.5% | **FAIL** |
| 2 | C 层归因率（有结果或可归因错误码） | 100% | Futu basicinfo 18/18 确定性（5 resolved + 13 unknown_stock，0 error）；Futu OHLCV 18/18 有底层错误码 | PASS |
| 3 | OHLCV 完整性（列齐全/null/单调/无跳空） | 100% | Futu 51 只列齐全/零 null/单调/零跳空；LB 59 只列齐全/零 null/单调 | PASS |
| 4 | 复权探针（qfq 可得 + 拆股锚定） | 5/5 | 5/5 返回且最近日裸价==qfq；NVDA/AVGO/WMT 拆股锚点精确命中（2024-06-10/2024-07-15/2024-02-26），META 纯股息，TSLA 阴性对照 ratio=1 | PASS |
| 5 | 跨源价差 中位/p95 | 中位<1% 且 p95<3% | 中位 **0.0000%** / p95 **0.0000%**（n=2000，50 只 A+B；收盘价逐位相同） | PASS |

分母口径明细（**缺口 100% 在 C 层**）：A 40/40=100%、B 10/10=100%、C 1/18=5.6%（仅 WHR）。三种 68 分母口径：Futu 单源 75.0% / 任一源并集 86.8% / 真实标的可用历史 76.5%，**全部 <90%**。A+B 子集 50/50=100% 仅作上下文，**未据此改口径**。

## 三、两 broker 取数统计

| broker | 通道 | 请求 | 成功 | 失败 | 备注 |
|---|---|---|---|---|---|
| Futu | `fetch_ohlcv`（A/B 2022-11-01→2026-09-16；C/新码事件日前 400 天） | 78 | 60 | 18 | 60 parquet + 78 meta；**83 次** `request_history_kline`（主跑 78 + 复取 5），全 `paged=false`，0 `rate_limited` |
| Longbridge | `kline --count 40`（recent，非 history-range） | 72 | 63 | 9 | 63 csv + 72 meta；90 次 RPC（18 重试），间隔 1.2s；**history_range_calls=0**（零历史额度消耗） |

Longbridge `series_class_counts`：`live-series 57` / `invalid-symbol-301600 9` / `frozen-flat-series-vol0 3` / `frozen-flat-series-vol-const 1` / `ended-series 2`。

## 四、C 层 18 只逐只（事件 / 事件日 / Futu / Longbridge）

| symbol | 事件 | 事件日 | Futu OHLCV | Futu basicinfo | Longbridge recent |
|---|---|---|---|---|---|
| ATVI | acquisition-delisted | 2023-10-18 | `provider_query_failed` / `未知股票 ATVI` | unknown_stock（synthetic） | 301600 invalid symbol |
| SIVB | bankruptcy-receivership | 2023-03-15 | `provider_query_failed` / `未知股票 SIVB` | unknown_stock（synthetic） | ok 40 行 2026-02-20→04-17，价位恒定（frozen vol-const） |
| SBNY | bankruptcy-receivership | 2023-03-15 | `provider_query_failed` / `暂不提供美股 OTC 市场行情 SBNY` | resolved（Signature Bank，US_PINK） | ok 40 行 2026-07-21→09-15（OTC 粉单残骸，live） |
| FRC | bankruptcy-receivership | 2023-05-04 | `provider_query_failed` / `未知股票 FRC` | unknown_stock（synthetic） | 301600 invalid symbol |
| XLNX | acquisition-delisted | 2022-02-15 | `provider_query_failed` / `未知股票 XLNX` | unknown_stock（synthetic） | 301600 invalid symbol |
| TWTR | acquisition-delisted | 2022-11-01 | `provider_query_failed` / `未知股票 TWTR` | unknown_stock（synthetic） | ok 40 行 2022-09-01→10-27（ended，真历史止于退市） |
| ABMD | acquisition-delisted | 2022-12-22 | `provider_query_failed` / `未知股票 ABMD` | unknown_stock（synthetic） | 301600 invalid symbol |
| ANSS | acquisition-delisted | 2025-07-18 | `no_data`（ret=OK 0 行） | resolved → **1倍做空Anthropic ETF-Leverage Shares**（错证券） | ok 40 行 2026-07-21→09-15，volume=0 价位不动（frozen vol0） |
| JNPR | acquisition-delisted | 2025-07-09 | `provider_query_failed` / `未知股票 JNPR` | unknown_stock（synthetic） | ok 40 行 frozen vol0 |
| HES | acquisition-delisted | 2025-07-23 | `provider_query_failed` / `未知股票 HES` | unknown_stock（synthetic） | ok 40 行 frozen vol0 |
| MRO | acquisition-delisted | 2024-11-26 | `provider_query_failed` / `未知股票 MRO` | unknown_stock（synthetic） | 301600 invalid symbol |
| CTLT | acquisition-delisted | 2024-12-23 | `provider_query_failed` / `未知股票 CTLT` | unknown_stock（synthetic） | 301600 invalid symbol |
| WLTW | rename→WTW | 2022-01-10 | `provider_query_failed` / `未知股票 WLTW` | unknown_stock（synthetic） | 301600 invalid symbol（新码 WTW live ok） |
| CDAY | rename→DAY | 2024-02-01 | `provider_query_failed` / `未知股票 CDAY` | unknown_stock（synthetic） | 301600 invalid symbol（新码 DAY ok，止于 2026-02-03） |
| FLT | rename→CPAY | 2024-03-25 | `provider_query_failed` / `未知股票 FLT` | unknown_stock（synthetic） | 301600 invalid symbol（新码 CPAY live ok） |
| Q | rename→IQV | 2017-11-15 | `no_data`（ret=OK 0 行） | resolved → **Qnity Electronics**（2025 分拆新公司，错证券） | ok 40 行 2026-07-21→09-15（复用码，非目标证券） |
| FB | rename→META | 2022-06-09 | `no_data`（ret=OK 0 行） | resolved → **PROSHARES S&P 500 DYNAMIC BUFFER ETF**（错证券） | ok 40 行 2026-07-21→09-15（ETF 路由，非目标证券） |
| WHR | index-removal-control | 2024-03-18 | **RET_OK，275 行 2023-02-13→2024-03-18** | resolved（Whirlpool，US_NYSE，正确） | ok 40 行 2026-07-21→09-15（正确） |

Futu 失败归因汇总：`未知股票` 14 只 / `暂不提供美股 OTC` 1 只 / `no_data` 3 只；**无一次「全批 ret 非 0」的系统性失败**，未触发停机条件。

**两条致命保留（随门槛引用）**：① Futu 无法区分真退市与拼错——13 只旧码与垃圾码 `US.ZZZZQQ` 返回**完全相同的 synthetic 行**（name=‘未知股票’, stock_id=0, delisting=True, lot_size=0, exchange_type=‘N/A’），归因是每 symbol 一个确定性指纹，非「确认历史证券存在」；② `ret==OK/有行` 不能当「拿到正确证券」的 gate——5 只 resolved 里只有 WHR 是目标证券。

## 五、改名新旧码实证结论

| 旧码 | 新码 | Futu 旧码 | Futu 新码同窗 | Longbridge 旧码 | Longbridge 新码 | 判读 |
|---|---|---|---|---|---|---|
| WLTW | WTW | 未知股票 | 276 行，2020-12-07→2022-01-10 | invalid | ok（live） | 历史**跟新码** |
| FLT | CPAY | 未知股票 | 275 行，2023-02-21→2024-03-25 | invalid | ok（live） | 历史**跟新码** |
| FB | META | no_data | 278 行，2021-05-05→2022-06-09 | ok（**ETF 错证券**） | ok（live） | 历史**跟新码** |
| Q | IQV | no_data | **仅 1 行**（2017-11-15） | ok（**Qnity 错证券**） | ok（live） | 历史**不跟新码**（改名前区间为空） |
| CDAY | DAY | 未知股票 | 未知股票（0 行） | invalid | ok，止于 2026-02-03 | 新码已二次退市，两头皆不可得 |

**结论：改名类不能一律按「新码查全历史」处理——WTW/CPAY/META 可以，IQV 会静默只回 1 行，DAY 两头皆不可得。必须按行数校验，不能只看 ret=OK。**

## 六、额度台账引用（与任务指令口径不符，需上游认账）

`data/futu_quota_ledger.jsonl` 本任务前后行：

- 前：`2026-09-16T10:55:25+08:00` / `2026-09-16T10:59:40+08:00` → **used=158, remain=142**（detail_count=158）
- 后：`2026-09-16T11:19:03+08:00` / `2026-09-16T11:19:06+08:00` → **used=187, remain=113**（detail_count=187）

- `remain_before = 142`，`remain_after = 113` → **quotaSpent = 29**；而实际 `request_history_kline` RPC = **83 次**（主跑 78 + 复取 5）。**两者不符，已记 issues。**
- 实证模型修正：Futu 的 `used_quota` **恰等于** detail 表中**不同 code 的条数**（158/158、187/187 两次等值）→ 额度按「**滚动 7 天内请求过的不同标的数**」计费，同一标的重复请求不再扣。决定性验证：5 只裸价复取前后 `used_quota` 恒为 187、`remain` 恒为 113，**delta=0**。
- 含义：任务指令「每次调用扣 1 额度」「预算 = 68 + 5 = 73 次一次不多」的模型有误；本次真实新增计费标的 **29 只**（其余落在 7 天内已被其他进程计过费的标的上）。
- 补充：Longbridge 零历史额度消耗（`history_range_calls=0`）；83 次 Futu RPC 全部 `paged=false`、无 `rate_limited`、无重试放大；调用由包装器限速（时间戳整秒截断，最小间隔 1.0s，7 处全在失败的 C 批）【对抗复核更正：原稿“间隔 ≥1.6s 强制”下界不成立】。

## 七、偏差声明（均未改 provider 代码、未改任何闸门常量）

1. **单页 1000 根 ≈4 年而非 5 年**：provider `_fetch_symbol_rows` 硬编码 `max_count=1000` 且公开入口无该形参；A/B 窗口取 **2022-11-01→2026-09-16（970 交易日 ≈3.9 年，单页）**，非 5 年。为达单页目的改用 `start` 约束窗口，未分页。C/C-new 取事件日前 400 自然日（275-278 行）。
2. **样本未 trimmed**：full mode 68 只全部保留；覆盖率 FAIL **未**通过删减 C 层或改分母规避（A+B 子集 100% 仅作上下文）。
3. **裸价靠注入**：`autype` 无法透传，裸价通过注入 `sdk_loader`（把绑定里 `AuType.QFQ` 换成 `AuType.NONE`）实现；qfq 探针走默认 loader（73 次 none / 5 次 qfq）。
4. **标签改写**：provider 给行打常量 `price_adjustment=“qfq”`，裸价时该标签错——落盘前按实际 autype 改写，parquet 列与 meta 一致。
5. **一处自伤并已修复**：qfq 探针与 A 层裸价写到同名 `<sym>.parquet`，覆盖了 NVDA/AVGO/TSLA/WMT/META 的裸价；已改存 `_qfq.parquet` 并**重取裸价 5 次**（`futu/refetch_raw_symbols.json`）。
6. **Longbridge 只走 recent 通道**：未调用 history-range，跨源价差以最近共同 40 根替代历史区间（计划 §T1.2③）。
7. **跨源价差恒 0 非独立校验**：两 broker 共用同一美股行情上游，只能证明管道/对齐正确，不能证明价格真实；volume 有 8/50 只非零差异。

## 八、给 T1.3 / T1.4 的输入

**T1.3：**
- 覆盖率门槛 **FAIL** → **不得放行**扩到规则宇宙；须先换源或显式把 C 层列为已知缺口后再评审。
- 「退市/改名子集 100% 有结果」字面达标（Futu 归因 18/18=100%），但须附第四条两条保留（synthetic 指纹不可辨真伪；LB「有行」含 4 僵尸 + 2 错证券）。
- 字段：OHLCV + 复权因子完整率 100%（结构层）；行业 broker 无解须外部 GICS/EDGAR sic；股本以 Longbridge static 为主、退市走 EDGAR（AAPL/MSFT dei 逐位相等为证）。

**退市价采购必要性结论（核心）：**
- C 层 18 只真实历史可得仅 **WHR（Futu 事件窗 275 行）+ TWTR（LB 结束段 40 行）** → 真实标的可用历史 **52/68 = 76.5%**。
- **Futu 与 Longbridge 均无法提供退市标的的历史价格**（Futu=synthetic 错误行；LB=invalid symbol / 冻结僵尸 / 复用码错证券）。
- **结论：要建「当时存在的股票」历史面板，必须从外部采购退市价数据源**；EDGAR 仅覆盖股本等基本面、无日线价格。这是 T1.3 之后扩宇宙的前置采购项。

**T1.4：**
- broker 当前证券列表**无法回溯退市**——Futu 对退市码返回同一 synthetic 行；Longbridge security-list 是 overnight-eligible 精选子集（5000 只 scanned；TWTR/ATVI/FRC/SIVB/SBNY/Q/FB 不在，ANSS/JNPR/HES/WHR 在）——**ABSENCE 不能证明退市，PRESENCE 证明仍在册**。
- 历史成分须来自 T1.1 外部数据集（fja05680 快照 / Wikipedia oldid 等），broker 列表仅用于「当前在册」交叉。

## 九、产物

- `artifacts/t12-60-symbol-sample-2026-09-16/REPORT.md`（工程侧完整报告）
- `artifacts/t12-60-symbol-sample-2026-09-16/`：`sample/`（清单）、`futu/`（60 parquet + 78 meta + `fetch_summary.json` + `refetch_raw_symbols.json`）、`longbridge/`（63 csv + 72 meta + `fetch_summary.json`）、`probe/`（`futu_basicinfo.json` / `longbridge_probe.json`）、`analysis/`（`analysis.json` + `ANALYSIS.md`）、`constituents.csv` / `snapshots.csv` / `fja05680_updated.csv`
- 额度台账：`data/futu_quota_ledger.jsonl`（本任务追加行见 §六）

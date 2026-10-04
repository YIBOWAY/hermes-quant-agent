# T1.3 缺口补源阴性测试收据（本地 longbridge skills / CLI）

日期：2026-09-16 ｜ 编制：Claude Phase 1 workflow `wf_1b600347-218`（探针 agent + 对抗复核 agent，共 2）｜ 对应计划行：**T1.3**（T1.2 收据 §八给出的"退市价采购必要性"的替代路径检验）

口径与纪律：全程只读——只调 `longbridge` CLI 的读命令（kline / static / quote / calc-index / valuation-rank / industry-valuation / company / auth status），未登录/登出、未安装/升级、未改任何配置；Futu 未触碰。沙盒下 CLI 因写 `~/Library/Logs/Longbridge` EPERM 及 DNS 拦截失败，均按既定协议以 dangerouslyDisableSandbox 原样重跑，两次结果逐字节一致。原始输出与逐字错误归档于本会话 evidence/phase1-t13-lb-skill/（7 个 md，仅记录文件大小与 sha256 前缀，无任何密钥正文）。

问题原文（主人指令）："T1.3需要的数据，你看看能不能用本地安装的longbridge这个skills来提供？"

## 一、总结论

**不能。** T1.3 缺的是 C 层 18 只退市/改名旧码的历史日线价格；本地 longbridge CLI 唯一能服务"指定日期区间历史"的通道（`kline history`）在本机 OAuth 账户上**对所有标的（含在册对照 AAPL/NVDA）都是死通道**，已激活套餐不含 history-candlestick 权益；last-N 通道只能产出空 / 僵尸 / 错证券 / 仅尾段四种结果。T1.3 覆盖率门槛仍 FAIL，**付费退市价源的采购决策仍是唯一通路，回到主人决策**。

## 二、决定性证据（逐字复现）

**1. 区间历史通道 quota 死锁（权益缺位，非限流）：**

```
longbridge kline history NVDA.US --start 2024-01-02 --end 2024-01-31 --format json
→ Error: WebSocket error (status=7, code=301607): history candlestick symbol count out of limit, requested:0/limit:0   （exit=1）
```

NVDA 独立连跑 3/3 字节一致，AAPL 同区间同错。`requested:0/limit:0` 两端皆为 0——不是会重置的限流，是该 OAuth 账户（member_id=9620567）**无 history-candlestick 权益**。已激活套餐：US_QBBO_OpenAPI / US_UTP / US_OPTIONS_L1_RT_EXT / HK_L2_Mainland_all_platforms / HK_HangSungIndex_AllTerminals / CN_L1_ChinaMainland_EL / SG_L1_GreatChina——均不含该权益（升级套餐是否能解锁超出本探针证据，未推断）。

**2. 两个错误族划分缺口标的（族界=是否仍在 Longbridge 证券池，非退市年代）：**

| 族 | 错误 | 判定 | 实测标的 |
|---|---|---|---|
| 池内码 | 301607 quota 0/0 | 符号被识别但被拦 | SIVB / TWTR / FB / Q / JNPR / HES |
| 退休码 | 301600 invalid symbol | 证券池已完全除名 | FRC / ATVI / XLNX / **MRO / CTLT / WLTW / ABMD**（复核新测 4 只） |

退休码的 static/quote 返回空 + `no data … Did you mean ".X.US"?` 提示（空结果非错误码），CLI 已将其从美股证券池整体退休。**即使权益解锁，这 7 只也永久不可得。**

**3. last-N 通道（`kline <SYM> --count 8`）对 C 层的四类输出：**

| 输出类型 | 标的 | 内容 | 可用性 |
|---|---|---|---|
| 空 / invalid | FRC / ATVI / XLNX / MRO / CTLT / WLTW / ABMD | 301600 | 无 |
| 僵尸（冻结带量） | SIVB | 8 根完全相同 106.040 / vol 11485729，日期 **2026-04-08..17**（公司 2023 已倒闭） | 无（主动误导） |
| 僵尸（冻结零量） | **JNPR / HES**（verify 新增判例） | 8 根钉死价（39.950 / 148.970），volume=0，2026-09-03..15；quote 此时明确 status="Delisted" 但 kline JSON 无任何标志 | 无（最隐蔽：无错误码、无成交，朴素消费静默摄入假平线） |
| 错证券（复用码） | FB / Q | static 证实：FB.US=ProShares S&P 500 Dynamic Buffer ETF（AMEX），Q.US=Qnity Electronics（NYSE）；两者 quote status="Normal" | 无 |
| 真实但仅尾段 | TWTR | 真实 OHLCV 止于 2022-10-18..10-27（收购收盘），static 保留真实股本 | **唯一真值，但不能指定区间、只有尾部** |

**4. 侧通道全部无历史价格序列：**
calc-index：NVDA 真值、SIVB 全 "-"、TWTR 近零；valuation-rank SIVB 空数组；static 股本 SIVB 全归零、退休组无记录；industry-valuation 对池内退市名（JNPR）返回真实 pe/pb/ps 基本面序列但 price_close/market_value 仍为 0、SIVB 全空——**对补价格历史无任何帮助**。

**5. 检测器口径陷阱（随门槛引用的保留）：**CLI quote 暴露的是**字符串**字段 `status`（"Normal"/"Halted"/"Delisted"），并非 T1.2 探测器所读的数值 DELISTED=2；复用码 ETF（FB.US）报 "Normal" → 退市过滤器漏判；SIVB 报 "Halted" 非 "Delisted" → delisted-only 过滤也漏。且 kline JSON 本身无 status 字段，下游仅凭 kline 无法识别僵尸行。

## 三、skill 文档与实测不符处（记入缺陷，未改 skill 文件）

1. `longbridge-market-data` SKILL.md 第 81 行把 kline 标注 "Public — no login required"——本机已持有效 OAuth token，kline history 仍 quota 0/0；该「Public」宣传对 history 子命令不成立。
2. `longbridge-fundamentals` SKILL.md 未列出股本能力（实际在 `static` 的 total_shares/circ._shares），易漏用。
3. CLI 版本 0.28.5（symlink 目录 0.24.0）；0.28.6 可用但按纪律**未升级**。

## 四、对抗复核结论（verify agent，8/12 判 CONFIRMED）

复核独立复跑了**从未测过的 4 只 C 层标的**（MRO/CTLT/WLTW/ABMD，全 301600）、对照（AAPL/NVDA，全 301607 复现）并追加 JNPR/HES/ATVI。claim 核验：10 条 CONFIRMED、2 条 PARTIAL（探针"皆因 quota"过度概括——退休码死在 301600 而非 quota；skill 文档盘点有一处归属修正）、含 1 条 **REFUTED**："按退市年代分层可得性"不成立——2004 级退市的 MRO/CTLT 完全退休、同级的 HES（2024）与 JNPR（2025）却被保留，**真正的轴是当前证券池成员资格**。复核新增第三类僵尸判例（JNPR/HES 冻结零量）已并入 §二。8 项缺陷全部为表述粒度问题，**主结论未被推翻且被加强**。

## 五、给 T1.3 / 后续流程的输入

- T1.3 覆盖率门槛维持 **FAIL、不放行**；longbridge skills 路线正式关闭（本收据为关闭存档）。
- 唯一通路仍是外部付费退市价源（Norgate/Sharadar/CRSP 等）——**采购+预算属主人决策**，本线不越权。
- 不依赖付费源的 T1.4（S&P 500 历史成分双轨构建）并行推进中，不受本结论阻塞。
- 数据层纪律增补 3 条判例（写进后续取数代码的校验清单）：
  1. **证券池成员资格**决定 Longbridge 可得性（301600 退休 vs 301607 池内），与退市年代无关；
  2. last-N 僵尸行新增"钉死价+volume=0"类型（JNPR/HES），校验必须在"行数+名称+日期窗"之外再加 **volume 恒 0 / OHLC 恒等**检测；
  3. quote.status 是字符串枚举而非数值 DELISTED=2，且对复用码错证券报 "Normal"——**不能作为真数据 gate**。

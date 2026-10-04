# T1.3 Tiingo 回填批次二（b15–b20）与两处契约勘误

日期：2026-09-20（执行：Claude 主会话；主人预授权的一次性回填，产物只落 artifacts）。承接 `2026-09-17-t13-tiingo-backfill-batch1.md`。

## 一、批次台账（UTC 时间戳见各 fetch_summary）

| 批次 | 时间（本地） | 请求 | ok | 备注 |
|---|---|---|---|---|
| b15 | 09-18 16:08 | 34 | 13 | 预算停 |
| b16 | 09-18 16:09 | 11 | 5 | 429 停 |
| b17 | 09-18 17:14 | 34 | 17 | 预算停 |
| b18 | 09-18 17:15 | 17 | 8 | 429 停 |
| b19meta | 09-20 09:30 | 12 | 3 meta_ok | 身份补探（见 §三） |
| b19 | 09-20 09:33 | 35 | 16 | 429 停 |
| b20 | 09-20 09:47 | 1 | 0 | 429 即停（小时额度未回充；cron `d0fda203` :08 续跑） |

## 二、当前权威台账（**2026-09-20 晚更正：按行数核验，非文件存在性**）

> 本节为中间态（b21 前）。**最终账以 §七 的 `manifest_panel_v2` 为准：203 全覆盖 + 9 部分 + 13 零覆盖 + 23 无文件 = 248。**

按 universe_need_tiingo=248 逐只读 parquet 行数核验（此前"220 就绪"是按文件存在计数，包含 12 个 0 行空壳，已作废）：

- **有效 parquet（≥300 行）191**；另有 **9 只合法短史**（BRCM 26、PCP 25、BXLT 242、CVC 106、CPGX 254、HOT 190、HAR 299、FTR 279、SOLS 223——各自历史本就在窗口起点或退场日前结束，日期窗与退场日吻合）
- **墓碑 12**：6 只上游真缺席（CBS、ENDP、ESV、FRC、HFC、MNK）+ **6 只 ticker 复用身份不符**（BK、POM、SPLS、CSRA、NFX、APC——服务窗整体落在实体离场之后，各自墓碑内含证据）
- **待重取 36**：原剩 8 只（AVB、CAG、CPB、EA、EQR、MMC、POOL、SATS）+ 13 只假墓碑（见 §六）+ 12 只 0 行空壳（CCE、TYC、BBBY、TMK、ADS、CTL、COG、GPS、BLL、PKI、RE、ABC）+ 3 只疑似截断（DISCA、PEAK、WRK，重取一次待判）

191+9+12+36=248 ✓。cron `d0fda203`（每小时 :08，durable）续跑；36 只×2 请求≈2 个额度窗。全部定案时写总结收据并自删。

## 三、契约勘误与判例（本批新认知）

1. **meta 通道只覆盖当前在市证券**：UTX、SYMC、SIVB、BHGE、DWDP、HRS、JEC、KORS、WYND 共 9 只 meta_absent 但价格历史完整有效——这 9 只的身份判定落在价格尾部取证（span-flags/zombie 判例），不能走 name+exchangeCode 门。SWN、DNB、TGNA meta_ok。
2. **ticker 复用跨市场/跨年代判例（6 例）**：BK（TSX Canadian Banc Corp）、POM（2025-2026 窗 $0.07–6.09，Pepco 2016 已离场）、SPLS、CSRA、NFX、APC 同型——服务窗起点晚于实体离场日，即 Tiingo 在该代码下只服务复用者。处置一律：删 parquet/meta，写 `identity_mismatch_ticker_reuse` 墓碑（含服务窗与实体名证据）。与批次一 §7.1 的 T1.4 实体绑定疑问单互证。
3. **空帧探针缺陷（已修）**：200+空帧（transient）曾被照写 0 行 parquet，续跑逻辑视为已完成——静默毒化（MMC 首发，另有 12 例同型）。已删 12 个空壳文件，脚本改为空帧不落盘。
4. **13 只假墓碑（最重，见 §六）**。

## 四、脚本变更（累计）

`probe_tiingo.py` sha256 轨迹：`34fca7af…`（批次一）→ `1747f989…`（09-20 空帧不落盘）→ **`2a0178a3…`**（09-20 瞬态/终局分离，见 §六）。

## 五、遗留（不静默）

1. 重取：cron 续跑（重点：CPB/POOL/CAG/EA/AVB 5 只当前在市、其余为缺口与墓碑，见 §七）。
2. MMC 的 T1.4 实体绑定疑问（Wikipedia 有 MRSH 条目）**已由 §七 的 MMC←MRSH 续码回收实证解决**（同疑点另有 BK←BNY、EQR←VMRK、SATS←ECHO：record 里的 depart 多为改名交棒而非消亡）。
3. 完工判据更正为：**按成员期覆盖核验**（records.intervals ∩ 窗口，逐月），非行数或文件存在性；随后出总 manifest（`manifest_panel_v2.json/md`）。
4. records 侧缺陷待修（SATS/MMC/EQR 的实体期与真实证券期错位、CCE 成员窗与 2010 退市冲突、离场归因 unknown）——补 `rename_handoffs` 须以外部公司行动公告为准，不得依赖 master。

## 六、更正：13 只假墓碑的根因与处置（2026-09-20 晚）

**发现**：T2.4 设计侦察独立指出盘上问题，逐只复核证实——20 个墓碑里 13 个（ABMD、CERN、CTXS、DRE、FBHS、IPGP、MBC、NLSN、PENN、PVH、TWTR、UA、UAA）内容不是 not-found 定案，而是 `network error … [SSL: UNEXPECTED_EOF_WHILE_READING]`。按批次一收据自己的判例，网络错误不是终局。

**根因**：`probe_tiingo.py` 的 `fetch()` 把 `urllib.error.URLError`（SSL EOF/超时）与 404 同型抛成 `SymbolError`，而价格循环的 `except SymbolError` 分支写终局墓碑——一次网络抖动即永久退役一个符号（b14 窗口一次性退役 13 只）。

**修复**：新增 `TransientError`（网络/SSL/超时、HTTP 5xx），与 `SymbolError`（HTTP 4xx、200 正文 not-found）分离；价格与 meta 路径均新增瞬态分支——**瞬态只记录、不落盘、不写墓碑**，下窗自动重试。已用真实 URLError（连接拒绝）实测映射正确。

**处置**：13 个假墓碑已删（回归重取队列）；5 只复用码墓碑化；12 个空壳删除；3 只疑似截断删档重取。全部 33 项动作记于盘上 `corrections-2026-09-20.jsonl`。



## 七、重命名续码回收：+15 只（2026-09-20 晚，本批最重要的数据回收）

T2.4 设计评审指出面板身份问题后，处置 workflow（3 调查 + 合成 + 对抗复核）逐只判定 248 只，核验员**推翻了三处会永久退役可恢复符号的误判**，并给出机制：**改名交棒的实体，历史挂在继任码下**（老码要么被外国/他实体影子占用、要么直接 404；Tiingo 无任何「老码指向美国实体」的写法，已实测 MMC.US/MMC:US 均 404）。

**实证**：对 17 个继任码各打 1 次 meta+prices（`--tag successor-a/b`），12+4 只的序列**逐月覆盖老符号的成员期**且价格轨迹与真实历史吻合（BB&T $36.65、L Brands $94.00、HCP $38.23、Alliance Data $271.71、BNY Mellon $39.97→139.43、AmerisourceBergen $101.87→175.98）。已按老符号名重写 parquet 并记 `rename_rekey.json` 溯源（15 只）：

| 老码←继任码 | 月覆盖 | 行数 | 老码←继任码 | 月覆盖 | 行数 |
|---|---|---|---|---|---|
| BK←BNY（2026-05-21 改码） | 125/125 | 13458 | COG←CTRA | 70/70 | 9126 |
| MMC←MRSH | 121/121 | 9753 | CTL←LUMN（同宇宙内） | 57/57 | 9789 |
| EQR←VMRK | 128/128 | 8332 | CBS←VIAC（盘上已有） | 48/48 | 3524 |
| SATS←ECHO | 4/4 | 4708 | BBT←TFC | 48/48 | 9188 |
| ABC←COR | 92/92 | 7917 | HCP←DOC | 47/47 | 9790 |
| GPS←GAP | 74/74 | 9864 | PEAK←DOC | 53/53 | 9790 |
| TMK←GL | 44/44 | 9753 | LB←BBWI | 68/68 | 10383 |
| ADS←BFH | 54/54 | 6352 | | | |

**明确排除（各带原因，记入 `rename_rekey.json.excluded`）**：**STI←TFC（合并同类陷阱：TFC 2019 前序列是 BB&T 自己的价格，不是 SunTrust 的，STI 序列无延续）**、FTR←FYBR、VIAC←PSKY、PARA←PSKY、WRK←SW（继任码序列起点晚于成员期）；CCE←CCEP（records 侧存疑：CCE 成员窗 2016-01..05 与其 2010 退市冲突，待修 records 后再判）。

**本日修正后的最终账（manifest_panel_v2）**：**203 只成员期全覆盖**（晨间 178）+ 部分 9 + 零覆盖（有文件）13 + 无文件 23 = 248。零覆盖 13 只（ADT/SNDK/TE/EMC/DO/SE/FTR/DNB/DOW/MON/CA/STI/INFO）为收购/后继实体段，Tiingo 无该实体成员期数据；无文件 23 = 10 墓碑（上游真缺席）+ 5 只当前在市未取（CPB/POOL/CAG/EA/AVB，cron 下窗取）+ 8 只缺口（CCE/TYC/BBBY/BLL/FBHS/PKI/RE/WRK）。

**登记但不阻塞的使用限制**（详见 `manifest_panel_v2.md`）：PCL/CAM 须切 2025+ 复用尾块；HOT 仅 2016-01..09；BHGE 成员窗须截到 2017-07-03..2019-10-18；SBNY/SIVB 接管后零量僵价须丢零量行；AABA/YHOO 同实体同窗（相关 0.99985、非逐字节相同）须保一；KORS/CPRI 逐字节重复保 CPRI；收益一律用 adjClose（CHK 1:200、XRX 1:4、LVLT 1:15、NKTR 1:15 实测连续）；**幸存者偏差警告**：不可用组高度集中于改名/复用/破产退市，T2.4 须显式登记该选择并做可用/不可用两组退市前收益对照。

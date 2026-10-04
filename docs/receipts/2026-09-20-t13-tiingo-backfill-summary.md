# T1.3 Tiingo 回填终账（b21–b23 + succ2/succ3）：8 只缺口结清，另召回 4 只被漏判的可恢复符号

日期：2026-09-20（执行：Claude 主会话；主人预授权的一次性回填与收尾修复，产物只落 `artifacts/t13-tiingo-panel-2026-09-17`）。承接 `2026-09-20-t13-tiingo-backfill-batch2.md`（该收据 §七 留下 8 只 `gap_or_pending` 缺口，即本文结清的对象）。
面板侧动账同步落 `evidence/phase2-t24-2026-09-20/datalayer-v2-SEALED-amendment-2.md`（manifest 升 v4）。

## 一、批次台账（UTC，fetch_summary 为准）

| 批次 | UTC | 本地 | 请求 | ok | 跳过已有 | 停止原因 |
|---|---|---|---|---|---|---|
| b21 | 02:47:03 | 10:47 | 48 | 13 | 146 | 预算耗尽（48/48），停在 meta:RE 之前 |
| b22 | 06:44:29 | 14:44 | 16 | 1 | 230 | 正常结束（无 429） |
| b23 | 06:44:54 | 14:44 | 2 | 0 | 231 | 正常结束（把 RE 补到连续两次空帧） |
| succ2 | — | — | 8 | 4 | 0 | 正常结束（BALL/FBIN/RVTY/EG，见 §四） |
| succ3 | — | — | 4 | 2 | 0 | 正常结束（JCI/BYON，见 §五） |

b22 一次打完全部 8 只残缺口，未触发 429；b23 只用 2 请求把 RE 从 streak=1 推到终局。全部批次与封版**同脚本**（sha256 见 §七）。

## 二、终账（三项计数）

按 `universe_need_tiingo`（248）逐只核验：

**parquet 234 + absent 14 + pending 0 = 248 ✓**

净变化：v3 时的 231/17/0 → 234/14/0（+4 召回、−1 WRK 删档、+1 WRK 墓碑、−4 老码墓碑）。**8 只缺口已整项结清**：4 只召回（§四）+ 4 只墓碑化（BBBY/CCE/TYC 空帧 + WRK 错实体）。

## 三、14 个墓碑清单与成因（按机制四类）

1. **上游真缺席（5）**：`ENDP`、`ESV`、`FRC`、`HFC`、`MNK` —— meta/价格 HTTP 200 但正文 not-found。
2. **ticker 复用身份不符（5）**：`APC`、`CSRA`、`NFX`、`POM`、`SPLS` —— 服务窗起点晚于实体离场日（墓碑内含 `served_window`/`wanted` 证据，判例同 BK）。
3. **200+空帧、无美国序列（3）**：`BBBY`、`CCE`、`TYC` —— 连续两次 HTTP 200 + 2 字节空正文。
4. **错实体捕获（1）**：`WRK` —— 见 §六。

> 本轮 b22 起初产出 **7** 只第 3 类墓碑（BBBY/BLL/CCE/FBHS/PKI/RE/TYC）；其中 **BLL/FBHS/PKI/RE 四只经 §四 核验为误判并已撤回**，故最终第 3 类只剩 3 只。

## 四、召回 4 只被漏判的可恢复符号（本收据最重要的更正）

**发现**：v3 的继任码排查对 17 个继任码各打一次（`successor-a/b`），但**遗漏了 4 个改码继任码**。实测四者逐月覆盖老码成员期，属封版判例「改名交棒的实体，历史挂在继任码下」的同一类（与 MMC←MRSH、BK←BNY 同型）。这**不是**新知识，而是既有判例的**漏采**——与批次二 §七 那次「推翻三处会永久退役可恢复符号的误判」同型，属同一失败模式的复发。

| 老码 | 继任码 | 成员期（records） | 逐月覆盖 | 继任码序列 | 行数 |
|---|---|---|---|---|---|
| BLL | BALL | 1996-01-02..2022-05-10 | **317/317** | 1984-09-07..2026-09-18 | 10589 |
| FBHS | FBIN | 2016-06-24..2022-12-19 | **79/79** | 2011-09-16..2026-09-18 | 3773 |
| PKI | RVTY | 1996-01-02..2023-05-16 | **329/329** | 1983-04-06..2026-09-18 | 10950 |
| RE | EG | 2017-06-19..2023-07-10 | **74/74** | 1995-10-03..2026-09-18 | 7791 |

身份与起源自证：**FBIN 序列起点 = 2011-09-16**，正是 Fortune Brands Home & Security 的分拆上市日；RVTY/BALL/EG 分别始于 1983/1984/1995，**远早于老码 records 起点**，唯一合理解释是继任码承载老实体全史。四者 meta 全为 **NYSE**（`Ball Corp`／`Fortune Brands Innovations Inc`／`Revvity Inc`／`Everest Group Ltd`），无 ASX 影子占用。衔接价量级吻合：BLL 退场日收 69.09、FBHS 收 55.15、PKI 收 114.21、RE 收 347.06。

**实现**：按既有方法**按老符号名写 parquet**（与 `BK.parquet`/`BNY.parquet` 同型，**逐字节相同**，可核 sha256），删老码空帧墓碑，记 `rename_rekey.json.applied`（15 → 19）。四码均在 PIT 网格内（BLL 75 月、FBHS 78 月、PKI 87 月、RE 73 月），故进入可评估集。

**影响**：全覆盖 208 → **212**，严格档可评估 203 → **207**、宽松档 208 → **212**（算式见 amendment-2）。

## 五、登记但不召回（2 处，各带证据）

1. **CCE←CCEP：数据确实存在，但按前裁决继续 defer。** 实测 CCEP 序列 **1986-11-24 起**（= 可口可乐企业 1986 年 IPO）、10028 行，对 CCE 成员期 1998-10-08..2016-05-31 **覆盖 212/212 月**。不召回的**唯一**理由是 records 侧缺陷未修：**CCEP 自身也是 248 内的符号，其 records 窗为 2016-01-04..2016-05-31，与 CCE 的窗重叠**（前裁决原文 "defer until records fixed"）。本收据把证据从"未知"升级为"已证覆盖 212/212"，修 records 后应 rekey 并登记 CCE/CCEP 同体重复对（处置同 KORS/CPRI 保一）。**未擅自推翻既有裁决。**
2. **TYC、BBBY：确认无继任可延**（本轮补测 JCI/BYON，各 1 次 meta+prices）：
   - **TYC←JCI 排除**：JCI meta `Johnson Controls International plc`，序列 **1985-03-27 起 = 江森自控自己的历史**，非 Tyco 的。合并中存续实体是收购方 → **合并同类陷阱**，与 `STI←TFC` 完全同型。
   - **BBBY←BYON 排除**：BYON 序列 **2002-05-30 起 = Overstock/Beyond 自己的历史**；2023 年是**品牌收购**，BBBY 的股权未延续。

## 六、WRK：错实体捕获的处置（原报告项，已执行）

- **证据**：`meta/WRK.json` = `{name: "WRKR LTD", exchangeCode: "ASX", startDate: endDate: "2024-07-05"}`；parquet 仅 1 行。
- **复现性**：`corrections-2026-09-20.jsonl` 前窗已记 `suspect_truncated_requeued "1 rows"`，本轮**同型复现** → 非截断，是 Tiingo 命名空间下该码被异市场实体占用。
- **已执行**：删 `WRK.parquet` 与 `meta/WRK.json`，写 `WRK.absent`（`verdict: identity_mismatch_ticker_reuse`，含 served_name/served_exchange/served_window 证据），记 `wrong_security_tombstoned`。继任码 SW 早已排除（序列 2024-07-08 起、为合并后新实体）。

## 七、契约勘误与治理核对

1. **`ok` 判定不含身份门（本轮最重的机制性勘误）**。`probe_tiingo.py` 把"非空帧"一律记为 `ok`，不看 `exchangeCode`/`name` 是否为目标实体——WRK 即此型（异市场实体捕获被记成成功）。**身份门实际存在于 `build_manifest.py`（`US_EXCHANGES` + `name_agrees`，判例 4），不在采集脚本**；即门在流水线下游而非入口。面板侧的补偿是 manifest 的 `zero_coverage_with_file` 类。**建议**：采集脚本应加同一道门，否则每次回填都会重新引入错实体文件。
2. **meta 可用 ≠ 序列可服务**。CCE 的 meta 是 ok（ASX: Carnegie Clean Energy），价格却返回空帧；BLL/FBHS/PKI/RE 的 meta 是 NYSE 但 `name: null`、价格空。身份门不能只走 meta。
3. **继任码排查须穷尽改码表**。§四 的漏判根因是人工枚举继任码（17 个）而非由公司行动表驱动——凡是"老码空帧 + 有新码"的组合都应机械地试一遍，不能靠逐个想。
4. **空帧终局需两次连续**，故新缺口至少要跨两个额度窗才能定案（RE 在 b22 记 streak=1、b23 才终局）。
5. **脚本无漂移**：`probe_tiingo.py` sha256 = `04e9be5580025a32df0363a0a444f739b479eb5569e8ab20d39a56adb8053f6e`，与 `manifest_panel_v3.json` 记录的 `probe_sha256` **逐字节一致**。
6. **契约行为复核通过**：空帧不落盘、已有文件/墓碑自动跳过（b22 skip 230、b23 skip 231）。
7. **盘上另有 21 个不在 need 表内的 parquet**，是 `rename_rekey` 的继任码产物，**勿当成员符号消费**：`BALL/BFH/BNY/BYON/COR/DOC/ECHO/EG/FBIN/FYBR/GAP/GL/JCI/MRSH/PSKY/RVTY/SW/TFC/VMRK/VMW`，外加 `SPY`（8465 行，基准 ETF，疑为对照取数）。故目录 parquet 总数 **255** ≠ need 表覆盖数 **234**。
8. **封版封印未破**：`datalayer-v2-SEALED.md` sha256 `9d2463e9…` 与 `.sha256` 文件一致——本轮**未改封版正文**，动账全部走 amendment-1/-2 机制。

## 八、后续

1. **T2.4 数值已由 amendment-2 更新**：全覆盖 212、严格档 207、宽松档 212、不可用 41/36；`manifest_panel_v4.json` 已落面板目录与本 evidence 目录两处（与 v3 schema 同构、仅值变）。
2. 待办（不阻塞）：records 侧缺陷（SATS/MMC/EQR/**CCE-CCEP 同体重复对**——本收据新增最后一项）；修后按 §五 召回 CCE。
3. 可选加固：按 §七.1 给 `probe_tiingo.py` 加身份门（US 交易所 + name 一致性），防止未来回填再现 WRK 型污染。
4. cron `d0fda203`（每小时 :08）**已删** —— 248 只已全部落 parquet 或墓碑，续跑条件不再成立。

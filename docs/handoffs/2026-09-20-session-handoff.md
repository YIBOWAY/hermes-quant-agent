# 交接件：2026-09-18 → 09-20 session（Hermes-quant-agent / ai-quant-platform）

> **09-20 独立复核更正**：本文保留原 session 的陈述，不再作为完成判定。T2.9 是本地部分就绪、云端未验收；248 个旧码补取结案不代表 Phase 1 或宽宇宙完成；T2.4 的 v4 manifest 缺9条使用限制且207清单身份仍有冲突，原“数据层封版/只剩两前置”不足以授权正式首跑；T2.5 仅证明当前实现不合格，不证明所有静态方法必不收敛。当前状态、官方公司行动纠错及可复算新输入审计见[独立审查](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-09-20-plan-and-phase2-independent-review.md)和[计划 v3.1](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md)。正文“所有4xx终局”和“上市期与成员期矛盾”的概括不可继续执行。原封版/清单字节保留，新审计 manifest 独立存放且明确 blocked。

**给下一个 agent 的起点**。本件自足：先读 §1 定位，再按 §2 逐任务看结论与证据路径，§3 是必须知道的判例，§4 是待办与决策归属，§5 是权威文件索引。

---

## 1. 一句话与坐标

**本 session 推进了 Phase 2 的四个任务（T2.9 落地部署、T1.3 数据前置收官、T2.4 数据层封版、T2.5 七轮迭代终判），其中两项完成、一项设计完成待实施、一项判定为"现方法不可稳定达标"并**触发安全阻断**。**

| 坐标 | 值 |
|---|---|
| HQA 仓 `main` tip | `5394d6c`（工作树干净） |
| Platform 仓 `main` tip | `e23e39ed`（**已部署**到镜像） |
| 部署镜像 | `HQA/data/_runtime/agent-v02-work/ai-quant-platform` = `e23e39ed` |
| T2.5 分支 | `feat/t25-review-agent` tip `5d5a9cd9`（**未合并、未部署**） |
| 计划 | `docs/plans/2026-09-14-alpha-research-reset.md`（**v3**，§8 常设授权；零人工审批，但见 §4 阻断项） |
| 远端 | **两仓都没有 push**：GitHub 上的 main 都停在 2026-08-15，本地分别领先 ~170 / ~262 提交；推远端是主人保留动作 |
| 定时任务 | 无（回填 cron `d0fda203` 已按指示自我删除） |

**安全红线全程未动**：`kill_switch=true`、`live_trading_enabled=false`、`release_authorized=false`、DSR 0.95 / 相关 0.7 / 1bp+5bp 未改、冻结策略历史未换源、无远端 push、无正式库 migration。

---

## 2. 逐任务

### 2.1 T2.9 协议修复 —— ✅ 完成并部署

**做了什么**：capabilities 增 `universe` + `data_availability` 两个**只增**键（既有键逐值不变、schema_version 不变）；Grok 团队文档口径统一（TEAM.md 七命令清单 + 会话对账段 + OSAP 逐项巡检废止 + 七角色卡同段字节一致 + 日结"漂移"小节 + reconcile 限定单 job 恢复）；新增 `scripts/hqa-daily-reconciliation.sh`（只读快照，不装 cron）。

**部署**：Platform `e23e39ed` → 镜像 ff。**同一个 ff 顺带把已合未部署的 T2.2/T2.3 增量码带进镜像**（observe-only：`_COMMON_SOURCES` 零改、指纹中性有测试锁、gate_v2 switch 保持 closed、study VERSION v1→v2 使研究下次按需重算）；未重启服务（无 API 面变更，CLI 每次调用新进程）。

**证据**：`docs/receipts/2026-09-20-phase2-t29.md`；前后快照 `evidence/phase2-t29-2026-09-18/caps-{before,after}.json`（线上 CLI 实测：新增键恰为两个、零键删除、红线原样）。

**未决**：T2.9(5) Grok 总监 Description 的 Computer Use 粘贴（自 09-15 起工具不可用）；"云本对账零漂移"验收需等云端下一次自然消费的日结收据。

### 2.2 T1.3 Tiingo 回填（T2.4 的数据前置）—— ✅ 收官，248 只全部定案

**终账：234 parquet + 14 墓碑 + 0 待取 = 248**；其中 **212 只成员期全覆盖**（按 records.intervals ∩ 2016-01..2026-08 逐月核验，非文件存在性）。

**本 session 的净收获**：178 → 212 全覆盖。三类修复：

1. **13 个假墓碑**（ABMD/CERN/CTXS/DRE/FBHS/IPGP/MBC/NLSN/PENN/PVH/TWTR/UA/UAA）——根因：`fetch()` 把 `URLError`(SSL EOF) 与 404 同型抛 `SymbolError`，价格循环据此写**终局**墓碑，一次网络抖动永久退役符号。已加 `TransientError` 分离（瞬态只记录、不落盘、下窗重试）。b21 单批回收约 7.4 万行真实历史。
2. **改名交棒回收 19 只**（见 §3.1）。
3. **12 个 0 行空壳**（200+空帧被照写 parquet，续跑逻辑视为已完成——静默毒化）+ **3 只疑似截断**复判。

**探针三处缺陷已修**，`probe_tiingo.py` sha256 轨迹：`34fca7af` → `1747f989`（空帧不落盘）→ `2a0178a3`（瞬态/终局分离，此行同时加了"两振空体结案"）→ **`04e9be55`（当前）**。

**证据**：`docs/receipts/2026-09-20-t13-tiingo-backfill-summary.md`（终账）、`...-batch2.md`（§六/§七 含判例与更正）、盘上 `corrections-2026-09-20.jsonl`、`rename_rekey.json`、`manifest_panel_v4.json`。

### 2.3 T2.4 宽宇宙记分卡 —— 📐 设计完成、数据层封版，**未实施**

**设计**：27 个打分对象（5 内置 + 2 promoted + 17 intake 公式 + `stocks_price_multifactor` 三成分）；横截面用 **T1.4 月末 PIT 成员网格**（非 248 静态名单——后者只是"需要退市史的旧码"覆盖清单）；窗口 2016-01-01..2026-08-31；基准 SPY；复权口径统一（面板 Tiingo adj / 生产 Futu qfq，逐符号单源不混拼）。

**数据层 v2 封版**（`evidence/phase2-t24-2026-09-20/datalayer-v2-SEALED.md` + 修订 1/2）：四门 KEEP 判据（成员期逐月覆盖【右开语义写死】/ 身份门【含 rename_handoffs 19 条】/ 9 条使用限制 / 实体级单计权）；**可评估 = 207（严格档）/ 212（宽松档 +5 boundary）**；逐月截面宽度中位 79、最大 151，**无月 ≥300**（扩取批判非前置、登记为未来增强）；warmup 纪律（181 只 pre-2016 有 ≥250 观测；不足者记 not_evaluated 不填 0）；**BHGE 前代码判例**（records 1996 起属前代 BHI 时代 → 成员窗收窄到 2017-07-03..2019-10-18）。

**实施前置（只剩两项）**：records 侧实体期缺陷（SATS/MMC/EQR/CCE 的 `records` 与真实证券期错位）+ §10 实施前检查项（含 SATS→ECHO 的 master 双行实测）。

**证据**：`docs/receipts/` 尚无 T2.4 收据（实施后出）；设计文档与裁决全在 `evidence/phase2-t24-2026-09-20/`（`spec.md`、`critique.json`、`datalayer-decisions.md` D1–D12、`datalayer-v2-SEALED.md`、`manifest_panel_v4.json`、`panel-disposition.md` + 其复核）。

### 2.4 T2.5 审核代理 —— ⛔ 七轮迭代终判：**现方法不可稳定达标**

**做了什么**：七轮"实现 → 双独立对抗核验"（每轮核验员自建全新语料 + 全树 67 模块扫描 + 基线树前后对照）。终态六套语料全部 ≥90%（自造 43 例 1.00 / 独立 50 例 1.00 / 误报网 0 / novel 28 例 0.964 / v3 40 例 0.975 / v4 31 例 1.000），全树 census 与基线**逐字节相同**，套件 337 绿，ruff 干净，仪器 29/29 冻结。

**但终判结论是否定的**：七轮里**三次**"修一处、坏一处"（四轮引入 C07 阻塞级误报命中 10 个真实模块、六轮引入 C06 阻塞级误报、七轮引入 C01/C06 阻塞级漏检），只有五轮干净。**第七轮的两个核验员给出相反结论**（语料侧判"纯收窄"，新形侧抓到放行形状不在任何语料里）——即"语料达标 ≠ 语义正确"。

**这是方法学问题**：17 个检查器是 AST 形状匹配，在对抗压力下同时追高检出与零阻塞误报/漏检，等于在没有语义模型的情况下拟合不断扩大的形状边界。

**→ 因此：gate_v2 切换、候选人自动晋级、审核代理替代三道人闸，全部继续阻断**（计划 §8 A8 的前置是 T2.5 校准通过；本 session 判定该前置不应视为满足）。**要不要走结构化重构（四类高价值检查改差分执行，Phase 级工作量）或接受"检查器降为建议层"的降级姿态，是主人决策。**

**证据**：`docs/receipts/2026-09-20-phase2-t25-verdict.md`（逐轮表/残余清单 G1–G7/三路径）、`...-rounds1-4.md`、`...-round2.md`；`evidence/phase2-t25-2026-09-18/`（七轮校准报告 + 冻结仪器，臂已 chmod 只读）。

---

## 3. 必须知道的判例（下个 agent 会用到）

### 3.1 Tiingo 命名空间与改名交棒机制（本 session 最重要的数据发现）

- **老码失效**：Tiingo 的 `/tiingo/daily/{plain_ticker}` 对若干代码返回**外国上市实体**（MMC → ASX 的 MITRE MINING、ABC → ADBRI、COG → COG FINANCIAL、GPS → GPS ALLIANCE、TMK → TAMASKA、ADS → ADSLOT、CCE → CARNEGIE），价格端点对这些返回 2 字节空体；**没有任何"用老码取美国实体"的写法**（`MMC.US`/`MMC:US` 实测均 404）。
- **改名交棒的实体，历史挂在继任码下**。本 session 实证 19 条（`rename_rekey.json`）：BK←BNY、MMC←MRSH、EQR←VMRK、SATS←ECHO、ABC←COR、GPS←GAP、TMK←GL、ADS←BFH、COG←CTRA、CTL←LUMN、CBS←VIAC、BBT←TFC、HCP←DOC、PEAK←DOC、LB←BBWI、BLL←BALL、FBHS←FBIN、PKI←RVTY、RE←EG。**回收前必须逐月核验覆盖成员期 + 价格轨迹对得上**（本次 19 只全部 100% 月覆盖）。
- **反例（不得回收）**：`STI←TFC` 是**合并同类陷阱**——TFC 2019 前的序列是 **BB&T 自己的价格**，SunTrust（STI）的序列没有延续，用 TFC 冒充 STI 是错的；`FTR←FYBR`/`VIAC←PSKY`/`PARA←PSKY`/`WRK←SW` 的继任码起点晚于成员期。
- **错实体捕获**：`WRK` 的盘上数据是 ASX 的 WRKR LTD（1 行，两次复现）→ 墓碑。
- **头号教训（复发两次）**：继任码排查**必须穷举**。第一次漏了 6 个（v3 复盘时），第二次又漏了 4 个（收尾时 BALL/FBIN/RVTY/EG）——同一失败模式复发。凡是"老码 404/空体/异实体"的，都要反查**实体改名/换码链**，而不是直接判缺口。

### 3.2 探针的瞬态/终局纪律

`URLError`（SSL EOF/超时）与 HTTP 5xx = **瞬态**（只记录、不落盘、不写墓碑，下窗重试）；HTTP 4xx 与 200 正文 not-found = **终局**（写墓碑）。200 + 2 字节空体 = **两振出局**（连续两次才写墓碑，单次不落盘）。违反此纪律会造成"一次网络抖动永久退役一个符号"（本 session 修了 13 个）。

### 3.3 面板使用限制（T2.4 实施者必须照做）

`manifest_panel_v4.json` 的 `usage_restrictions` 逐条可执行：PCL/CAM 须切 2025+ 复用尾块；HOT 仅覆盖 2016-01..09；BHGE 成员窗截到 2017-07-03..2019-10-18；SBNY/SIVB 接管后零量僵价须丢 `volume==0` 行；AABA/YHOO 同实体同窗（相关 0.99985、非逐字节相同）须保一；KORS/CPRI 逐字节重复保 CPRI；收益一律用 **adjClose**（CHK 1:200、XRX 1:4、LVLT 1:15、NKTR 1:15 实测连续）。**幸存者偏差警告**：不可用组高度集中于改名/复用/破产退市，T2.4 须显式登记该选择并做可用/不可用两组退市前收益对照。

### 3.4 AST 检查器的结构性结论（T2.5）

见 §2.4。一句话：**别指望再迭代能收敛**；若要恢复自动化晋级，需把最高价值的四类（PIT 前视、静态宇宙、成本记账、异常吞噬）改成**差分执行**（合成数据跑候选、与参考实现对照、按行为差异判定——C05 的 lookahead 探针已是此路），AST 检查器降为辅助信号。

---

## 4. 待办与决策归属

**可自主推进（无需主人决策）**
1. **T2.4 实施**：前置只剩 records 侧缺陷（SATS/MMC/EQR/CCE）+ §10 检查表；数据层已封版，可直接按 `datalayer-v2-SEALED.md` 施工。
2. **records 侧缺陷修**：`universe_tiingo.json` 的 records 实体期与真实证券期错位（SATS 成员期仅 2026-03..06 与 EchoStar 2009 上市史矛盾；MMC/MRSH、EQR 同类），修法须以**外部公司行动公告**为准，不得依赖 master 推断。
3. **T2.6/T2.7/T2.8**（沙箱、Grok 假设卡 v2、周收敛）：T2.6 在计划里排在 T2.5 之后——**T2.5 已终判，可解耦推进**。
4. **T2.9 余项**：Computer Use 恢复后粘贴总监 Description。

**须主人决策**
1. **T2.5 三路径择一**（混合姿态 / 结构化重构 / 继续迭代）——决定 gate_v2 与自动晋级何时能恢复。
2. **是否推远端**（两仓都停在 08-15，本地领先 170+/262+ 提交）。
3. **T1.4 的 A8 重标定**（源证伪设计下界 [495,510] vs fja 1996–2000 实测 487–493，批次一 §7.1 遗留）。
4. **退市价源采购**（Norgate/Sharadar/CRSP）——T1.3 覆盖率缺口的唯一通路。

---

## 5. 权威文件索引

**收据（HQA `docs/receipts/`）**
- `2026-09-20-phase2-t29.md` — T2.9 落地与部署
- `2026-09-20-t13-tiingo-backfill-summary.md` — 回填终账（含 14 墓碑机制四分类）
- `2026-09-20-t13-tiingo-backfill-batch2.md` — 批次二 + 假墓碑根因 + 续码回收判例
- `2026-09-20-phase2-t25-verdict.md` / `-rounds1-4.md` / `-round2.md` — T2.5 终判与逐轮

**证据（HQA `evidence/`）**
- `phase2-t29-2026-09-18/` — capabilities 前后快照
- `phase2-t24-2026-09-20/` — 设计 spec + critique + D1–D12 裁决 + 封版终稿 + manifest v4 + 处置表与其复核
- `phase2-t25-2026-09-18/` — 七轮校准报告 + 冻结仪器（只读）+ 臂 digest 基线

**盘上（Platform `artifacts/`，gitignored）**
- `t13-tiingo-panel-2026-09-17/` — 234 parquet + 14 墓碑 + meta + fetch_summary + `manifest_panel_v4.json` + `corrections-2026-09-20.jsonl` + `rename_rekey.json` + `probe_tiingo.py`(sha `04e9be55`)
- `t14-sp500-membership-2026-09-16/` — PIT 月末成员网格（368 月末 / 183371 行）

**代码**
- Platform `e23e39ed`（已部署）：`src/quant_system/research/external_intake.py` 的 `universe`/`data_availability`
- Platform `feat/t25-review-agent` @ `5d5a9cd9`（**未合并**）：`src/quant_system/research/review_agent/`（检查器 + 校准语料）
- T2.2/T2.3 增量码已随镜像 ff 进入部署面（observe-only，switch closed）

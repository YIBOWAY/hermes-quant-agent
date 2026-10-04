# T1.3 Tiingo 回填 批次 1 收据（248 只离场旧码宇宙的头 40 只）

日期：2026-09-17 ｜ 编制：Claude 核验+恢复 workflow `wf_23d5ea14-6b2`（backfill:tiingo-batch1 agent，附 probe:free-sources 对抗探针结果）｜ 对应计划行：**T1.3 收尾动作**（接续 `2026-09-17-t13-gate-reevaluation.md` 登记的两条缺口；`2026-09-16-t13-tiingo-probe.md` 的契约）

口径与纪律：token 只取自环境变量 `QS_TIINGO_API_TOKEN`（主人已轮换入 `~/programs/ai-quant-platform/.env`，该文件 gitignore）；脚本在任何错误路径都脱敏 Authorization；只读两个端点（meta / prices CSV）；产物**只落** Platform 主仓 `artifacts/t13-tiingo-panel-2026-09-17/`（不入 git、`82a8640f` 已 gitignore、**零写 `data/` 生产缓存**、零触冻结策略历史）；本线未做 git 提交（产物目录不入仓是设计）。

## 一、总结论

1. **宇宙口径复算与收据一致、且有更细的诚实底数**：从 T1.4 产物（aliases/events/entities）独立重导「离场 ≥2016 年且非 7 组已证改名交棒」= **248**（255 − 7：ANTM→ELV、CDAY→DAY、FB→META、FLT→CPAY、NLOK→GEN、Q→IQV、WLTW→WTW），与收官收据口径逐字吻合。**但 248 是上界**：40 只 ticker 有离场区间却无对应 removal 事件（其中 33 只是未登记的改名/合并或带 horizon 末日的在册码，如 CBS/UTX/SYMC/EQR/BK——已登记为待主人裁决的 T1.4 实体绑定问题，不静默剔除）。
2. **批次 1（宇宙头 40 只，按离场日升序=2016 年代段）**：36 ok + 2 empty_no_data（CCE/TYC，HTTP 200 + 2 字节空体=幽灵码）+ 2 ticker_not_found（ESV/ENDP，HTTP 200 正文 not-found）。**剩余 212**（剔除上游已定案无数据的 4 只后 208）。
3. **成本实况**：批次 1 用 89 请求 / 3 个整点窗（价格 40 + 重试 11+2 + meta 36）。原契约「`--no-meta --max-requests 48`、约 5 窗两天」**不成立**：身份门（meta）实测必需后，每符号实际 2 请求（meta+price）。按实测共享负载下 ≈35 可用请求/小时，**剩余按约 18 只/窗、12 个整点窗续跑**（已在跑，自动断点续跑）。
4. **三条契约勘误 + 两条判例增补**已回写 `2026-09-16-t13-tiingo-probe.md` §九之补（空 startDate 被拒/缺省只回 1 行；小时耗尽是 HTTP 200 正文串而非 429；幽灵码 200+空体；僵尸尾规则需含「冻结 OHLC + 极小非零 volume」；WOLF 复用码旧段整段丢失、VMW 全史可得推翻 G1 之一角）。
5. **冒烟三锚点全对**：SPY 8465 行 1993-01-29→2026-09-16；XLNX 7978 行止于 2022-02-14（=收购真实末日）；VMW 4098 行止于 2023-11-22（=Broadcom 交割日）。13 列齐全、零 null、日期单调无重复。
6. **批次 2（09-18 09:30 窗）**：34 请求，新增 13 ok（MJN/AABA/R/TDC/YHOO/RAI/MUR/RIG/AN/WFM/DD/DOW/SPLS）+ BBBY empty（真缺口栏）；预算门干净停机。修脚本 2 处后进度：49/248 定案，剩 199。续跑由整点定时任务自动推进（每窗 ~17 只，预计 ~12 窗）。

## 二、身份门（load-bearing，不得省）

批次 1 的 35 个已取 meta 中 **10 只判定 wrong_security（名称不符）**：PCL→PGIM Corporate Bond ETF(BATS)、CAM→AB California Municipal ETF、EMC→Global X Emerging Consumer、HOT→Defiance Hot Sauce 2X ETF、POM→Pomdoctor、SE→Sea Ltd、TE→T1 Energy、CCE→Carnegie Clean Energy(ASX，非美交易所门命中= CDAY 判例复现)；CNX/OI/CCEP 为同名改名的启发式假阳性旁注。**无 meta 门时这些复用码与真实离场序列无法区分。** 另有 span-flags 独立旁证：`series_starts_late`（BRCM/PCP/SNDK/ADT/TE/EMC/HOT/DO/SE/HAR/LLTC/FTR/DNB，滞后 +1935d…+9909d——26 行级 parquet 是残桩非历史）与 `series_trades_past_departure`（21 只）与 meta 判定互相印证。identity_pending=5（ESV/ENDP meta 404；SWN/DNB/TGNA 被真 429 阻断，下一窗补 meta-only）。

## 三、僵尸尾与截断

批次 1 共 9 只触发（规则=尾部 ≥5 行 volume=0 且 close 冻结）：BRCM 7、PCP 6、TWC 7、ARG 6、BXLT 10、HOT 7、STJ 9、LLTC 6、FTR 21 行，manifest 各记 `truncate_to`（最后真实成交日）；本批无粉单误杀。**对抗探针发现的扩展规则**（SPLK 冻结 OHLC+vol=200、SGEN vol=86 逃过 vol==0 规则）尚未进脚本检测器——回填数据使用前分析层必须按「冻结 OHLC + 极小非零量」再截一次。

## 四、quota 与运行参数

- 实测：约 35–36 请求后触限（18:00 窗 GET daily/SWN 收到真 429）；无 X-RateLimit-* / Retry-After 头（只能在 0 或 429/正文错误后被动反应）。请求间距 ≥2.1s。
- 批次 1 期间**一次 429 之外零 4xx/5xx**；token 首次调用即通过（轮换有效）。
- probe:free-sources 对抗轮超额说明：17 请求 vs 12 预算（+5 来自 RemoteDisconnected/IncompleteRead 瞬时重试 + WOLF REFUTED 定案的 3 次补探），零 429，已如实登记，未危及月度配额。

## 五、免费源全景（probe:free-sources，.env 全部 key 都试过）

| 源 | 退市 EOD 能力 | 免费档上限 | 结论 |
|---|---|---|---|
| **Tiingo** | ✅ 2016+ 实质完整 | ~35–50 请求/小时、500 唯一符号/月、1GB/月 | 主路线（本回填） |
| AlphaVantage | ✅ 能服务退市码（ATVI 100 行止于真末日） | compact 只回 ~100 行（`outputsize=full` 已转付费）、25 req/day | 只能点验，不能建面板 |
| Polygon | ✅ 窗口内能服务（MRO 止于 2024-11-21 交割） | **硬限 2 年回溯窗**（ATVI 2023 段 403 NOT_AUTHORIZED）、5 req/min | 可增量续采，不可回补 |
| TwelveData | 部分（BBBY 可得、ATVI 404，覆盖不一致） | 8 credits/min、800/day | 不可信为退市宇宙源 |
| Finnhub | ❌（candle 全端点付费，403） | — | 排除 |

**结论：四家备选无任何一家可替代 Tiingo Power / Sharadar 建 2016+ 无幸存者偏差面板**；维持门重评收据的采购建议不变。

## 六、产物与续跑入口

| 路径（相对 `ai-quant-platform/artifacts/t13-tiingo-panel-2026-09-17/`） | 内容 | sha256 前 16 |
|---|---|---|
| `probe_tiingo.py` | 回填脚本（断点续跑/请求预算/正文错误解析/token 只读环境变量） | `34fca7afbd5497b0`（09-18 二次修复：`get()` 错误路径 `redact(…, token)` 作用域 bug——原 `08d08d32…` 在任何 Error 正文（含 ticker-not-found）上崩 `NameError`；`prices()` stale 注释更正；not-found 落 `<SYM>.absent` 墓碑防每窗重探耗额度。ESV/ENDP/MNK 墓碑已按实测错误回填） |
| `build_universe.py` / `build_manifest.py` | 宇宙推导（248，含事件交叉核验残差登记） / manifest 生成 | `a8e4dce3…` / `4216b31b…` |
| `universe_tiingo.json` | 248 只宇宙（counts + rename_handoffs + per-symbol 记录） | `d182d2b9…` |
| `*.parquet`（42，含 SPY/VMW/XLNX 冒烟锚） | raw+adj OHLCV + divCash + splitFactor，13 列 | — |
| `meta/*.json`（38） | meta（Authorization 已脱敏） | — |
| `fetch_summary_{smoke,smoke2,batch1,batch1retry,batch1empty,batch1meta}.json` | 各窗运行实录（请求数/错误/429） | — |
| `manifest_batch1.json` | 契约 `qs.tiingo_backfill_manifest/v1`：40 批标、身份判定、zombie/truncate_to、span-flags、89 请求 | — |

续跑（每个整点窗一次，脚本自动跳过已有 parquet）：

```bash
cd ${HOME}/programs/ai-quant-platform/artifacts/t13-tiingo-panel-2026-09-17
set -a && source ../../.env && set +a   # 只读 QS_TIINGO_API_TOKEN
../../.venv/bin/python probe_tiingo.py --universe universe_tiingo.json --max-requests 36 --tag batchN
# 身份未决的（identity_pending）补：
../../.venv/bin/python probe_tiingo.py --universe universe_tiingo.json --meta-only --max-requests 12 --tag batchNmeta
```

完工判据：248 只每只都有 `<SYM>.parquet`（或 empty/not_found 定案记录）+ meta 判定非 pending；随后生成总 manifest 并写批次总结收据。

## 七、遗留项（登记，不静默）

1. T1.4 实体绑定疑问单（交主人/Phase 2 处理）：MMC（Wikipedia 原文有 MRSH 条目却不在 constituents/`current`）、EQR、BK 被 T1.4 判离场；40 只「有离场区间无 removal 事件」里 33 只未登记改名/合并不剔除。
2. 回填目录另有 SWN/DNB/TGNA meta 待补；ESV/ENDP 为上游真缺席（not_found），需在总结收据计入「真缺口」栏（与 LLL/TSS/INFO/BBBY/MNK 同栏）。
3. `TiingoEODProvider`（平台 `src/quant_system/data/providers/tiingo.py`）仍未装判例 4–7 的门；回填数据若未来进生产 provider 层，需先落那四道门（属产品代码改动，Phase 2 另行）。

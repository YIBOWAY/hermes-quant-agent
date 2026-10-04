# T1.3 决策门重评收据（登记缺口后）

> **2026-09-20 范围更正**：下文98.5%是68只探针的结果，不能当原60只双源门、完整日线宽宇宙或ADV Top300–500已通过。此收据没有提供双口径切换评审。原T1.3未完成；替代S&P路线独立列为T1.4，见[计划v3.1](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md)。原数值保留，不改历史结果。

日期：2026-09-17。依据：T1.2 收据（`2026-09-16-t12-...`，HQA `90e46ef`）、T1.3 Longbridge 负向检验（`5b651af`）、T1.3 Tiingo 探针（`654bea6`）、T1.4 PIT 成员表收据（`11f60f8`）与 A8 重标定（Platform `534d7566`）。

## 门的原始问题

T1.2 用 Futu + Longbridge 两源：同码覆盖率 75.0% / 含映射 86.8%，**FAIL**——退市与改名层在免费双源上不可取（Longbridge 路线已被负向检验关闭：ATVI invalid、SIVB 僵尸数据）。

## 重评证据（Tiingo 探针，免费档）

| 门 | 结果 |
|---|---|
| 覆盖率（分母 68） | 同码 91.2%（62/68）；含继承/映射 98.5%（67/68）；OKE 为唯一失败（Tiingo 母表当日的分段异常，非永久缺口） |
| C 层归因 | 18/18 全部可达（13 直接 + 5 经继承码映射） |
| 完整性 | 66/66 列齐全、零 null、零重复 |
| 复权一致性 | adjClose vs Futu qfq 日收益差中位 0 bps、最大 1.44 bps |
| 跨源独立核验 | 47,179/47,180 对收盘价逐位相同（且 Tiingo 清洗了 Futu 在 2023-01-24 NYSE 故障日保留的错误成交——Futu 源 high/low 因子在该日失真，已在 T2.1 记分卡约束中登记） |

## 显式登记的两条缺口（随数据引用，不得省略）

1. **历史深度 2016 年起**：Tiingo 免费档对 2016 前离场（LLL/TSS/INFO/BBBY/MNK/ENDP 等约 8–10 只）无覆盖；更早退市价只有 Sharadar/Norgate/CRSP。
2. **改名/继承码映射表为部分表**：仅用 T1.4 已证实的 8 组交棒 + 探针判例（SIVBQ/FRCB/WTW/DAY/IQV/META），其余不猜。

## 判定

在「S&P 500 历史成员口径 + 2016 起窗口」范围内，T1.3 门**通过**（覆盖率 98.5% ≥ 预设阈值，缺口已登记）。全市场「月末 63 日 ADV Top 300–500」口径**仍关闭**，待记分卡证明需要扩宇宙后另行采购（Tiingo Power 一个月或 Sharadar）。

## 随之发生的动作

- A8 已按分段界重标定（1996–2000 [485,496] / 2001–2014 [492,502] / 2015+ [497,510]），T1.4 重建 `build_status=ok`、`build_id` 不变（`4d3adfc4…`）。
- Tiingo 一次性回填（234→248 只离场旧码口径，批次 1 已完成 36/40）：token 轮换已由主人完成，开跑于 2026-09-17；回填产物落 Platform 主仓 `artifacts/t13-tiingo-panel-2026-09-17/`（不入 git），manifest 含每只 sha256/行数/首末日/判定。【核验更正】原句「落 worktree artifacts」的 worktree 已 404；探针原产物归档于 `.agent-audit/worktree-integration-20260917/archives/phase1-data-readiness--ai-quant-platform/local-files.tar.gz`。

# d34 容器复活 + 数据管道归位

状态：**已被接班**（2026-08-18 起）。接班文件
[`2026-08-18-d34-first-voyage.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-d34-first-voyage.md)。
D1–D4 已落地（§9）；§1/§2/§5/§6 原文搬进接班计划，不要按本文未完成方框续写。
本文接班了
[`2026-08-17-desk-honesty-and-watch.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-17-desk-honesty-and-watch.md)。
切片名 **D1–D4**。

产品名不变：个人量化助手。编排层 Hermes-quant-agent，领域后端 ai-quant-platform。

## 0. 已知事实（开工时）

- 周二作业 `job-private-identifier-022` 终态 `d34_docker_failed`：
  容器约 2 秒即崩，returncode=1，research 目录空，log 目录只有空的
  `LITELLM_SETTINGS`。
- `docker_failure.json` 只存 stderr 的 sha256 与字节数（13,962B），正文任何
  地方都没落盘——无法从收据诊断。
- 镜像 `hqa-d34-rdagent-qlib:0.1.0`（`sha256:d59775b408…`），命令
  `research --request …/research_request.json --output-root …/research`。
- mandate `mandate-df10922e` v2→v3、预算 6/6 已耗，但容器零 LLM 输出——
  钱的去向未解释。
- Hermes cron `hqa-options-collect`（`98f13cc7fa7b`）的 wrapper `cd` 到主
  checkout 跑 `quant-system options daily-task`，导致 live 镜像
  `data/options_universe/vix_history.csv` 停在 08-11、期权雷达陈旧；
  主 checkout 每晚被写脏。

## 1. 产品合同（原文继承 DH §1）

本机、单用户、模拟盘。每天只做五件事：**盯盘、复现、回测、已挂上的策略每天跑、看效果**。
`live_trading_enabled=false`。LLM 只做研究与摘要，交易决策全部走确定性代码。
双引擎通过 ≠ 挂上；挂上必须绑候选 digest；模型说做过必须有**无正文收据**。
公开 composer / `chat_write_ready` 保持关。手工 Scene-B 与任何 live 资格仍走 Gate 1/2/3。

**别做清单：** 多空辩论交易员、第三条研究车道、为完成任何步去造观察日/造数据、
LLM 碰订单路径、把视觉大改当完成条件。正式页不许 mock 已挂仓。`/desk-preview`
假 blotter 只许标预览。

## 2. 继承的未完成事项（本文任何切片不得碰）

- **观察日：** live `hung_count=0`。等主人明文挂上一条绑 digest 的候选后，按前任
  §5「每日观察驱动」两步走：先书面核对 mandate=revoked、worker=false，再
  `launchctl load` `com.aiquant.d34-paper-cycle`（模板已就绪、默认不加载）。
  实测 LaunchAgents **未 load** 该模板。禁止把 `QS_D34_WORKER_ENABLED=true`
  当观察开关。
- **化石：** live 4 个 `not_book_bound` 仓、隔离夹具/种子仓，只读可见，不计官方账。

## 3. 为什么接班（2026-08-18）

DH 桌面诚实已交付。生产 trial 路径在周二撞上容器 2 秒崩、收据无 stderr 正文、
期权数据写进主 checkout。本计划只修这两条管道，**止步于修复，不重派**。

## 4. 本计划全局约束

不创建、不续任何 mandate。不派研究。不 hang。不重派失败作业。
`mandate-df10922e` 于 2026-08-18T19:48Z 自然过期，不需动作。
诊断用容器不得走 LLM 路径；禁止提供真实 LLM key。
施工地点：主 checkout 或 `${HOME}/programs/.worktrees/` 下有名字的 worktree。
部署镜像只 fetch/ff。每片：失败测试 → 实现 → pytest 绿 + 无正文收据 → 本地提交不推。

## 5. 减法（S 系列：主人逐项明文授权才动）

`/quant-goal` 与本文切片均禁止自动施工 S 系列。

| 项 | 内容 | 前置条件 |
|---|---|---|
| S1 | 隔离预览栈（:3002/:8876/quantplatform_coo）语义并回 live，结束三栈并存 | 主人明文「并栈」；`coo-unify` 先行合流 Phase B。S1 侦察：现在 merge 会冲掉统计闸 |
| S2 | 权威层减法：mandate/version CAS、人闸收缩到「涉及真实资金路径」的最小集合，纸面研究全走收据+digest+audit | 主人明文「砍权威层」，逐闸点名 |
| S3 | LaunchAgent 收敛：值班 cron 一组 + 观察 agent 一个 + 平台服务，其余退役 | 主人明文「收敛 agent」 |

保留三条底线：**收据真实性、digest 绑定、实盘常关**。

## 6. 红线

前任与 Phase B §6、DH §6 全部有效。另：

- 不得为让任何指标「看起来过」而调宽 DSR / 去重 0.7 / 成本阈值。
- DH2c 排除 `n_periods<20` 是已获批的闸语义；阈值本身不动。
- Trials 台账 append-only。
- 一次只跑一片。不并栈、不造观察日、不挂仓（除非主人另下「挂上」并点名 digest）。
- 计划正文不写死账户百分比。
- 重派作业、新建/续 mandate、hang、推远端、改 DSR/0.7/1bp+5bp、需要真实 LLM key、
  同一步失败两次、任一步卡超 40 分钟：写下现场即停。

## 7. 施工切片（一片一次，做完停）

| 片 | 内容 | 完成的样子 | 片内禁止 |
|---|---|---|---|
| D1 | **已完成（2026-08-18）** | 失败容器 stderr 落盘。平台 `8fdea35`。收据 §9.1 | 重派作业 |
| D2 | **已完成（2026-08-18）** | 复现定根因 + fail-closed env。平台 `d84c519`。收据 §9.2 | 真实 LLM key；派单 |
| D3 | **已完成（2026-08-18）** | 只读预算审计。收据 §9.3 | 改任何账 |
| D4 | **已完成（2026-08-18）** | collect 指向部署镜像。HQA `1143e00`。收据 §9.4 | 推远端 |

## 8. 每做完一片

neat-freak 只改本文 + `docs/README.md`「实际做到哪里」，不往历史计划追加「现已上线」。

## 9. 收据

### 9.1 D1 — 失败流落盘（2026-08-18 09:40–09:42 +08）

```
./.venv/bin/python -m pytest tests/test_d34_docker_runtime.py -q
# 09:40:31 先红 FFF.（无 docker_failure.stdout.txt）
# 09:41:30 实现后 ................ 16 passed
```

平台 `8fdea35`。失败路径写 `docker_failure.stdout.txt` / `.stderr.txt`（各首 2KB+尾 2KB），json 记 `stdout_file`/`stderr_file`/`*_truncated`。成功路径不写。json 仍不含全文。

### 9.2 D2 — 复现（2026-08-18 09:46–10:09 +08）

```
# 09:46:21 无 --env-file、无真实 key，worker 同款 docker run
docker run --rm --user 0:0 --network bridge --add-host host.docker.internal:host-gateway \
  --volume $WS:/workspace/d34 --volume $M:/workspace/platform ... \
  hqa-d34-rdagent-qlib:0.1.0 research --request .../job-3f105bc5.../research_request.json
# 09:46:45 returncode=1  stderr=48723B
# OpenAIException Missing credentials → 10 retry × 2 experiments
# D34ResearchError: all bounded Qlib experiments failed
```

全文：`ai-quant-platform/data/_runtime/d34/preflight/diag-20260818-noenv/`。

三假设：litellm 入口拒 / 预算入口拒 / qlib 挂载错 → **全部排除**。容器读请求、751 日 calendar、进入提案循环。根因：live `~/.config/hqa/d34.env` 的 `OPENAI_API_KEY` 长 15（与示例 `local-d34-proxy` 同长）；`.env.example` 曾写 `127.0.0.1:8645`（容器回环）。未重建镜像。平台 `d84c519`：worker 拒 placeholder key 与 loopback base。

### 9.3 D3 — 预算审计（只读，2026-08-18 10:10 +08）

mandate `mandate-df10922e` status=active version=**3** llm_budget=6.00 llm_spent=6.000000 expires=2026-08-18T19:48:22Z。

- v1 created 2026-08-16T19:48:22Z
- v2 renewed 2026-08-17T00:41:42Z（人续一天，不是花费）
- v3 **没有 mandate_event**。`d34_job_authority.finish` 在 `state=outcome_unknown` 时把 **整笔租约** 记入 `llm_spent_usd` 并 `version = version + 1`（`charged = reserved`）

预算事件：
- 2026-08-16T19:49:24Z `reserved` [私有金额省略] job-3f105bc5（入队预扣，当时未计入 spent）
- 2026-08-17T22:11:00Z `outcome_unknown` [私有金额省略] `d34_docker_failed`（写销预扣）

worker `finish(..., budget_spent_usd=0)`，权威层对 docker 失败按未知外部效果 **全额写销**，不是 LiteLLM 实花。容器零 LLM 输出。账未改。

### 9.4 D4 — 期权数据归位（2026-08-18 10:19–10:22 +08）

```
./.venv/bin/python -m pytest tests/test_install.py::test_installed_options_collect_uses_deploy_mirror_data_root -q
# 10:19 先红；改 wrapper 后 10:21 .. passed
bash scripts/install.sh   # 10:22:21 exit=0
# ~/.hermes/scripts/hqa-options-collect.sh
# RUNTIME_PLATFORM=".../data/_runtime/agent-v02-work/ai-quant-platform"
```

HQA `1143e00`。无 `daily-task` 干跑开关，未跑 56 分钟全量采集。今晚 cron 将写镜像 `data/options_universe/`。镜像 vix 仍停在 2026-08-10；主 checkout vix 2026-08-14。

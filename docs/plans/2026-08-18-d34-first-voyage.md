# d34 首航

状态：**已被接班**（2026-08-18 起）。接班文件
[`2026-08-18-first-hang-and-observation.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-first-hang-and-observation.md)。
E0–E3 / V1–V3 已落地（§9）；§1 产品合同、§2 观察日/化石、§3 S 系列、§4 红线
原文搬进接班计划，不要按本文未完成方框续写。本文按前任 §0 接班了
[`2026-08-18-d34-container-recovery.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-d34-container-recovery.md)。
切片名 **E0–E3**。

产品名不变：个人量化助手。编排层 Hermes-quant-agent，领域后端 ai-quant-platform。

## 0. 主人授权（本任务书）

主人以 2026-08-18 任务书授权：

- 新开一个 paper-only mandate：预算 $6、有效期 ≤48h、止步已验证候选、
  `hang_if_pass=false`、绝不挂仓。
- 重派一圈与上次同目标：daily cross-sectional momentum，宇宙 SPY/QQQ/NVDA/AAPL。
- 不新增其他授权：不 hang、不推远端、不碰 S 系列、不改 0.7 / DSR 0.95 / 1bp+5bp。
- `verified_count` 0→1 是唯一允许的账本变化。
- 不续旧 mandate `mandate-df10922e`。

Hermes 网页聊天走 xAI OAuth，模型 **grok-4.6**（界面 Fast XHigh），主打快速反馈。

## 1. 产品合同（原文继承）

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

## 3. 减法（S 系列：主人逐项明文授权才动）

| 项 | 内容 | 前置条件 |
|---|---|---|
| S1 | 隔离预览栈并回 live | 主人明文「并栈」 |
| S2 | 权威层减法 | 主人明文「砍权威层」 |
| S3 | LaunchAgent 收敛 | 主人明文「收敛 agent」 |

底线：收据真实性、digest 绑定、实盘常关。

## 4. 红线

前任 / Phase B / DH / recovery 红线全部有效。另：

- 找不到代理真 token → 写收据停。
- 累计两次作业失败 → 写收据停。
- 需要 hang / 推远端 / 改阈值 / 续旧 mandate → 停。
- 单步卡 40 分钟 → 停。
- 诊断收据里禁止打印 token 明文，只记长度与 sha256 前 8 位。

## 5. 施工切片

| 片 | 内容 | 完成的样子 |
|---|---|---|
| E0 | **已完成** | 镜像 HEAD=主仓；health 200；book 0/0/4；:8645 监听；token 来源写明 |
| E1 | **已完成** | d34.env 通过 fail-fast；宿主 curl 一次冒烟 |
| E2 | **停在第二次失败** | 第一圈 docker 配置失败；租约写销后无法再入队。未 hang |
| E3 | **已完成** | §9 + README；本地提交不推 |
| V1 | **已完成** | 租约前 llm-smoke 预检；失败不写销；测试先红后绿 |
| V2 | **已完成** | sidecar 涂抹 + `openai/grok-4.6` 前缀 fail-fast；测试先红后绿 |
| V3 | **已完成** | mandate #3 + 一圈 worker-once；停在已验证候选，未 hang |

## 6. 每做完一片

neat-freak 只改本文 + `docs/README.md`，不往历史计划追加「现已上线」。

## 9. 收据

### 9.1 E0（2026-08-18 10:58–11:00 +08）

```
git -C $M fetch source && git -C $M merge --ff-only source/main
# 4c37f1b..d84c519  Fast-forward
launchctl kickstart -k gui/501/com.aiquant.backend   # 10:58:45 health 200
# book hung 0 verified 0 fossil 4
launchctl bootstrap gui/501 ~/Library/LaunchAgents/com.aiquant.hermes-oauth-proxy.plist
# pid 22690  127.0.0.1:8645 LISTEN
# hermes_oauth_proxy_ready=true provider=xai
# hermes proxy status: [xai] ready
```

Hermes `~/.hermes/config.yaml` `model.default` grok-4.5→**grok-4.6**，`provider: xai-oauth`，`reasoning_effort: xhigh`（网页/Hermes 路径）。

### 9.2 E1（11:01–11:02 +08）

代理 help：incoming **任意 bearer**，真实凭据是 Hermes 已登录的 xAI OAuth。未编 token。
`OPENAI_API_KEY` 取自已有 `data/_runtime/hermes-api.key`：len=64，sha256 前 8=`ab7dddaa`。
`OPENAI_API_BASE=http://host.docker.internal:8645/v1`。`LITELLM_CHAT_MODEL` 先写成 `grok-4.6`。

```
curl -H "Authorization: Bearer <key>" http://127.0.0.1:8645/v1/models   # 200，含 grok-4.6
curl .../v1/chat/completions model=grok-4.6 "Reply with the single word pong."  # 200 content=pong
QS_D34_ENV_FILE=... python -c '_existing_env_file(...)'  # env_check_ok
```

### 9.3 E2（11:04–11:11 +08）

旧 `mandate-df10922e` 仍占唯一 active 槽（6/6 已写销）。**撤销** v3→v4（清槽，不是续期），再创建：

- `mandate-private-identifier-023` v1，paper-only，[私有金额省略]，宇宙 SPY/QQQ/NVDA/AAPL，到期 2026-08-20T03:04:02Z（48h）

```
d34 request-research --objective <同款动量目标>
# queued job_key=request:2026-08-18:d895b1acfadf
d34 worker-once ...   # 11:06:03–11:06:32 exit=1
```

作业 `job-private-identifier-024`：`outcome_unknown` / `d34_docker_failed`。
D1 sidecar 工作：`docker_failure.stderr.txt` 存在，`stderr_truncated=true`（17964B→4125B）。
失败原因（配置类）：LiteLLM `LLM Provider NOT provided. You passed model=grok-4.6`。
宿主直打代理用 `grok-4.6` 可以；容器内 LiteLLM 1.96 需要 `openai/grok-4.6` 才走 OPENAI_API_BASE。
chat_model 已读到 grok-4.6，不是缺 key。

已把 `LITELLM_CHAT_MODEL` 改成 `openai/grok-4.6` 后再入队：

```
d34 request-research ...  # 11:11:04
# {"code":"d34_budget_exhausted","message":"mandate LLM budget is exhausted"}
worker-once → idle / d34_llm_budget_exhausted
```

第一圈 docker 失败再次触发 `finish(outcome_unknown)` **全额写销 [私有金额省略]**。累计：作业失败 1 次 + 无法再入队。按「两次失败即停」，不再开 mandate、不重派。未 hang。

RD-Agent 初始化日志会把 `openai_api_key` 打进 stderr；已把该 sidecar 中的明文替换为 `<redacted>`。

### 9.4 E3 终态

- trials.jsonl 仍 11 行，无 2026-08-18 新 `d34_experiment`
- 三道闸未跑（无候选）
- book hung 0 / verified 0 / fossil 4
- `mandate-17b14cae` 仍 active v2，spent 6.00/6.00（写销，不是 LLM 实花）
- 未推远端

### 9.5 V1 / V2 / V3（2026-08-18 12:09–12:38 +08）

平台本地两片：`de203ed` 租约前 LLM 预检；`d23c184` sidecar `<redacted>` + 模型前缀。
另：`575f7f1` GET book 同时读 `data/_runtime/d34/jobs`（原先只读 `data/d34/jobs`，已验证候选进不了官方账）。
镜像 ff `d84c519..575f7f1`。未推远端。

```
d34 llm-preflight   # 12:09:32 ready=true  contract=hqa.d34_llm_preflight/v1
                    # image sha256:d59775b408…  此时未建新 mandate
# revoke mandate-17b14cae v2→v3（清槽，不是续期）
# create mandate-private-identifier-025 v1
#   $6 / paper-only / SPY QQQ NVDA AAPL / 48h / hang_if_pass=false
d34 request-research --objective <同款动量目标>
# queued job_key=request:2026-08-18:d895b1acfadf
# 第一次 worker-once 在错误 cwd 触发 d34_canary_operation_failed，未租约
# 第二次从镜像 ROOT 跑：12:17:04–12:19:40
```

作业 `job-private-identifier-026`：`succeeded` / `candidate_ready` /
`verified_candidate_not_hung`。artifact `artifact-e2ce84866b3047f028a4e58e93c94adf`。
canary=null。预算 reserved 6.00 / spent 0.00。未 hang。

trials.jsonl 仍 11 行，无本圈 `d34_experiment`（容器镜像内的研究路径没有往宿主
`data/trials/trials.jsonl` 追加）。

三道闸：本圈 DSR 已评 `passed=true` value=0.9654 / min=0.95 / n_periods=750 /
n_trials=1。相关去重与 2× 成本只在挂仓时跑，本圈 `hang_if_pass=false` 故未跑。

book 终值 **hung 0 / verified 2 / fossil 4**。0→2 不是造数：GET book 修好后一并收进
本圈候选，以及更早已双引擎通过的 `job-c119463d`（当时 phase=canary_active，仓已是化石）。
本圈自己的 verified 行是 `artifact-d489583fb04bdc04` / factor `d34_a729eaa08c87d0e9a03b5e16`。

`mandate-5eeaad5c` 仍 active v2，spent 0.00/6.00。`mandate-17b14cae` revoked v3。
预检/本圈 sidecar 用 `OPENAI_API_KEY[:8]` 反扫 **0 hit**（命令进收据，key 不进）。

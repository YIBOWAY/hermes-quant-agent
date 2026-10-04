# 官方 Hermes 迁移实施收据

时间：2026-09-21 13:38 +08。结论：**PARTIAL，已经切换量化项目后台；个人桌面与最终网页发送验收被锁屏/钥匙串阻挡。自动安装日程未启用。**

授权为本任务的全面迁移，不改变研究准入、Grok团队授权、模拟日历或实盘禁用政策。

## 现在实际运行什么

| 对象 | 现场状态 |
|---|---|
| 正式网站 `:3001` / 后端 `:8765` | 后端和connector已切到官方HTTP接口；`connected=true`、`chat_write_ready=true` |
| 项目Hermes `:8652` | 官方0.21.3，固定源码`3d0bdce9f92845696233d2bc569e7f521b3ef3f3`，非定制内核 |
| 项目数据 | `${HOME}/.hermes-quant-native`；与个人home分开 |
| 项目程序 | home下`hermes-agent`链接到`${HOME}/programs/.worktrees/hermes-official-release-3d0bdce9`；独立clone，tracked文件干净 |
| 个人Desktop `/Applications/Hermes.app` | 仍为旧安装；未替换，没有谎称桌面也更新了 |
| 个人后台 `:8642` | 原定制0.20.5已恢复运行，旧聊天与草稿未删除 |
| 待安装Desktop | 官方构建0.17.6，位于`${HOME}/programs/.worktrees/hermes-official-20260921/apps/desktop/release/mac-arm64/Hermes.app` |
| 待接管个人运行时 | `${HOME}/programs/.worktrees/hermes-personal-release-3d0bdce9`，独立clone、0.21.3、自己的`.venv` |
| OAuth代理 `:8645` | 仍为原入口；个人源码切换前必须先落实其独立启动路径，不能因移动旧root使它失效 |
| 正式模拟 | `dry_run=true`、`paper_trading=true`、`live_trading_enabled=false`；未手工触发任何正式周期 |

源码Platform产品提交`d99471ff`、HQA初批`9566d5d`已通过本地fetch/ff进入镜像；后续本任务的小修也按相同方式同步，不推远端。Platform镜像原有两份行情CSV变化保留。

## 已实现的边界

- Platform直接调用官方Session/Run API，不再经HQA私有Run CLI热路径。Encrypted payload原有边界暂保留，钥匙串错误不被绕过。
- 请求指纹、已确认Run ID和项目观察到的工具事件保存在项目自己的小型SQLite记录里。未知接收结果不自动创建第二次工作；超过原生去重时限仍未知时停止重提。
- 官方Run终态按原生status核对身份，不伪造私有`durable`探针或完整事件重放。审批按官方真实`request_id`绑定，返回`accepted`而非伪造`committed`。
- 停止中的回执不被当成已停止；实际终态再确认。
- `hermes-quant`是外置插件，提供`quant_account`、`quant_research`、`quant_research_status`。研究身份来自Hermes运行上下文和项目记录，不让模型自报command/Run标识。
- `hqa-quant`指引更新到1.22.0：有官方工具时走`quant_research`；身份错误不回退为伪造终端环境。原研究材料、去重和质量条件保持。
- 官方的会话fork会结束原会话，不能等价承诺旧的保留源会话/精确游标语义，因此返回`native_exact_fork_unavailable`。这项能力尚未等价迁移。
- 旧的私有合同代码留作迁移期兼容/历史用途，未宣称整个HQA已删除或全仓瘦身完成。

## 真实运行证据

1. 官方模型连通：`private-chat-identity-006`返回`NATIVE_OK`。
2. 账户读取：`private-chat-identity-007`完成；`state.db`中的真实工具消息确认`quant_account`调用一次，而非只相信回答。
3. 代码开发：`private-chat-identity-008`完成。实际调用read_file、terminal、write_file、patch；在专用目录写策略和测试，用现有BacktestEngine与ScoreSignalStrategy完成计算。
   - 路径：`${HOME}/programs/ai-quant-platform/artifacts/hermes-native-development-20260921`。
   - 输入：已有真实prices.parquet，只选AAPL/MSFT/AMD；20日预热，300日观察；1bp佣金、5bp滑点。
   - 输出：策略脚本、测试、metrics.json、equity_curve.csv、trades.csv；63笔历史回测成交。
   - 模型初次测试1项失败，修正测试中对next_open的错误断言后5项通过；主Agent另跑同一5项也通过。
   - 仅为迁移开发链路验收，不是新策略有效性证明，不登记候选，不启用模拟仓。
4. 重复和取消：`private-chat-identity-009`，同一Idempotency-Key实际返回相同Run且`replayed=true`；terminal工具开始后停止请求返回`stopping`，后续实际为`cancelled`、`interrupted_by_user`。服务重启后NativeHermesRunPort仍读取同一取消终态。
5. 真实适配器创建`private-identifier-033`并验证官方能力字段，没有伪造私有合同版本。
6. 网站验收：真实浏览器访问`http://127.0.0.1:3001/zh/hermes`，页面显示本机连接、2个既有模拟运行策略。创建的验收会话为`private-identifier-034`。
   发送界面提示“加密存储暂不可用，请解锁macOS钥匙串…重试同一次发送”。消息仍在输入框，没有实际Hermes Run。此项**未通过**，不得把后台canary当成网页完整通过。

## 日程

12个原Hermes no-agent任务均用旧调度器自身的暂停操作关闭，再安装12个`com.aiquant.business.hqa-*` LaunchAgent。没有RunAtLoad，没有人工触发，没有补跑。

维护代码：`hqa/business_schedule.py`。清单、激活记录、每次开始/结束状态与日志：
`${HOME}/.local/state/hqa-business-schedules`。

当前分钟不匹配则跳过；进程锁防重叠，minute slot唯一键防同一分钟重入。原纸面信号/成交LaunchAgent不在这12项之内，未改动。

自然观察：12:30、13:00 safety-watchdog成功；12:37、12:52、13:07 notification-drain成功；13:11 intent-payload-reconcile成功。旧兼容检查在12:30/12:45/13:00返回3，仍是原私有合同检查历史失败。迁移后wrapper按新安装清单改为官方健康检查，实际手动只读检查返回`ok / 0.21.3`；未来自然时点不提前宣称成功。

## 测试与明确未完成项

- HQA全套：1,949 passed，4 skipped（270.40s）。
- 平台Hermes相关选择：386 passed，117 skipped（无隔离库时），1个既有Starlette弃用警告。
- 最初聚焦平台检查：105 passed。
- 官方Run与去重：74 passed，58个aiohttp AppKey建议警告。
- 独立安装/忙碌延期/回退、插件、日程检查：10 passed；个人安装失败测试验证旧app、链接和config恢复，失败副本保留。
- 隔离PG补测：第一轮误用运行账号，不能创建测试库；第二轮管理员测试119 passed、5 failed，5项失败为测试库尚未预建。库创建后定向5 passed、27 deselected。不是一轮“全绿”，也未对正式库执行migration。
- 通用Codex Skill检查器拒绝Hermes已有的`version/platforms` frontmatter，未据此破坏Hermes格式；安装和项目指引测试按Hermes契约验证。

未完成：个人Desktop/默认CLI切换、OAuth代理路径清理、个人规则最终外置启用、最新历史会话增量比对、真实网页发送/同聊研究插件端到端、完整界面验收、自动安装日程启用。保留旧源码与数据，不用删旧数据掩盖迁移缺口。

## 备份和恢复边界

- 初始备份：`${HOME}/.hermes/hqa-update/backups/native-migration-20260921`，1206文件、6个根SQLite数据库online backup且integrity_check=ok；两套源码各26个个人修改文件与patch保存。
- 网站切换前env与LaunchAgent备份：`${HOME}/.hermes/hqa-update/backups/native-project-cutover-20260921`。
- 原个人root仍原位，不stash、不reset。新官方源码tracked干净。
- 新更新器为**已经实现但尚未自动启用**。只追正式release，单次绑定固定tag；新代码在别处准备，忙碌延期，失败保留旧代码/app及必要配置数据库。独立代理可能刷新OAuth凭证，回退不覆盖最新auth.json。文件产物/外部服务不属于全量自动回滚承诺。
- 最新正式发布tag查询为`v2026.9.14`；当前验收源码是更晚的固定官方main快照，不能把这两个标签混称同一发布。不会为追正式tag而倒退。

## 从这里继续，不重做已完成项

1. 用户解锁Mac与钥匙串；必要时由用户正常批准已安装加密helper的钥匙串访问。不要关闭加密或另取密钥绕过锁屏。
2. 保留的浏览器验收tab为1，URL带上述`hermes_session_id`。点“重试同一次发送”，核对一条Platform命令、一条官方Run、真实工具、完成回复；同一会话再验证缺项研究为0作业。完整研究写入只在隔离测试环境验证，不在正式账户发明新策略。
3. 个人桌面正常退出前保留其未发送草稿。先处理OAuth代理的稳定独立启动路径，再用`hqa.hermes_installation`取最新私有备份。
4. `scripts/activate_native_hermes.py`已能识别项目先迁移状态；仅在个人gateway停下、Desktop正常退出后执行，项目不必再停。原root移至同级legacy目录并修复Git worktree关联，不删除旧worktree。程序切换写checkpoint；部分失败按checkpoint处理，不盲目重跑。
5. 核实真实Desktop包0.17.6、运行Agent0.21.3、默认CLI、个人/项目各自会话、OAuth代理及旧历史可读。确认API/真实网页的验收都通过后，把安装清单phase改为complete。
6. 从部署镜像执行`install_official_update_schedule.py`：每日10:05检查并在单元空闲时更新；21:00–23:30不安装。当前执行该安装器会明确拒绝，这是预期结果。
7. 更新本收据与计划完成项；不把研究Phase2的PARTIAL状态一起“结案”。

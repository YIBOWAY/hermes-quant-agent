# Hermes 官方运行时迁移完成收据

2026-09-22续接09-21的锁屏断点。**本次Hermes迁移与自动更新工作完成；研究Phase2仍沿用自己的PARTIAL记录，未一并结案。**

## 最终安装与实际验收

- 个人与项目两套Agent均为官方 **0.21.4 / v2026.9.21**。
- 桌面完整包0.17.6已重新构建、替换并核验签名；`install-stamp.json`为
  `d337b736aa1e8ebecfab043842d13e4a2d2f48a3`、`dirty=false`。
- 个人真实界面“关于→版本与更新”显示0.21.4、提交d337b73；仍显示约182个main开发提交，
  未伪装为零。正式版检查为`up_to_date`，详见日常更新指南。
- 默认CLI为0.21.4，实际安装目录`${HOME}/programs/.worktrees/hermes-personal-v2026.9.21`。
- 项目程序为`${HOME}/programs/.worktrees/hermes-project-v2026.9.21`；两份Git工作区均干净。
- `:8642`、`:8652`健康接口均返回0.21.4；模型代理`:8645`可用；网页`connected=true`、
  `chat_write_ready=true`，实盘仍关闭。
- 个人/项目home独立，项目使用官方`HERMES_GATEWAY_LOCK_DIR`命名空间。未修改官方内核、未强制抢占后台。

## 真实网页和Agent能力

复用会话`private-identifier-034`，没有为通过验收创建正式策略作业。

| 运行 | 实际结果 |
|---|---|
| `private-chat-identity-010` | 失败，项目复制的xAI OAuth访问令牌缺失；失败保留 |
| `private-chat-identity-011` | 修复模型路由后，真实`quant_account`，原网页展示成功回复 |
| `private-chat-identity-012` | 读已有策略与metrics成功；研究工具首次返回exit78，未冒充needs_input |
| `private-chat-identity-013` | 补齐明确的数据目录配置后，工具实际返回needs_input，缺formula/universe，0研究作业 |
| `private-chat-identity-014` | 从真实网页调用文件工具新建web_migration_smoke.py，并用指定Python执行，退出0、WEB_AGENT_TOOLS_OK |
| `private-chat-identity-015` | 0.21.4升级后再从网页真实调用quant_account，回复“工具正常，账户币种USD” |
| `private-chat-identity-016` | 个人0.21.4真实模型返回PERSONAL_214_OK |

该网页会话数据库中的真实工具调用包含quant_account 2次、quant_research 2次、read_file 2次、
write_file 1次、terminal 1次；不只依据模型散文判断执行。
昨日策略开发、5项测试、真实历史面板回测与63笔历史回测成交的验收不重跑，沿用09-21收据。
本轮只读取其产物并补网页真实写文件/执行路径，没有新增正式候选、资金分配或手工模拟周期。

## 更新过程发现并修复的问题

1. 项目登录副本失效：改为经既有loopback代理访问同一Grok模型，登录只在个人home维护，
   不再靠复制OAuth令牌维持两套安装。代理执行程序固定在独立官方版本路径。
2. 研究wrapper缺`QS_DATA_DIR`：明确绑定原Platform镜像data目录；不放宽材料和交易检查。
3. 两次Git传输中断：失败均在切换前；改用独立本地clone缓存、保留可核验的远端main引用，
   正常增量获取正式tag，不再每次浅抓整棵源码树。保留失败日志。
4. 系统Python3.9备份失败：相同SQLite备份在项目Python3.11成功；手动入口与定时入口统一到后者。
   该次失败恢复了原服务，未切到未备份版本。
5. 0.21.4新增同用户host gateway识别：个人后台曾误附着到项目后台，验收失败并恢复0.21.3。
   使用官方独立锁目录后，再次真实更新成功；没有使用--force或改内核。
6. venv兼容链接被Git视为新文件：验证它只指向`.venv`后放入该安装的本地Git排除表。
   真实用户改动仍会延期，不以忽略所有变更来消除保护。
7. 原有8个自定义技能文件被官方同步覆盖：从完整保留的旧源码恢复，两个home各8个在用技能包
   改走官方`skills.external_dirs`，本地影子目录移入私有备份。实际重新同步后copied/updated均为空，
   七个当前内置同名包明确`shadowed_by_external`；另一个plan也按外部路径唯一解析。

阶段记录：`~/.local/state/hermes-official/receipts/20260922T070749Z`、`071356Z`、`072606Z`、
`073212Z`保留下载、备份和个人后台冲突失败。其中073212Z期间项目已升级成功、个人恢复旧版。
最终`20260922T074705Z/receipt.json`为`applied`，installed中两套均0.21.4。

## 历史、规则与安全状态

- 对切换前state.db的user/assistant/tool消息做多重集合指纹比较：**1,834条消息两套库均无缺失**。
  先前1,819是去重后指纹数，本轮包含重复出现的消息数量。
- 两份旧源码各26个改动文件逐个比对，**52份全部一致保留**；在用技能独立加载、可选技能保留目录、
  旧开发参考规约归档。旧源码在`~/.hermes/hermes-agent-legacy-20260921`，Git worktree引用已修复。
- 个人旧MAPLE会话实际打开并可读；原未发送“继续推进”草稿恢复，不代发。
- 旧Hermes的12个业务no-agent日程暂停，新macOS日程已有自然成功执行。09-22观察到兼容检查、
  watchdog、通知队列和payload回收成功；未手工跑研究或模拟日历。
- 精确历史游标fork不等价，仍明确拒绝；不能据此宣称所有旧私有语义都保留。

## 自动更新已经实际启用

- LaunchAgent：`com.aiquant.hermes-official-update`，每小时第5分钟，RunAtLoad=false。
- 程序：HQA部署镜像`.venv/bin/python -m hqa.hermes_official_update auto`。
- 16:05自然触发一次，`runs=1`、退出0；日志为`up_to_date`，两套0.21.4，无待更新单元。
- 桌面“更新 Hermes.command”已换成中文正式版检查入口，原快捷脚本保留在切换备份中；
  实际`--check-only`显示两套0.21.4、桌面包0.17.6和v2026.9.21，无需安装。
- 忙碌/桌面未退出时延期；保护时段不安装；预检查、私有状态备份、失败恢复记录仍保留。
  实测过下载失败不切换、备份失败恢复服务、个人启动不兼容恢复旧版，再经修复成功更新。

## 测试范围

- 本轮相关HQA源码检查62 passed。
- wrapper隔离检查曾5 failed（真实HOME的迁移标记错误影响临时安装）；修正安装路径归属与
  参数验证顺序后，安装器及更新器选择 **125 passed**，未删断言换绿。
- 完整HQA迁移发布checkout：**1,938 passed，17 skipped，272.74s**。
  其中13项依赖已退役的旧私有integration路径；其余为既有联网、真实Keychain变更等显式跳过。
  不把旧私有协议用例的跳过写成新官方协议通过。
- 正式0.21.4官方Run/去重检查：74 passed，58项aiohttp AppKey建议警告。
- 隔离PG的真实物理研究wrapper/入队去重/验证/分配合同：2 passed；未对正式库执行migration。
- 最新真实网页、个人模型、版本、历史消息和技能加载检查见上文。

Platform本次代理入口改动为54819106；其前置已有d29eb577研究审查提交随首次镜像ff带入，
不是本轮编写，未借本轮重建其前端或重启研究/模拟服务。HQA后续通过具名隔离发布分支只ff
本次Hermes代码，再合并回主checkout，其他Phase2源码与记录保留。没有推远端。

用户操作入口见[日常更新指南](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/hermes-official-updates.md)。

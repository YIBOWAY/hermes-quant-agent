# 2026-09-28 Hermes更新重复通知修复

## 原因与范围

用户再次提供通知截图，正文为“更新未完成……没有自动解决源码冲突”。
这是本地更新器统一异常文案，不是Git冲突检测结果。旧更新器每小时重复尝试、每次都通知。
失败记录中的确定性阻断是官方v2026.9.24删除了
`tests/gateway/test_api_server_run_idempotency.py`，本机更新器仍把它作为必跑文件。
原记录保留在`~/.local/state/hermes-official/receipts/20260928T020502Z/build.log`等目录，未删除。

本轮只修更新器并接入原自动日程。不主动安装新版，不停止个人或量化Hermes服务，
不操作研究作业、模拟周期、账本、数据库迁移或远端推送。

## 修复

- 同一发行版、单元、阶段、错误类型和更新器版本的失败持久去重；网络错误穿插时也不重新提醒旧失败。
- 网络失败有限退避，兼容性/安装等确定性失败阻断同版本自动重试；新发行版或更新器改动重新评估。
- 明确`apply`允许主动重试；只读`check`/`health`不发失败系统通知。
- 失败记录同步到`last-check.json`，记录阶段、错误码和日志位置，不输出异常正文或凭证。
- 上游仍保留的`test_api_server_runs.py`是必需测试；已删除的辅助文件仅存在时才执行。
  必需套件缺失仍失败，没有通过“全部跳过测试”来安装。

## 验证

修复前5项回归测试失败，包括“同一失败触发两条通知”及穿插错误导致重复提醒。
修复后通知/重试与原更新器聚焦测试**15 passed**（0.04秒），包含真实`auto`入口在
隔离状态下两次触发均不重新构建、不重复通知；网络冷却期间不发重复请求。
`git diff --check`与两处代码的`ruff check`通过。

实际候选目录`${HOME}/programs/.worktrees/hermes-project-v2026.9.24`
（`f97608f178d1ffeca59860195ab7da295f7c8e5f`）在临时`HERMES_HOME`中执行保留的
Run接口套件：**70 passed，57项既有aiohttp NotAppKeyWarning，47.51秒**。
这是候选兼容性证据，不是安装完成或桌面构建通过的证明。

## 发布与运行状态

17:40左右（Asia/Shanghai）完成以下核验：

- 源码修复提交`80c772f0`已通过本地source remote快进部署镜像；动态导入模块确认
  实际入口加载镜像的`hqa/hermes_official_update.py`，SHA256与源码一致。
- 修复期间只临时卸载了`com.aiquant.hermes-official-update`，随后已重新加载。
  日历仍为每小时第5分钟，`RunAtLoad=false`，重载后`runs=0`；未手工触发安装。
- 实际wrapper执行`check`成功：正式目标`v2026.9.24`，个人/项目均待更新，
  现役Agent均`0.21.4`，桌面包`0.17.6`。这次没有宣称完成0.21.5安装。
- 两个现役API均`status=ok`；Platform `connected=true`、`chat_write_ready=true`；
  `dry_run=true`、`paper_trading=true`、`live_trading_enabled=false`、`kill_switch=true`。
- 没有停止或重启个人/项目Hermes及业务服务；用户两份Grok提示词WIP未纳入提交。

下一次自然日程的实际安装结果、桌面新版构建和长期无重复通知尚未观察；本轮证明的是
导致重复提醒的代码路径已修复并部署，而非把所有未来更新预先判定成功。
通知中心既有旧消息未清除，用户可手工清除；失败原日志与恢复点继续保留。

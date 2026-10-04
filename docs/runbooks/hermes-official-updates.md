# Hermes 日常更新

## 平时怎么用

继续打开 `/Applications/Hermes.app`，量化网页仍是 `http://127.0.0.1:3001/zh/hermes`。
个人桌面和量化网页使用独立的官方安装、数据目录、后台服务和单实例锁目录。
量化能力由外置插件与Platform提供，不再在Hermes内核里维护量化补丁。

**常规正式版更新不需要找AI助手手工合并。** 已安装的macOS日程每小时第5分钟检查一次正式发行版。
电脑需要开机并登录；桌面未退出或后台有任务时，对应安装单元会延期。
21:00–23:30北京时间不安装。不会为更新手工触发研究、行情采集或正式模拟周期。

## 想立即检查或更新

双击桌面的“更新 Hermes.command”。想立即安装时，先通过Hermes菜单退出桌面应用
（或按⌘Q；仅关闭窗口不一定退出进程），再双击快捷入口。

入口会用中文分别显示个人运行版、项目运行版、桌面安装包和最新正式发行标签。
忙碌延期不意味着失败，也不会强制中断正在进行的工作。

命令行等价入口：

```bash
~/.hermes/scripts/hqa-hermes-update.sh check
~/.hermes/scripts/hqa-hermes-update.sh apply
```

### 为什么桌面还可能显示“有182项更改”

官方桌面比较的是`main`开发分支提交数。正式版发布后，开发者仍在提交新代码，
这个数字会继续增长。它不等于正式版本安装失败，也不需要反复更新直到数字为零。
本机自动安装以官方正式发行标签为目标；用桌面快捷入口核对正式版状态。

截至2026-09-22验收：Agent为0.21.4，正式标签为`v2026.9.21`；
Electron桌面包自身编号为0.17.6，构建提交为`d337b736aa1e8ebecfab043842d13e4a2d2f48a3`。
两套版本编号不同是上游设计；不再只靠Agent版本号判断桌面包是否更新。

## 保留了什么

- 网页聊天、读取项目、写代码、运行命令、回测及读取结果的Agent能力。
- 原有聊天、个人设置和自定义技能。每个home的8个已用自定义技能放在
  `user-overrides/active-skills`，通过官方`skills.external_dirs`加载；官方技能同步已实测不会覆盖。
- 未启用的可选技能仍保留在`user-overrides/optional-skills`目录；两份旧开发规约保留在
  `user-overrides/vendor-development`，不把旧版整份开发参考文档自动塞入新运行时。
- 旧源码、旧app、配置和数据库恢复点。没有删除旧候选、真实账本或失败记录。

网页“从某条历史消息精确另开分支”的旧私有语义暂不支持；原会话查看、继续聊天正常。
官方原生Run状态与项目保存的活动记录有明确来源，不冒充旧版完整事件重放。

## 运行位置

| 单元 | 稳定入口 | 数据与服务 |
|---|---|---|
| 个人桌面/CLI | `~/.hermes/hermes-agent`指向独立官方安装 | `~/.hermes`；`ai.hermes.gateway`；`:8642` |
| 量化网页Agent | `~/.hermes-quant-native/hermes-agent`指向另一份官方安装 | `~/.hermes-quant-native`；`com.aiquant.hermes-native`；`:8652` |
| 模型登录代理 | 独立固定的官方0.21.3程序路径，不跟随以上链接暗中改变 | `:8645`；读取个人登录状态；项目经此访问Grok |
| 普通业务日程 | `com.aiquant.business.hqa-*`，12项 | `~/.local/state/hqa-business-schedules` |
| 更新日程 | `com.aiquant.hermes-official-update` | `~/.local/state/hermes-official` |

项目后台的`HERMES_GATEWAY_LOCK_DIR`是`~/.hermes-quant-native/gateway-locks`，
这是官方支持的独立锁目录配置；两套home不共写会话库，不使用`--force`抢占另一套服务。
原Hermes中的12个普通业务任务保持暂停，其执行者已经迁出；不要把暂停误当成业务停运。

## 出错时

同一发行版、同一步骤、同类失败只提醒一次，不再每小时重复弹窗。
网络故障按1、2、4小时逐步延长重试间隔，最长12小时；兼容性检查或安装阶段失败，
则暂停对同一版本的自动重试，直到更新器修复或发现新发行版。明确执行`apply`仍可主动重试。
`check`和`health`检查不发送系统失败通知；忙碌延期也不发失败通知。
通知中心已经留下的旧通知不会自动消失，可以手动清除；旧“没有自动解决源码冲突”是泛化文案，
不能据此判断真的发生了源码冲突。新版通知按实际失败阶段说明原因。

更新器先在独立目录准备源码、依赖及桌面包，检查固定发行标签、构建提交、签名完整性和API能力。
切换前保存必要的配置/SQLite恢复点；没有通过检查的安装不标成功。单元切换失败会尝试恢复其旧程序、
桌面包和对应状态快照；失败后的状态另存，不覆盖仍在刷新的OAuth登录信息。
这不是对外部服务、用户任意新文件和全部业务数据库的全量回滚承诺。

可查看：

- `~/.local/state/hermes-official/last-check.json`
- `~/.local/state/hermes-official/last-failure.json`（历史失败不会假装没有发生）
- `~/.local/state/hermes-official/failure-state.json`（失败去重、重试时间与对应日志路径）
- `~/.local/state/hermes-official/receipts/<时间>/build.log`与成功回执
- `~/.local/state/hermes-official/automatic-update.out.log`

上游若改变不兼容接口，更新可能保留旧版并提示需要处理；不承诺任意未来版本无条件自动兼容。
不要用强制Git重置、批量恢复旧定时任务或删除数据库来“清除保护”。

详细实施依据见[2026-09-22完成收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-22-hermes-native-completion.md)。
重复通知与新版检查路径修复见[2026-09-28修复收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-28-hermes-update-notification-repair.md)。

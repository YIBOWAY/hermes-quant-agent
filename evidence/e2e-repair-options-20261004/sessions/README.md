# Hermes会话与失败结果修复（公开派生收据）

原验收确有快速新建后发送写入旧会话的失败；等待新会话就绪的对照正常。修复深链反向覆盖，并在导航/写入资格核验结束前锁定发送。此处公开的截图与会话绑定文件来自明确隔离的fixture测试，不含真实聊天正文。

- [原竞态失败日志](red-session-switch.log)、[失败fixture截图](red-session-switch-artifacts/test-failed-1.png)
- [修后精确绑定检查](green-exact-binding.log)、[fixture绑定收据](green-session-switch-artifacts/exact-session-binding.json)、[修后fixture截图](green-session-switch-artifacts/new-session-submitted.png)
- [失败结果合同红灯](red-results.log)、[相关套件修后结果](green-hermes-suite.log)
- [原分支入口失败](red-fork.log)、[后端修后结果](green-backend.log)
- [隔离生命周期结果](green-lifecycle.log)、[本地源码身份](source-manifest.json)、[保存参数复审](root-ui-review.json)

合法不可用结果可携带失败依据；错误身份、损坏和过大载荷仍拒绝。官方模式不支持精确历史游标分支，入口和页脚明确这一边界。正式验证的实际消息、请求日志、Native映射和云端材料未公开，见[原件摘要索引](../../github-sync-20261004/public/local-originals-manifest.json)。

代码入口：[会话提交控制](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/frontend/components/hermes/ComposerSubmitController.tsx)、[深链绑定](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/frontend/components/hermes/sessions/HermesSessionDeepLinkBinder.tsx)。

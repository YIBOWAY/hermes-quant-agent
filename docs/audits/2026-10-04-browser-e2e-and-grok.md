# 2026-10-04浏览器E2E与Grok验收（公开派生版）

**最初验收未通过，记录9类问题；后续已完成对应本地修复和有范围的复验。** 本报告把两个阶段分开保留，不将147个原场景的失败结果覆盖为通过。

本轮实际使用浏览器和Computer Use，访问33个页面路由、记录147个操作场景，其中113个正式场景、34个隔离场景。正确拒绝、样例成功、外部源阻断和未执行分支分开记录，不能据此称所有功能所有分支都已通过。

这是为公开GitHub快照制作的独立版本。真实聊天正文、账户/PG快照、云桌面、私有附件和密钥没有随报告发布；保留的原件以opaqueID、SHA、大小索引。公开测试截图明确来自公开行情页面或隔离fixture。

## 初始发现与后续处理

| 问题 | 初始发现 | 后续处理与边界 | 公开依据 |
|---|---|---|---|
| E01 | 新对话快速发送写入旧会话 | 修复深链反向覆盖；切换及资格核验完成前禁止提交。隔离延迟路由测试和后续正式只读标记对照均通过。 | [修后证据](../../evidence/e2e-repair-options-20261004/sessions/green-exact-binding.log) |
| E02 | 旧配置失配导致整个配置列表500 | 历史目录逐项报告失配和缺坏原件；执行读取继续严格拒绝。正式列表及浏览器复验通过。 | [修后证据](../../evidence/e2e-repair-options-20261004/paper-forms/paper-api-final.xml) |
| E03 | 最低年化条件未实际筛选 | 用户选定条件参与筛选，合格、观察和排除原因分开；默认阈值未降低。 | [修后证据](../../evidence/e2e-repair-options-20261004/options/pytest-options.xml) |
| E04 | 切换因子残留上一策略源码 | 来源对象使用独立key，详情随条目身份重建；自动浏览器与正式复验通过。 | [修后证据](../../evidence/e2e-repair-options-20261004/frontend/collection-e2e.log) |
| E05 | 风险失败原件被详情合同拒收 | 合法失败记录仍可读且保持失败；错误身份、损坏和超大载荷继续拒绝。 | [修后证据](../../evidence/e2e-repair-options-20261004/sessions/green-hermes-suite.log) |
| E06 | 保存策略详情未恢复当次参数 | 从完整保存请求恢复表单；缺字段或元数据时只读；原参数及边界反例通过。 | [修后证据](../../evidence/e2e-repair-options-20261004/frontend/strategy-green.log) |
| E07 | 不支持的历史分支仍显示可操作 | 官方模式明确不可精确分支，入口和页脚同步说明；正常历史阅读和新空会话保留。 | [修后证据](../../evidence/e2e-repair-options-20261004/sessions/green-backend.log) |
| E08 | 账户到地图链接偶发不跳转 | 局部切换改用原生链接；隔离3次及正式2次Document导航通过。底层Next竞态唯一根因仍未证明，属于兼容修复。 | [修后证据](../../evidence/e2e-repair-options-20261004/paper-forms/frontend-green.txt) |
| E09 | 逆序日期被误报为数据源错误 | 前端指出日期关系，后端在数据访问和入队前返回422；正式浏览器无POST，隔离同步/异步反例通过。 | [修后证据](../../evidence/e2e-repair-options-20261004/paper-forms/paper-api-final.xml) |

最初的147个状态完整保留于[操作矩阵](../../evidence/e2e-browser-grok-20261004/CASE_MATRIX.md)和[结构化矩阵](../../evidence/e2e-browser-grok-20261004/case-matrix.json)；[修复映射](../../evidence/github-sync-20261004/public/repair-map.json)列出后续证据和当前源码入口。地图改为原生链接后复验通过，但底层Next竞态唯一原因仍未确定，不把兼容改动说成已证明根因。

## 已验证的主要流程与限制

- Hermes实际只读问答、刷新恢复、结果过滤、停止终态、新会话隔离已按各自版本记录；真实消息只保留本地。精确历史游标分支仍不支持，界面已说明。
- 隔离环境实跑sample回测、因子、两参数八fold实验、月频复现、预测市场合成采集与回放。样例结果只证明流程，不证明真实收益或alpha。
- 隔离file账户完成买入、限价挂单、再检查、撤单、卖出和超卖拒绝；采用原件SHA可核的离线历史收盘副本，不接触正式账户、数据库或真实OpenD。只信号仓零配资，未手工触发正式周期。
- 卖方期权同一1042条冻结输入修复后为980基础质量失败、62个人条件或状态不符、0合格。原20条推荐快照因跨Python浮点问题恢复可读，没有重写旧generation或IV历史。
- 公司资料、市场、日报、新闻及只读期权工具有实际操作记录；权限、报价新鲜度和真实来源超时仍按原结果保留。初始报告下载仅证明HTTP字节可取，浏览器下载终态未确认。

## Grok与正式状态的公开摘要

初始Computer Use已下载并核对云端原件；后续授权发送后，新回传55个job的完整item、policy与内容摘要和本地一致。公开的是[对账摘要](../../evidence/e2e-repair-options-20261004/grok/verified-reconciliation.json)，不是原始聊天或云文件。这不证明Grok验收了全部新UI，也不构成alpha证据。

正式账户前后完整签名一致，book/policy/recipe保持；公开[相等结果](../../evidence/e2e-repair-options-20261004/deployment/account-comparison.json)和[文件摘要](../../evidence/e2e-repair-options-20261004/deployment/final-protected-state.json)。初始打开因子体检页确实由GET计算追加一条已标记skipped的探索观察：trial90变91，原90行不变、本族仍89。后续修复期间维持91，未新增研究配资或正式模拟周期。

## 身份、测试与证据范围

初始本地Platform身份`ef022b724b25dabf6719b5dccc7da9c802bbc488`；最终本地修复身份`67b526e16ca418ec012ad4029a00fed413c794a9`。这些仅为本地provenance，公开快照不承诺保留其提交历史。代码链接指[Platform main](https://github.com/YIBOWAY/ai-quant-platform/tree/main)和[HQA main](https://github.com/YIBOWAY/hermes-quant-agent/tree/main)。

前端全量889项通过；受影响后端、原始红灯、独立审核及隔离浏览器结果分别保存，相关组有重叠，不相加。一次文字发布bootstrap失败与原样重试成功均保留为公开派生收据。没有把初始失败、未知或权限不足改写为全绿。

[公开总索引](../../evidence/github-sync-20261004/public/README.md)列出本次实际发布文件、原件与公开副本SHA、脱敏规则及未发布材料边界。Phase2–5整体仍PARTIAL；独立未见留出、后续自然日程、成熟标签和完整期权策略核算不在这次功能修复完成证明内。

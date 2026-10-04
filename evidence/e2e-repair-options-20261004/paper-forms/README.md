# 配置目录、日期和导航修复（公开派生收据）

历史策略配置目录改为逐项返回兼容性与缺失/损坏状态，旧版本不可作为执行候选，执行读取继续严格。完整真实配置和账户留在本地，不为消除500改旧签名。

逆序日期在前端说明起止关系，后端在数据访问或入队前拒绝。账户到持仓地图改为原生链接；隔离3次和正式2次Document导航复验通过，唯一底层Next竞态原因仍未证明。

- [原后端红灯](backend-red.txt)、[后端修后结果](backend-green.txt)
- [原前端红灯](frontend-red.txt)、[前端修后结果](frontend-green.txt)
- [最终API回归JUnit](paper-api-final.xml)
- [既有静态检查问题对照](backtest-existing-lint-comparison.json)

受影响5文件122项与最终catalog+paper API53项存在重叠，不能相加。隔离账户的订单样例不构成正式模拟自然成交。

真实浏览器原图、配置副本、完整账本在[本地原件索引](../../github-sync-20261004/public/local-originals-manifest.json)中只公开摘要；未发布原件不应被理解为可下载附件。

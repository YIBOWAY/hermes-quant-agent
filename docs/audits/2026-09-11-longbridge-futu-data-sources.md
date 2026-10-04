# Longbridge CLI 与 Futu 数据源对比

核查时间：2026-09-11 17:49–17:53 Asia/Shanghai。
范围：当前机器、当前授权下的真实只读请求，辅以两家官方文档；不是全市场完整性认证。
没有改默认配置、重跑研究、写策略账户、申请行情订阅或重新授权。

## 结论

当前平台历史回测、模拟执行和期权扫描仍应默认 Futu。Longbridge 可作为新增的交互查询、
财务分表和交叉核验来源；日期范围历史和美股期权报价权限问题未解决前，不作为完整替代或
自动故障切换源。CLI/Skills可用与Platform已接入是两件事。

## 当前状态

- Longbridge CLI实测0.28.5，13个Longbridge Skill文件存在；没有读取token文件或查询券商资金。
- Futu Python SDK实测10.7.6708，OpenD可连接。
- Futu历史额度返回used=163、remain=837，取值顺序按实际SDK实现核对。
- Platform provider_factory当前只支持sample/futu/tiingo，没有Longbridge provider；期权配置仅futu/sample。
- 本轮只记录比较结果，不声称已经完成平台Longbridge适配或默认源切换。

## 真实请求

| 维度 | Longbridge | Futu |
|---|---|---|
| NVDA、DELL、ASHR最新常规报价 | 三者成功，分别218.360、506.620、33.620 | 三者成功，常规价格一致 |
| 扩展时段 | quote单独返回盘前/盘后/夜盘；不能把常规last当盘前最新价 | 本次只核对常规快照，不据此判无扩展时段能力 |
| NVDA最近10根前复权日线 | 成功 | 日期范围日线成功 |
| NVDA 9/1–9/10日期范围日线 | exit1、301607、history candlestick symbol count out of limit, requested:0/limit:0 | 7个交易日齐全、无下一页 |
| NVDA季度利润表 | IS成功，返回5期 | 成功，num2返回2期并有next_key |
| NVDA季度资产负债表 | BS成功，5期、最新50个层级字段 | 成功，num2返回2期 |
| NVDA季度现金流表 | CF成功，5期、最新35个层级字段 | 本轮未请求，官方接口支持statement_type=3 |
| NVDA financial-statement --kind ALL | exit0但list为空 | 本轮不做跨接口全表合并 |
| DELL期权到期日/2026-09-18行权价列表 | 成功，168个行权价行 | 本轮选定同一合约核验快照 |
| DELL260918P492500合约报价 | exit1、301604、no quote access，明确要求OPRA OpenAPI权限 | 成功，含IV/Delta/Gamma/Theta/Vega；OI=0是返回值，不证明流动性良好 |
| ASHR P/E、P/B | calc-index均返回“-” | 快照均缺失 |

Longbridge的历史0/0限制仅确认当前CLI请求行为，不能据此断言其全部账户、全部入口均无历史数据。
官方文档明确OpenAPI和App/Web权限分离；授权码兑换成功不能代替逐能力验收。

## 口径问题

1. 两家前复权价格不逐位相等。NVDA 9/1 close：Longbridge217.201，Futu217.19696318；
   成交量均109756184。微小差异不直接判一方错误；应核复权因子、锚点与精度，不能混拼历史序列。
2. 长桥本次季度利润表的total_rev `yoy`字段为0.1789622，恰等于96221/81615−1，
   即Q2对Q1的环比；同财年季度同比按96221/46743−1约为1.0585114，与Futu同比105.8511%一致。
   因此该响应不能仅按字段名当同比；问题可能在CLI映射或接口口径，本轮没有修改客户端。
3. 财年不同于自然年；两者都返回FY2027Q2，不因此认定是未来财报。
4. Futu该期date_time_str为2026-07-25，Longbridge fp_end为2026-07-26、rpt_date为2026-08-26。
   需要进一步核对日期时区和发行人原始披露，不能将财报期末当公开日。
5. 有季度财报和报告日期，不等于完整PIT：仍未证明修订版本、精确首次可见时间和历史成分名单齐全。
6. exit0+空list必须按数据不可用处理；不要把“ALL空”推广成“利润表不可用”。

## 后续接入建议

- 区分交互查询首选源、回测源、模拟估值/成交源、期权源，不用一个全局开关代替能力路由。
- 每条能力记录来源、接口、标的、时段、复权、字段单位、实际日期、抓取时间、权限及空值原因。
- 研究任务冻结来源和原始快照；切源产生新评价版本，旧结果保持。禁止静默sample或另一家数据补洞。
- 财报按IS/BS/CF分表读取；按原始数值自行计算同比/环比，保留rpt_date与财年，逐步接入基本面研究。
- Longbridge历史0/0和OPRA权限先核验当前OpenAPI会话/权限，不直接购买、不擅自重新登录。
- 若后续长桥历史与期权权限齐全，再对完整股票池、长区间、公司行动及多次自然请求做影子比较。

## 复现命令及来源

```bash
longbridge --version
longbridge quote NVDA.US DELL.US ASHR.US --format json
longbridge kline NVDA.US --period day --count 10 --adjust forward --format json
longbridge kline history NVDA.US --start 2026-09-01 --end 2026-09-10 --adjust forward --format json
longbridge financial-statement NVDA.US --kind IS --report qf --format json
longbridge financial-statement NVDA.US --kind BS --report qf --format json
longbridge financial-statement NVDA.US --kind CF --report qf --format json
longbridge option chain DELL.US --date 2026-09-18 --format json
longbridge option quote DELL260918P492500.US --format json
longbridge calc-index ASHR.US --fields pe,pb --format json
```

- [Longbridge历史K线与权限](https://open.longbridge.cn/zh-CN/docs/quote/pull/history-candlestick)
- [Longbridge最近K线上限](https://open.longbridge.com/docs/quote/pull/candlestick)
- [Futu历史K线](https://openapi.futunn.com/futu-api-doc/en/quote/request-history-kline.html)
- [Futu权限和配额](https://openapi.futunn.com/futu-api-doc/en/intro/authority.html)
- [Futu财报接口](https://openapi.futunn.com/futu-api-doc/en/quote/get-financials-statements.html)

注意安装的Skill是操作提示，不是行情权限或完整性证明；限频/额度等可变规则优先核对当前接口和官方文档。

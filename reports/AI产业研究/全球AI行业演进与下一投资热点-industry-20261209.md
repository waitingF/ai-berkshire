# 全球 AI 行业演进与下一投资热点研究报告

**数据截止 2026 年 12 月 9 日（北京时间）**。跨市场估值取当地 12 月 8 日正常交易收盘。财务和经营信息按披露期标注。本文的热点排序依据盈利预期上修的可能性。

**未来 6–18 个月，我首选高密度数据中心供配电，尤其是变压器、中压开关和机房配电。** 大客户买了芯片以后，还要把机柜按期通上电，才能交付客户并开始收费。光互联仍有强订单弹性。未来 2–4 年，我更看好能在生产流程里执行、回写和按结果收费的企业应用。前者的证据是设备订单和回款，后者的证据是客户续约、增购和可核算的工作成果。

## 一、当前处在什么位置

资本开支、云收入、终端付费和股东回报正在以不同速度变化。

| 产业信号 | 最新可核验事实 | 对行业的含义 |
|---|---|---|
| 云服务已有规模化需求 | 2026 年 9 月季度，AWS 净销售额同比 +39.3%，Azure 收入 +48%，Google Cloud 收入 +103%，阿里 AI 云和计算服务外部收入 +64%。Google Cloud 包含 TPU 系统销售，阿里外部口径也包含计算设备，以上各有非 AI 业务。[Amazon 10-Q][amz] · [Microsoft 财报][msft] · [Alphabet 业绩][goog] · [阿里 6-K][baba] | 云是已规模化的变现渠道。分部数字无法直接推算 AI 单独毛利和回报。 |
| 算力扩张仍在进行 | 英伟达 FY27Q3 未审计数据中心收入为 1,076.1 亿美元，同比约 +110%。截至取证时，正式季报仍待提交，延期通知披露财报内控存在重大缺陷。IEA 预计全球最大一批数据中心运营商 2026 年资本开支超过 7,000 亿美元，大部分用于开发新数据中心。[英伟达 8-K][nvda] · [延期通知][nt] · [IEA][iea] | 芯片和机房仍有增量。运营商资本开支包含其他业务，延期交付和融资条件会改变订单兑现时间。 |
| 增收和现金回收有时间差 | 亚马逊截至三季度末过去 12 个月的集团自由现金流为 -423.57 亿美元。Anthropic 最终招股书列 2026Q3 收入 169.56 亿美元，GAAP 营业亏损 5.67 亿美元，调整后营业利润 24.63 亿美元。季度 GAAP 费用含大额非现金捐赠及股权激励。[亚马逊财报][amzir] · [Anthropic 最终招股书][ant] | 亚马逊口径为集团，无法仅归因于 AWS。模型服务能创造收入，定价、研发费用、算力合同和摊薄决定盈利质量。 |
| 任务能力和商业普及仍有距离 | OECD 12 月报告观察到质量调整后的任务成本下降。Ramp 的企业样本中，截至 11 月 27 日一周比 10 月 30 日当周 Token 量 +8.1%，支出 -10.6%。METR 的时间跨度评测见到软件及研发任务能力继续提高，结果来自特定任务集。[OECD][oecd] · [Ramp 支出样本][ramp] · [METR][metr] | 单位成本下降有利于普及。Token 量、厂商收入和算力用电可以出现不同方向。 |

一个简单的需求约束。若可比 Token 的实收单价下降 30%，计费量至少增加约 42.9%，名义收入才持平。算力另算，取决于每项任务调用次数、推理深度以及缓存、量化、小模型路由和芯片效率。Agent 造成的多轮调用与工程节省会同时发生。长期应追踪每个合格任务的总成本，计入重试、工具调用、人工复核和错误损失。

## 二、利润可能怎样沿产业链变化

```text
能源与并网 → 供配电 / 散热 → 芯片 / 存储 / 封装 / 互联 → 云与推理
                                                             ↓
客户付款 ← 软件工作流 / 消费入口 / 物理执行 ← 模型 / 代理运行与治理
```

| 环节 | 2027 年基准判断 | 2028–2030 年的竞争变量 | 全球代表性研究样本 |
|---|---|---|---|
| 供电与机房 | 设备订单进入交付期，客户买有确定投运日的容量 | 标准化、可中断并网和就近发电可能缩短交期。设备商的安装、调试、维保和备件保留价值 | Eaton、Vertiv、Schneider Electric、Siemens Energy、GE Vernova、nVent、金盘科技、思源电气、台达电 |
| 芯片、存储与互联 | 前沿训练继续消耗通用加速器。稳定、高量推理任务更容易迁往云自研芯片，HBM、先进封装、高速连接仍有需求 | 竞争围绕每瓦可交付任务量。自研芯片占比与网络拓扑改变芯片、光学和封装的价值分配 | NVIDIA、Broadcom、AMD、台积电、SK 海力士、三星、Lumentum、Coherent、中际旭创、新易盛 |
| 云与模型 | 前沿训练仍需大额投入，成熟任务可调用更多模型或自行部署。云赚托管、算力租用与平台增值费 | 独立模型平台能否保住溢价，取决于持续领先、分发与客户切换成本。云厂商要证明机房利用率和增量资本回报 | Alphabet、Microsoft、Amazon、阿里、腾讯、百度、字节、Anthropic、OpenAI、DeepSeek、智谱、MiniMax |
| 软件入口与企业代理 | 编程、客服、IT 运维和内容生产率先放量。采购转向可控权限、可验收任务和常态运营 | 应用原厂、模型平台和云厂商争入口、记录和计费权。身份、权限、审计存在独立利润池的可能，需验证是否被平台打包 | Salesforce、ServiceNow、Microsoft、Intuit、Adobe、Okta、金山办公、科大讯飞 |
| 端侧与物理 AI | 手机和 PC 优先用混合端云架构，视觉、柔性自动化、仓储和限定地理范围内的自动驾驶先积累付费部署 | 端侧取决于隐私、时延和换机弹性。机器人取决于任务完成率、有效运行小时、维护和回收期 | Apple、Qualcomm、联发科、Keyence、FANUC、汇川技术、Waymo、Apollo Go |

促进需求的力量来自两端。Broadcom FY26Q3 披露定制加速器与网络需求共同驱动 AI 半导体业务。12 月 AWS 与 OpenAI 公布扩大合作，显示客户正在经由已有云渠道采购多家模型。国内的 DeepSeek 开放权重和阿里云一体化路径，分别推动部署方式和供给竞争。中国公司的商业化还会受本地需求、部署要求和硬件可得性影响。预计前沿研发规模继续集中，常规能力和交付方式继续扩散。[Broadcom 8-K][avgo] · [AWS 与 OpenAI][openaws] · [DeepSeek 官方发布][ds] · [阿里 6-K][baba]

## 三、第一热点是把电送到高密度机柜

买方通常是数据中心客户、工程承包商或公用事业。项目要先锁定可用电力和并网条件，再经过变压器、中压开关、机房配电、UPS 或其他备电、母线与机架电源，配套相应冷却。任何一步延期均可拖慢整座机房开始收费。对设备商而言，溢价来自按期交货、成套品认证、现场调试和长期维护。扩产后溢价能保留多少，取决于认证、客户替换成本和服务占比。

- **订单已进入财报。** Vertiv 2026Q3 收入 43.13 亿美元，约 +61%，有机订单同比超过 +100%，为集团口径。Eaton 同期电气板块在手订单同比 +46%，其电气数据中心业务的滚动年度订单超过翻番。两家独立企业同时增长，比单个供应商的需求表述更有分量。仍需跟踪客户重合、合同可取消性以及实际回款。[Vertiv 10-Q][vrtq] · [Vertiv 业绩][vrt] · [Eaton 业绩与演示][etnslides]
- **设备内部仍有可研究的缺口。** GE Vernova 扩建美国变压器工厂，并计划收购变压器套管等高压器件供应商 Trench。管理层提到客户已开始指定套管。Google、Microsoft 和 NVIDIA 在 OCP 联合推动直流供电，800 VDC 增加直流配电、保护与验证需求。标准、产品发布、客户认证和批量采购是不同阶段，存量机房也可以混合改造。[GE Vernova 扩产][gevplant] · [GE Vernova 管理层访谈][gev] · [OCP 联合说明][ocp]
- **中国已有可核验的收入与交付。** 金盘科技 2026 年前三季度数据中心收入 23.98 亿元、同比 +146.24%，新签订单 56.78 亿元。同期集团经营现金流仅 0.91 亿元，低于购建长期资产付款，数据中心分部毛利未独立披露。国家能源局同时披露各地绿电直连项目审批进展。中国关注投运上架、海外认证与回款，美国关注并网交期、已投运兆瓦数和客户融资。[金盘订单公告][jinorders] · [金盘三季报][jinq] · [国家能源局][nea]
- **项目筛选会产生反向冲击。** IEA 指出并网队列包含重复和投机申请，已启动的项目也会分期爬坡。Exelon 向 FERC 提交的材料援引外部顾问压力情景，其中 PJM 区域数据中心负荷低于原基线。设备供给也在响应，日立能源 11 月启用德国变压器扩建产能。统计上应依次关注有约束的客户合同、具备电力的工地、调试通过的设备和已回收现金。[IEA][iea] · [Exelon 申诉附件][pjm] · [日立能源][hitachi]

**光互联排第二。** 训练和部分分布式推理需要更高带宽，先进封装也继续向更大面积、更多芯粒迭代。高速可插拔模块、持续波激光器、光路交换（OCS）、近封装光学（NPO）和共封装光学（CPO）的受益公司会有分化。Lumentum 披露大型 NPO/CPO 赢单，采购承诺超过 50 亿美元，季度增长则主要由泵浦激光器和 OCS 驱动。中际旭创前三季度高速产品推动营收增长，经营现金仍低于现金资本开支。价值归属取决于量产良率、客户议价和回款。HBM4 同时看到 SK 海力士和三星推进商业出货，单厂高利润率也面临供给释放。[Lumentum 财报][lite] · [中际旭创三季报][zj] · [台积电法说会][tsm] · [SK 海力士][sk] · [三星][sam]

**液冷排在供配电之后。** 冷却需求随功率密度上升，优先研究拥有冷却液分配单元（CDU）、控制器和机房集成能力的厂商，通用冷板要看认证和竞争。英维克前三季度归母净利润同比 -7.62%，经营现金低于现金资本开支，说明液冷渗透率与供应商利润兑现速度可以不同。[英维克三季报][env]

## 四、中期主线是可以交付结果的企业代理

编程、客服、核保、对账和 IT 流程的共同特征是任务边界明确，结果可检查，失败时有人接手。企业愿意把钱付给能在授权范围内读写记录、执行规则和追踪结果的产品。12 月的 ChatGPTforce 已允许客户沿用 Salesforce 权限在 ChatGPT 中操作 Salesforce 记录。这个案例同时验证应用商的记录和规则有价值，以及模型厂商有机会控制用户入口。价格按席位、使用量或结果收取都可行，重要的是在同一批客户看付费留存、净新增支出和扣除审核后的单任务贡献利润。[Salesforce 发布][chatgptforce] · [OpenAI 发布][chatgptforceo] · [12 月应用研究](../AI应用/AI应用领域产业链投资研究报告-20261206.md)

当前付费仍偏向少数成熟任务。百度 2026Q3 口径下，AI 云基础设施收入同比 +94%，AI 应用收入同比持平。一项淘宝客服随机试验发现，代理缩短了沟通时间，部分客户评价却下滑，人工接手的时点影响结果。对“每工单收费”的产品，客户有理由同时检查人工复核、重新打开和客诉情况。身份与权限治理也是观察方向，Okta 已上线代理单点登录相关功能，仍要看客户是否愿意为跨平台治理单独付费。[百度财报][baidu] · [淘宝客服研究][taobao] · [Okta 产品更新][okta]

IFR 的 2026 年报告显示，2025 年全球工厂新增工业机器人超过 60 万台，成熟自动化已有规模。通用人形机器人仍要用付费部署、使用率、维护成本和客户追加订单验证。Apple 将新 Siri 的功能放在端侧与私有云共同执行。端侧 AI 更可能先成为产品体验的一部分，是否带来换机周期加速还要看客户行为。[IFR][ifr] · [Apple][apple]

## 五、股价里已经包含多少增长

下表为同日不复权收盘。美股为美元，A 股为人民币。美国三家使用 2026 财年公司指引中点，调整项因公司而异。A 股使用历史盈利，分母包含不同的资本开支与现金转化特征。

| 公司 | 收盘 | 估值 | 关键分歧与来源 |
|---|---:|---:|---|
| Vertiv（VRT） | 178.85 | 调整后 PE 25.01 倍，GAAP 28.43 倍 | 电力和冷却整包提供交付与服务优势。主要风险在客户集中、积压转收入及供应商扩产。[指引][vrt] · [Stock Analysis][vrtp] · [YCharts][vrty] |
| Eaton（ETN） | 329.02 | 调整后 PE 23.93 倍，GAAP 31.52 倍 | 配电认证、安装渠道和多终端需求提高韧性。收购及无形资产摊销构成口径差异，关注现金回收。[指引][etn] · [Stock Analysis][etnp] · [YCharts][etny] |
| nVent（NVT） | 109.35 | 调整后 PE 20.34 倍，GAAP 24.01 倍 | 电气连接、机柜和成套设备有增长弹性，Maverick 收购后的整合、利息和现金转换决定表面折价的含义。[指引][nvt] · [Stock Analysis][nvtp] · [ChartExchange][nvtx] |
| 金盘科技（688676） | 48.70 | 近四季归母 PE 31.19 倍，PS 2.73 倍 | 以最近已核实的三季末股本估算，实际定价还受后续转债转换影响。数据中心业务放量，经营现金还需跟上。[三季报][jinq] · [年报][jink] · [老财富][jinp] · [证券之星][jinp2] |
| 中际旭创（300308） | 417.00 | 近四季归母 PE 18.87 倍，A 价等值 | 以更新后全体股本乘 A 股价折算，衡量 A 股每股定价。H 股实际市价及股本结构使其有别于两地交易市值加总。核心分歧是现金回报和新光学架构价值归属。[11 月研究](../中际旭创/中际旭创-research-20261125.md) · [股本公告][zjshares] · [证券之星][zjp] · [准上市][zjp2] |
| 英维克（002837） | 36.18 | 近四季归母 PE 94.19 倍 | 盈利和现金流须追上估值。[12 月决策研究](../英维克/英维克-decision-20261205.md) · [老财富][envp] · [准上市][envp2] |

把美国三家放在相同退出倍数下比较。假设持有三年，要求年化价格回报 10%，忽略分红，以各公司 2026 财年调整后 EPS 指引中点为起点。计算式为 `(当前 PE / 退出 PE)^(1/3) × (1 + 目标回报率) − 1`。以下是需要实现的 EPS 复合增速，供检查估值对假设的敏感性。

| 公司 | 退出 PE 18 倍 | 退出 PE 22 倍 | 退出 PE 26 倍 |
|---|---:|---:|---:|
| Vertiv | 22.75% | 14.81% | 8.59% |
| Eaton | 20.95% | 13.12% | 7.00% |
| nVent | 14.58% | 7.17% | 1.36% |

同样按 22 倍退出，nVent 的盈利要求最低，值得先验证并购后每股现金增量。Eaton 适合做经营质量与订单的参照，Vertiv 适合看高密度机房交付。A 股先看金盘科技的数据中心订单与回款，再用思源电气比较电网和海外配电的业务结构。中际旭创的估值对现金转化敏感，英维克的估值对盈利增速敏感。各样本覆盖上下游的主要分歧，个股定价仍需完整估值和两地股本复核。

## 六、三种路径和判断何时改变

| 行业情景 | 发生条件 | 对热点顺序的影响 |
|---|---|---|
| 基准 | 云厂商继续扩产并分批投运，代理订单集中在编程、客服、IT 与有明确结果的垂直流程 | 供配电先确认订单兑现，高速互联随后交付，企业软件按实际变现分化。 |
| 应用更早放量 | 非编程场景出现跨客户可复现的净节省，付费扩张覆盖推理和人工审核，且客户愿意为写入与治理付费 | 提前上调企业工作流与代理治理。互联和电力需求仍可能受效率改善抵消一部分。 |
| 建设延后 | 云资本开支和高置信订单下修，接电延误、客户融资受阻，设备交期与售价同步回落 | 降低供配电和光互联的盈利斜率，优先看现有客户的续约、服务现金流和资产负债表。 |

三个可直接观察的信号是**已投运的带电容量、设备订单兑现为经营现金的速度、代理在同一批客户中的付费续约与单任务贡献**。若前两项同时走弱，供配电的短期领先判断应撤回。若带电容量持续增长但设备利润下降，重点改看供给扩产和议价。若工作流付费增长覆盖推理和审核成本，中期应用主线取得更强证据。

七月研究已经识别了并网和电气瓶颈。此次从订单出发，进一步核对入账收入、实际交付和回款，并以盈利修正作为热点排序依据。[七月算力链瓶颈](AI算力链瓶颈-industry-20260716.md) · [七月轮动筛选](AI资金轮动承接-funnel-20260716.md)

基模能力扩散后，利润如何在模型入口和记录系统之间分配，取决于谁控制工作结果和账单。物理 AI 仍以真实部署、运行成本和复购为核心证据。[基模终局研究](中美基模公司终局与MiniMax差异化研究报告-20260906.md) · [十二月应用研究](../AI应用/AI应用领域产业链投资研究报告-20261206.md) · [物理 AI 筛选](../物理AI-funnel-20260731.md)

**置信度。** 已披露的经营事实较高，未来利润池顺序中等，证券相对收益与轮动时点较低。行业排序基于可核验的供给约束与付费行为，市场资金流向及全球估值分位仍缺统一横截面。本文用于研究交流。

**数据复核。** 财务与报价按各自口径交叉核对，估值和情景用仓库计算工具及 Decimal 独立复算。数据抽检核验 44 项，全部通过，其中行情使用双渠道，发行人指标有独立发布渠道时进行比对。Anthropic 季度明细和 Ramp 样本口径分别依赖最终招股书和数据发布方。

[amz]: https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
[amzir]: https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
[msft]: https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast
[goog]: https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm
[baba]: https://www.sec.gov/Archives/edgar/data/1577552/000110465926130115/tm2630263d1_ex99-1.htm
[nvda]: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm
[nt]: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm
[iea]: https://www.iea.org/reports/powering-artificial-intelligence/executive-summary
[ant]: https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
[oecd]: https://www.oecd.org/en/publications/oecd-economic-outlook-volume-2026-issue-2_7d1b78b8-en/full-report/adopting-artificial-intelligence-from-technological-promise-to-economic-gains_0eaa0e7c.html
[ramp]: https://ramp.com/data/ai-index?detail=maker&metric=token-volume&mode=volume
[metr]: https://metr.org/blog/2026-11-20-q4-2026-capability-update/
[avgo]: https://www.sec.gov/Archives/edgar/data/1730168/000173016826000076/avgo-08022026x8kxex99.htm
[openaws]: https://openai.com/index/openai-aws-reinvent-2026/
[ds]: https://deepseek.com/en/news/v4-preview/
[vrtq]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026067893/vrt-20260930.htm
[vrt]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm
[etnslides]: https://www.eaton.com/content/dam/eaton/company/investor-relations/quarterly-earnings/filings/2026/q3/q3-2026-analyst-presentation.pdf#page=3
[etn]: https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm
[gevplant]: https://www.gevernova.com/news/press-releases/ge-vernova-invest-345-million-shreveport-facility-expansion-meet-growing-grid
[gev]: https://www.gevernova.com/sites/default/files/goldman-sachs-industrials-and-materials-conference-2026-ge-vernova-transcript.pdf#page=6
[ocp]: https://www.opencompute.org/news/powering-the-next-era-of-ai-how-google-microsoft-and-nvidia-are-standardizing-and-accelerating-the-industry-transition-to-lvdc/
[jinorders]: https://static.cninfo.com.cn/finalpage/2026-10-31/1225650233.PDF#page=1
[jinq]: https://static.cninfo.com.cn/finalpage/2026-10-14/1225603297.PDF
[jink]: https://static.cninfo.com.cn/finalpage/2026-03-21/1225021733.PDF
[jinp]: https://www.laocaifu.com/stock/688676/lishi/
[jinp2]: https://stock.stockstar.com/RB2026120900007365.shtml
[nea]: https://www.nea.gov.cn/20261030/417c3369620343cc9584ce66621619ed/c.html
[pjm]: https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261103-el27-11-000.pdf#page=73
[hitachi]: https://www.hitachienergy.com/news-and-events/press-releases/2026/11/hitachi-energy-inaugurates-its-expanded-transformer-factory-in-bad-honnef-germany
[lite]: https://investor.lumentum.com/financial-news-releases/news-details/2026/Lumentum-Announces-First-Quarter-of-Fiscal-Year-2027-Financial-Results/default.aspx
[zj]: https://static.cninfo.com.cn/finalpage/2026-10-30/1225643953.PDF
[tsm]: https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf
[sk]: https://news.skhynix.com/en/q3-2026-business-results/
[sam]: https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[env]: https://disc.static.szse.cn/disc/disk03/finalpage/2026-10-27/bbdbb80c-c05d-44e7-9652-74e70b258a6c.PDF
[chatgptforce]: https://www.salesforce.com/news/press-releases/2026/12/02/chatgptforce-announcement/
[chatgptforceo]: https://openai.com/index/expanding-our-salesforce-partnership/
[baidu]: https://ir.baidu.com/news-releases/news-release-details/baidu-announces-third-quarter-2026-results
[taobao]: https://arxiv.org/abs/2605.14830
[okta]: https://support.okta.com/help/s/article/what-s-new-in-okta-for-ai-agents?language=en_US
[ifr]: https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally
[apple]: https://www.apple.com/newsroom/2026/09/siri-ai-a-profoundly-more-capable-and-personal-assistant-is-here/
[vrtp]: https://stockanalysis.com/stocks/vrt/history/
[vrty]: https://ycharts.com/companies/VRT/price
[etnp]: https://stockanalysis.com/stocks/etn/history/
[etny]: https://ycharts.com/companies/ETN/price
[nvt]: https://www.sec.gov/Archives/edgar/data/1720635/000162828026068391/q32026nvtpressrelease.htm
[nvtp]: https://stockanalysis.com/stocks/nvt/history/
[nvtx]: https://chartexchange.com/symbol/nyse-nvt/historical/
[zjshares]: https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1207/2026120701567_c.pdf#page=2
[zjp]: https://stock.stockstar.com/RB2026120800030048.shtml
[zjp2]: https://www.zhunshangshi.com/hq/detail.php?ts_code=300308.SZ
[envp]: https://www.laocaifu.com/stock/002837/lishi/
[envp2]: https://www.zhunshangshi.com/hq/detail.php?ts_code=002837.SZ

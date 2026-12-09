# 维谛技术（NYSE: VRT）研究报告

**数据截止 2026 年 12 月 9 日，北京时间。** 主标的为 Vertiv Holdings Co 在纽交所交易的 A 类普通股，美元计价。四家公司均采用各上市地 12 月 8 日常规盘不复权收盘。VRT 当日收于 **178.85 美元**，按 10 月 26 日最后核实的披露股数计市值约 **688.68 亿美元**，近四季 GAAP 稀释 PE **33.43 倍**，FY26 调整后 EPS 指引中点 PE **25.01 倍**。研究取证时 12 月 9 日美股常规盘仍在进行。[VRT 10-Q][vrtq] · [Stock Analysis 行情][vp] · [Yahoo 行情][vy]

**一体化交付最可能留下的利润来自共同验收、故障责任和维保。** VRT 在机柜通电前可以同时卖配电、热管理和预制系统，投运后可继续收取维修和备件收入。项目总投资中有多大份额由 VRT 留作现金利润，现有披露只能用服务毛利、订单转化和营运资金间接判断。

### 研究偏见与已有研究

**信息丰富度 A。** 年报、季报和工程文件充足，数据中心终端敞口、设备系统接单与最终用户回款的可见度依次降低。AI 研究局限主要在披露粒度。集团营收不能直接回推 AI 专属营收，订单表述无法替代安装验收，预付款也会提前推高经营现金。本报告按这些边界评估估值。

这是仓库首次在 VRT 公司目录做完整覆盖。已有基线是 [六月 AI 基建设备研究](../AI产业研究/AI五层蛋糕第三层-基础设施层深度研究-20260605.md)、[七月瓶颈研究](../AI产业研究/AI算力链瓶颈-industry-20260716.md)、[十一月 nVent 对比](../nVent/nVent-research-20261107.md) 和 [十二月 AI 行业专题](../AI产业研究/全球AI行业演进与下一投资热点-industry-20261209.md)。旧报告原样保留。

| 旧判断 | 本次复核 | 对判断的影响 |
|---|---|---|
| 六月认为 VRT 提供端到端配套，估值约 80 倍。七月认为瓶颈仍紧，但定价偏高 | 维持交付优势，更新估值。六月倍数的历史分母缺乏同口径复算，十二月可比口径为实际 TTM 33.43 倍与 FY26 调整后指引 25.01 倍 | 较早报告的高倍数只保留作历史背景，当前需要重算增长与利润率 |
| 十二月专题认为 Q3 有机订单增速和中压交付瓶颈值得跟进 | 强化需求证据，削弱订单可见度。公司重申 Q3 有机订单超过翻倍，同时表示将停报订单。Q2 的部分交付跨季到 Q3 | 同时追踪收入确认和预收释放来检验兑现 |
| 专题列出 VRT 28.43 倍 GAAP、25.01 倍调整后 | 前一数字为 FY26 GAAP 指引中点估值。实际 TTM 稀释 EPS 为 5.35 美元。25.01 倍调整后口径复算一致 | 同业表统一列 TTM GAAP 和调整后公司指引 PE |
| 开放 800 VDC 架构带来增量 | 强化为具名设计导入，批量交付和现金仍待验证。常规 AC 设备和冷却资质有各自的商业证据 | 800 VDC 的订单与利润率未单独加进基准模型 |

最新定期报告为 10 月 28 日发布及提交、期末为 9 月 30 日的三季报。复查了 EDGAR 发行人提交表、公司 IR 及产品公告、NVIDIA 与 Visionbay 新闻。12 月 8 日 VRT 公告披露 12 月 7 日 UAE 第二工厂启用。截至本次取证，12 月 8 日后未找到 VRT 新财报、实质交割、更新发行股数或 800 VDC 新具名客户公告。监管索引最新为 12 月 3 日 Form 4，对应 12 月 1 日董事交易，不能用作发行股数。12 月 9 日三星签约收购冷却供应商 Modexus 的行业变化已纳入竞争分析。[EDGAR 提交索引][vrtidx] · [公司 IR][vrtir] · [UAE 公告][uae] · [三星公告][samsung]

## 一、财务与经营数据

公司三个报告分部按地域划分。下表均为集团、美国 GAAP，金额为百万美元，现金资本开支仅计现金购置固定资产。简化 FCF 等于经营现金减该项支出。股息、回购和收购对价分别列为融资或投资现金流。百分比由报告原值计算。[2025 年 10-K][vrtk] · [2023 年 10-K][vrtk23] · [Q1 10-Q][vrtq1] · [Q2 10-Q][vrtq2] · [Q3 10-Q][vrtq] · [财务数据复核][vsa] · [现金流复核][vscf]

| 指标 | FY21 | FY22 | FY23 | FY24 | FY25 |
|---|---:|---:|---:|---:|---:|
| 销售额 | 4,998.1 | 5,691.5 | 6,863.2 | 8,011.8 | 10,229.9 |
| 毛利率 | 30.47% | 28.39% | 34.98% | 36.62% | 36.32% |
| GAAP 营业利润率 | 5.20% | 3.93% | 12.71% | 17.07% | 17.89% |
| GAAP 净利润 | 119.6 | 76.6 | 460.2 | 495.8 | 1,332.8 |
| 经营现金流 | 210.9 | -152.8 | 900.5 | 1,319.3 | 2,113.8 |
| 现金资本开支 | 73.4 | 100.0 | 127.9 | 167.0 | 220.0 |
| 简化自由现金流 | 137.5 | -252.8 | 772.6 | 1,152.3 | 1,893.8 |

FY21 至 FY25 的现金及现金等价物余额依次为 4.39、2.61、7.80、12.28、17.28 亿美元。2022 年提供一次真实的下行参照。收入上升，投入成本与价格调整错位及营运资金吸收使经营现金转负。随后利润恢复和订单集中释放共同抬高现金流。2024 年利润还受认股权证公允价值损失影响，分析经营能力应并看营业利润和现金。第三方标准化营业利润剔除了部分发行人营业项目，附录保留原始报表差异。[2023 年 10-K][vrtk23] · [2025 年 10-K][vrtk] · [Stock Analysis 财务][vsa]

| 指标 | FY25 Q4 | FY26 Q1 | FY26 Q2 | FY26 Q3 |
|---|---:|---:|---:|---:|
| 销售额 | 2,880.0 | 2,649.5 | 3,274.3 | 4,312.8 |
| 美洲销售额 | 1,886.3 | 1,814.4 | 2,070.8 | 2,988.8 |
| 亚太销售额 | 492.0 | 513.7 | 719.9 | 779.3 |
| 欧洲、中东和非洲销售额 | 501.7 | 321.4 | 483.6 | 544.7 |
| 按性质列报的产品收入 | 2,360.5 | 2,135.8 | 2,646.7 | 3,637.1 |
| 按性质列报的服务收入 | 519.5 | 513.7 | 627.6 | 675.7 |
| 集团毛利率 | 38.94% | 37.73% | 37.71% | 38.11% |
| GAAP 营业利润率 | 20.14% | 16.61% | 19.48% | 22.81% |
| GAAP 净利润 | 445.6 | 390.1 | 497.8 | 764.5 |
| 经营现金流 | 1,004.9 | 766.8 | 1,099.8 | 794.0 |
| 现金资本开支 | 93.3 | 112.6 | 173.3 | 139.1 |
| 公司调整后自由现金流 | 909.9 | 652.8 | 925.3 | 652.2 |

Q4 金额由全年减前三季度并与业绩发布核对。2025 年九个月 CFO 采用发行人调整后的可比口径。FY25 外部销售按地域约为美洲 62%、亚太 20%、欧洲中东非洲 18%。FY25 三地销售同比 +41.9%／+17.5%／+1.7%，Q4 为 +50.2%／-9.6%／-8.2%。FY26 Q1、Q2、Q3 同比分别为 +53.1%／+14.9%／-20.3%、+29.2%／+28.5%／+1.7%、+74.5%／+49.9%／+22.8%。FY25 三地分部营业率为 26.8%／11.0%／20.7%，FY26 Q3 为 29.4%／17.0%／28.0%。美洲贡献最多增量。公司不按上述分部报告毛利率，集团毛利率也不能替代电力或液冷的独立毛利率。[2025 年 10-K][vrtk] · [Q3 10-Q][vrtq] · [Q3 业绩][vrte] · [季度行情商财务][vsaq]

5 月投资者会议按 FY25 集团收入测算，数据中心约占 85%（按五个百分点取整，对应约 87 亿美元），通信约 10%，商工约 5%。同一材料按产品组合约列电源管理 35%、热管理 30%、IT 系统 8%、基础设施方案 7%、服务及备件 20%。这两组分类交叉，电源管理还可嵌入预制系统。GAAP 的服务收入为 18.39 亿美元，管理分类的服务及备件约 20.23 亿美元，备件造成口径差别。AI 独占收入、800 VDC 收入及单独毛利均未分拆。[投资者会议，第 10 页][vrti] · [年报财务附注][vrtk]

> 财务追问（巴菲特）——预收增长放缓时，公司还能从每一美元的机房交付赚回多少现金？

## 二、客户花钱买什么

**Vertiv 卖的是可以按时通电、维持温度并有人负责维修的算力机房。** 云、托管及新兴算力运营商常由自有设计团队或工程总包制定规范。VRT 可同时缩短多品类集成时间。设备和安装通常先确认，维保随履约计费。关键经济变量是项目售价、工厂良率和现场测试工时、预收与投入的先后，以及服务团队能否从已投运设备获得复购。

| 环节 | 实际产品与证据 | 价值归属和边界 |
|---|---|---|
| UPS、备电、低压 | Liebert UPS、静态转换开关、机房配电和母线，配合电池、控制与维保。PowerStation 3100 RPP 已发布北美供货，IR 说明有 UL 列名，适用于 415/480 V AC | 可靠性和现场响应可形成溢价。常规 UPS 和标准配电可由 Eaton、Schneider、台达等竞争。[产品公告][rpp] · [年报][vrtk] |
| 中压与机房配电 | E+I 中低压开关与母线可嵌进电力模块。Nexus MV UPS 将中压交流冗余和供电移出机房，QTS 等参与实验室测试 | 释放可出租白空间，工程接口减少。具名实验室验证的对象是中压 AC UPS，客户现场通电仍属另一个里程碑。[中压 UPS 公告][mv] |
| 预制模块和快速部署 | SmartMod、SmartRun、OneCore 与 Unify 将电力、散热、流体和监控的部分组装转到工厂。Hut 8 披露合作面向选定项目。Polar Herøya 一期设计约 41 MW、可扩至 100 MW，项目采用 VRT 预制方案 | 价值来自交货日确定性和减少现场返工。两案披露缺少 VRT 合同金额、不可取消量和回款，亦未披露 800 VDC 验收。Compass 独立披露与 VRT 联合设计的混合冷却设备已部署到多个园区。[Hut 8 合作][hut] · [Polar 项目][polar] · [Compass 客户报告][compass] |
| 液冷 | 冷机、换热器、CoolChip CDU、冷却回路、监测及热管理集成。NVIDIA 确认 VRT 2.3 MW CoolChip CDU 通过 DSX Ready 对应验证 | 供回液、控制和测试数据能降低投运风险。Trane LiquidStack 的 CDU 也具备相关验证。单个 CDU 资质仅涉及相关性能测试范围。[NVIDIA DSX][dsx] · [CoolChip][cdulink] |
| 调试和维保 | 启动、备件、长期维护和紧急处理。PurgeRite 和 King Environmental 增加冲洗、排空、过滤和调试能力，配合全球约 5,300 名现场服务工程师（4 月底口径） | 管理层估计 FY25 服务销售约四分之三来自生命周期服务。长期留存、合约续订和原厂附加率未披露。FY25 按报表性质服务毛利率约 42.0%，高于产品约 35.1%，是维修及服务有经济价值的近似证据。[投资者会议][vrti] · [服务收入结构][vrtservice] · [10-K][vrtk] · [King 交割][king] |

一体化系统能重做订单和利润分配。假设独立采购的设备总价是 100，业主愿为提前投运付 6，集成方只有在联合工程、安装、调试和保修的增量成本低于 6 时才提高利润。若工程总包保留总验收，或大客户规定配电和冷却分别招标，VRT 更可能只取得设备利润。在 FY25 至 FY26 指引之间，集团每增加 1 美元销售对应约 0.32 美元增量调整后营业利润，落在管理层长期 30%–35% 的区间。这是含规模、区域、产品、定价、并购及成本因素的集团观测，无法当成整包毛利或 VRT 占项目价值的比例。[2025 业绩][vrtq4e] · [Q3 业绩][vrte]

> 生意追问（段永平）——客户下次还会为少一次现场联调向同一家供应商付钱吗？

## 三、护城河和 800 VDC 商业化

| 护城河来源 | 判断 | 可推翻的证据 |
|---|---|---|
| 品牌与定价 | 中高。工程师和承保方依赖已验证设计，现场停机代价大。当前定价同时受到紧交期支撑 | 用交期恢复后同规格报价、赢单率和服务续约率验证 |
| 转换成本 | 投运后中高，新建园区中等。原厂备件、运维记录和责任归属有黏性，新园区可引入第二供货商 | 云客户在多站点拆包，或把维保移交第三方 |
| 网络效应 | 弱。装机规模带来服务密度与故障数据，客户间直接网络效应有限 | 现场响应和维修成本随装机扩大而无改善 |
| 规模与成本 | 中高。工厂并行、预制及区域服务网有利于交货。扩产良率和订单排布仍决定资本回报 | 产能投完后，库存周转、准交率和边际利润同步下降 |
| 安规与技术 | 中等到较强。高密度动态负载验证、保护和冷却共同设计需要工程经验，开放标准促进双供 | 客户以统一验收和接口在不同供应商之间切换，或系统性安全缺陷导致停单 |

过去五年，公司从 UPS 和热管理向配电、模块、流体服务延伸，站点级交付能力变宽。未来五年整包的设计与设备溢价受开放接口限制，维保响应与签约带来的年金仍取决于实际装机。管理层引用 Dell’Oro/Omdia 称其热管理、大型三相 UPS 与电力分配若干子类第一。这些是管理层引用的细分排序，独立可复核、四家口径一致的份额百分比缺失。[投资者会议][vrti] · [OCP 联合技术说明][ocp]

### 800 VDC 从设计到订单

机柜功率上升时，同等功率提高电压可以减少电流与铜耗。客户可保留现有交流上游，把整流放到机柜侧或列侧，也可将供电直接推到机房级直流。后者要求直流故障保护、隔离与冗余备电共同验证，电网、中压开关、连接器及服务器电源等环节仍各有控制权。

| 可验证的阶段 | VRT 当前证据 | 能支持的结论 |
|---|---|---|
| 参考架构和产品发布 | 11 月 17 日披露 PowerDirect 5000（480 V AC 输入，800 VDC 或 ±400 VDC，最高 800 kW）；PowerDirect 9000（1.5 MW 计算舱转换与配电）；PowerNexus MV SST（5 MW 单级中压转 800 VDC，配 4.8 MW 参考计算舱）。ATLAS 实验室 11 月 6 日剪彩、11 月 16 日发稿 | 产品路线覆盖过渡项目和中压直转，公告称试点和技术验证进行中。[产品路线][dc] · [ATLAS][atlas] |
| 资质和具名设计 | Visionbay 9 月 16 日披露 K-1 拟采用 VRT 800 VDC Power Center，NVIDIA 10 月 12 日独立确认参考设计与分阶段计划。PowerDirect 5000 初版数据表列目标 UL/IEC 标准 | 已取得具名设计导入。未核到该型号第三方列名号、整套直流安全认证范围或客户验收。前述交流 RPP 的 UL 列名、CoolChip 的 DSX Ready 可分别核验。[客户公告][vision] · [NVIDIA OCP][nvocp] · [初版规格][spec] |
| 商业部署和现金 | Q3 管理层称过渡型机柜侧产品预计 2027 年开始贡献收入，全场原生 800 VDC 计划 2027 年客户验证、2028 年部署 | 未找到公开的 VRT 800 VDC 批量项目验收、具名订单额、不可取消承诺、规模出货或回款。集团订单涵盖现有交流、配电、热管理及其他需求。[Q3 电话会实录][vcall] |

Google、Microsoft、NVIDIA 通过 OCP 推进低压直流框架与安全标准，适配供应商包括 VRT、ABB、Eaton、Schneider 等。VRT 11 月 4 日与 Infineon 延展包括硅及碳化硅的供货合作，改善功率器件供给。客户在新接口上可以把电力、冷却和合同分给不同厂商。[OCP][ocp] · [NVIDIA DSX][dsx] · [Infineon 合作][inf]

> 护城河追问（巴菲特）——行业把接口统一后，客户切换的代价来自停机和服务，还是仍来自设备本身？

## 四、订单、出货与回款

**订单。** FY25 年末集团披露约 150 亿美元积压，FY24 年末约 72 亿美元。FY25 Q4 单季有机订单同比 +252%，当时滚动四季约 +81%，单季 book-to-bill 约 2.9 倍。FY25 年报的口径包括收到采购订单或采购承诺且尚未交付，多数为相对确定、预计 12–18 个月交付。2 月投资者材料说明停止公布季度订单实绩与积压总额，年报仍会公布按年末口径的积压。Q3 恢复披露当季同比一项。部分客户可减量、延后或终止，往往伴随违约金等后果，收购合同也可能不同。FY26 Q3 的有机订单同比超过 +100%，为集团单季。电话会将仅有的产能预约排除在积压之外，管理层口述交期结构仍大致 12–18 个月，并表示将停止发布订单数据。未披露 FY26 全年实际有机订单或 Q3 积压金额、取消率、罚款覆盖率及客户层级集中度。过去四季同比也无法由单季增长率拼出。[FY25 10-K][vrtk] · [FY25 业绩][vrtq4e] · [Q3 业绩][vrte] · [Q3 电话会][vcall] · [季度订单披露说明][vrtorders]

**出货与入账。** 产品销售主要在控制权转移时确认，安装和调试可另行确认，部分复杂项目及服务随时间确认。FY26 Q3 销售 43.13 亿美元，集团同比约 +61%，其中管理层称约 1.0–1.5 亿美元由 Q2 延后至 Q3。期初积压逐笔转出的金额、给电网交接后的现场投运量及确认的 800 VDC 出货均未披露。[Q3 10-Q][vrtq] · [Q3 电话会][vcall]

**现金。** FY26 前三季经营现金 26.61 亿美元，超过净利润 16.52 亿美元。经营营运资金贡献 5.41 亿美元。递延收入变动贡献 23.13 亿美元，抵销应收及存货占用 30.91 亿美元中的大部分，其余依赖应付和其他项目。流动递延收入账面由年末 18.15 亿美元增至 41.21 亿美元，公司披露前三季已确认流动递延收入 18.96 亿美元。递延负债增加可来自预收和某些开票时点变动，余额不能直接当作已经收到的现金。Q3 单季营运资金反向耗用 1.38 亿美元，主要是应收和库存增量高于递延及应付的合计支持。[Q3 10-Q 现金流附注和 Note 4][vrtq] · [Q3 业绩][vrte]

- 公司把经营现金扣设备支出、再扣资本化软件，称为调整后自由现金流。FY26 前三季为 22.30 亿美元，指引全年 26–28 亿美元，隐含 Q4 约 3.70–5.70 亿美元。TTM 简化 FCF 为 31.47 亿美元，扣软件后为 31.40 亿美元。将 TTM 全部营运资金净流入 10.47 亿美元归零作简化压力测试，后者为约 20.94 亿美元、当时股价对应收益率约 3.04%。该处理假设客户和供应商的短期融资净贡献不持续。[10-K][vrtk] · [10-Q][vrtq] · [公司指引][vrte] · [现金流商用复核][vscf]
- 9 月末账面现金 35.13 亿美元、短期投资 1.99 亿美元、贷款票据账面 29.29 亿美元，期末净现金约 7.83 亿美元，不含租赁。UIG 交割 8-K 记载 10 月 27 日，当日公告。随后季度报告的附注记载 10 月 26 日，差一天待澄清。首付现金约 14.50 亿美元，按交割后 12/24 个月两次 EBITDA 门槛最多再付 11.50 亿美元。只扣首付的静态桥为净债约 6.67 亿美元，留待年报将当季经营现金、收购并表、租赁和或有负债对齐。PurgeRite 另有最多 2.50 亿美元或有付款，利润表的公允价值重估虽从调整利润剔除，支付仍需现金。[Q3 10-Q][vrtq] · [交割 8-K][uig] · [资产负债表复核][vsb]

### 失效路径

| 概率判断 | 失效路径 | 先观察什么 |
|---|---|---|
| 中高，影响高 | 接电、工地或融资问题推迟交付，订单可延后，而库存与技师已经就位 | 交付周期延长、客户押金停止增长、已安排出货反复跨季。关注库存和应收增长是否持续超过销售 |
| 中，影响高 | 低压直流扩大市场，大客户用统一接口拆分总包采购 | 具名项目扩大时，VRT 的联合中标、服务附加率、实际报价和项目回款没有同步改善 |
| 中，影响高 | 当前高增量利润率随区域容量扩张或低价竞标回落 | 报告销售增长，调整后营业率跌到 21% 附近或以下，同时营运资金中性现金偏弱 |
| 中，影响中高 | 并购以大额 EBITDA 或有支付锁定高价格，现金边际回报低于自建 | UIG 对价上修、并表有机增长差异扩大、服务安装附加率与投入回收缺少证据 |
| 低，影响高 | 高压或冷却设备的现场安全、质量召回造成交付暂停、质保索赔 | 认证范围变动、重复渗漏和保护故障、质保和保险费用异常。重大现场安全事故未进入估值模型 |

FY25 年报列出 hyperscale、托管和 neocloud 等类别并说明大客户有议价能力。类目示例不能用于推定逐家销售，公司亦未拆出渠道、工程总包代理采购和实际终端集中度。最可能的研究错误是同时把扩产、递延收入和当期利润率当成三项独立利好，它们可能来自同一批大项目。历史上 2022 年已出现营收与现金反向，说明 TAM 的增长无法替代合同定价和资金期限管理。[FY25 10-K 风险因素][vrtk] · [FY23 10-K][vrtk23] · [2021 业绩及定价压力][vhistorical]

> 风险追问（芒格）——若预收的项目延期，谁先付库存、产线折旧和现场调试的成本？

## 五、管理层和资本配置

Giordano Albertazzi 2023 年起任 CEO，1998 年已加入 Emerson Network Power，历经工厂、EMEA、美国及 COO 职务。Craig Chamberlin 2025 年 11 月任 CFO。2026 年 10 月由 Michael Resha 接管全球制造及运营改进。管理层履约能力可在各地区工厂、质量标准和服务队伍中观察。CEO 的经验有帮助，扩产成败还取决于组织能否跨地区复制产线和调试人员的训练。[股东委托书][proxy] · [制造负责人公告][resha]

| 时间 | 决策与结果 | 资本配置判断 |
|---|---|---|
| 2021–2023 | 收购 E+I，首付对价约 18 亿美元，补上中低压开关、母线和成套电力。随后的投入通胀压缩利润，管理层重新定价 | 配电产品拓宽了交付范围。2022 年的现金回落说明固定价订单的成本风险曾经兑现。[收购公告][ei] · [2023 年 10-K][vrtk23] |
| FY25–FY26 | FY25 工程研发开支 4.42 亿美元。PurgeRite 2025 年 12 月交割、对价约 10 亿美元，随后扩充冷板验证、King 区域调试与 ThermoKey 热排 | 交付之后的软件及维保能提高单客户价值。收购带来的加速收入与整合后资本回报仍需独立跟踪。[年报][vrtk] · [PurgeRite][purge] · [King][king] · [ThermoKey][thermo] |
| 2026 年产能 | 3 月宣布美洲多处电力、机柜和模块增产，Ohio 热管理两处拟投约 5,000 万美元。7 月 Johor 开厂，12 月 UAE 新厂投运，相关区域母线制造能力预计增加 120%。前三季设备现金资本支出 4.25 亿美元 | 尽量在需求附近制造可以节省运输和现场工时，拟增产幅度仅为当地特定产品。下一步核对产能利用率、准交率及投资现金回收。[美洲扩产][amcap] · [Ohio][ohi] · [Johor][johor] · [UAE][uae] · [10-Q][vrtq] |
| 2026 年 10–11 月 | UIG 交割推进微电网、并网与电力控制能力。11 月董事会提高年股息，由每股 0.25 到 0.40 美元。FY25 与 2026 前三季无回购计划下的现金流，2024 年约 6.00 亿美元回购约 907.6 万股 | 维保扩围有价值，但 UIG 首款加或有对价需要在更大资本基数上验证回报。小额股息的估值影响有限。[UIG 8-K][uig] · [股息 8-K][div] · [10-Q][vrtq] |

截至 4 月 15 日委托书口径，董事与高管合计实益权益 421.40 万股、约 1.10%。CEO 实益权益 162.99 万股，含可在 60 日内行权的 146.38 万股，剩余约 16.61 万股对应约 0.04% 的发行股份。实益持股含期权，实际经济敞口和已发行股投票权随行权变化。绩效奖励跟集团调整后营业表现、调整后现金流等挂钩，有助重视交付和现金，仍需防止短期预收及并购调整放大激励结果。第三方显示的内部人比例约 0.19%，定义及时点与委托书不同。12 月 3 日董事 Form 4 仅反映个人交易，未核得更新后的同口径管理层合计。[DEF 14A][proxy] · [第三方股权统计][vstats] · [Form 4][form4]

> 管理层追问（段永平）——大客户合同、工厂排产、现场验证能否在管理者更迭后按同一标准持续执行？

## 六、行业趋势和同业比较

AI 训练和高流量推理把配电与散热从标准配套变成并网与可用算力的关键路径。IEA 提醒并网申请包含重复和投机需求，能通电的工地才是更可靠的设备需求。Dell’Oro 按 UPS、末端电气、热管理、机柜及软件服务等统计，2026Q2 相关制造商销售额约 140 亿美元、同比 +27%，预计 2030 年约 1,200 亿美元。VRT 在投资者会议对自身可服务市场估约 750 亿美元，以不同产品边界统计。独立跟踪数据能验证行业扩张方向，尚无可可靠比较四家的统一 TAM、800 VDC 收入池或份额。[IEA][iea] · [Dell’Oro 季度][delloq] · [Dell’Oro 预测][dellof] · [VRT 市场口径][vrttam]

接入端的大型变压器、机房配电、机柜供电和散热的稀缺时间可能不同。Eaton 与 Trane 的参考设计、与 Boyd 的组合将配电优势向冷板和热管理延伸。Eaton 还公开披露 10 kV 转 800 VDC 中压固态变压器获得 TÜV SÜD Mark。UL Solutions 已发布基于 UL 2877 的相关认证路径。nVent 展示 Maverick 的交流转 800 VDC sidecar 并同时扩充 CDU。金盘与中移能源已签具名 SST 800 VDC 样机采购。三星与 Modexus 在当地 12 月 9 日及 12 月 8 日分别公布约 145 亿美元股权交易，计划 2027 年中附条件交割。这些变化会增加独立冷却、三方协同和替代采购的选择。[Eaton/Trane][etntrane] · [Boyd 交割][boyd] · [Eaton 认证][etn800] · [UL 认证路径][ul800] · [nVent SC26][nvtsc] · [金盘样机][jin800] · [三星][samsung] · [Modexus][mod]

### 12 月 8 日当地常规盘横向表

所有 PE 对应同日收盘。TTM 截止各家 2026 年 9 月 30 日，简化 FCF 为集团 CFO 减现金资本开支，金额单位见表。美股 GAAP PE 用 TTM 稀释 EPS，金盘因可转债及股本变动使用当期已披露股本估值除 TTM 归母净利。各公司期末净债按借款减可识别现金类资产近似，金融租赁及受限资金的披露差异列于下方。AI 专属业务可见度限于产品、样机或标签订单，四家均无可对齐的专属收入与现金。

| 共同字段 | Vertiv（VRT） | Eaton（ETN） | nVent（NVT） | 金盘科技（688676） |
|---|---|---|---|---|
| 供配电位置和重叠 | 中低压配电、UPS、母线、机柜电力，向预制系统、液冷和维保延伸 | 中低压开关、断路器、UPS、母线、预制电力。Boyd 延伸到冷板及液冷 | 电气连接、防护、机柜、母线、CDU，Maverick 扩入开关设备和成套电力 | 干式及液浸变压器、中压、配电和模块。变压器交付有验证，800 VDC 仍处样机 |
| 全集团最新期销售 | TTM 131.17 亿美元 | TTM 319.84 亿美元 | TTM 约 52.9 亿美元 | TTM 82.05 亿元人民币 |
| 数据中心已披露敞口 | FY25 管理口径约 85%，推算约 87 亿美元 | FY25 数据中心及分布式 IT 合计约 21%，推算约 57.6 亿美元。Q3 电气数据中心销售约 +65% | 管理层 FY25 超 10 亿美元，12 月 2 日预计 FY26 超 20 亿美元 | 前三季收入 23.98 亿元，约占集团 39.29%。变压器及配电构成部分敞口 |
| AI 专属经营证据 | 有液冷交付及 800 VDC 具名设计。AI 专属财务未分拆 | 有 800 VDC 参考设计和 Boyd 冷却产品。AI 专属财务未分拆 | 有 800 VDC sidecar 演示和具名冷却生态。AI 专属财务未分拆 | AIDC 相关产品积压 55.65 亿元，有中移能源样机采购。AIDC 订单标签与数据中心收入范围不同 |
| 订单与有约束的积压 | FY25 年末集团约 150 亿美元，多数相对确定、预计 12–18 月。Q3 有机订单逾 +100%，无金额和取消率 | Q3 集团 firm 积压 262 亿美元，其中电气两分部约 203.74 亿。电气积压同比 +46%，滚动年度电气数据中心订单逾 +100% | Q3 集团有机订单低双位数增长，交割前积压或履约义务余额 26 亿美元；未拆取消及数据中心 | 前三季数据中心新签 56.78 亿元，集团三季末在手 113.00 亿元；未披露同口径约束与取消规则 |
| 转换及收款 | Q3 约 1.0–1.5 亿美元自 Q2 推迟入账。流动递延扩大，季度营运资金转负。数据中心实收未披露 | 约 72% 的集团 firm 积压计划十二个月内交付。销售确认和数据中心实收未逐项匹配 | 多数积压预计未来十二个月确认。持续经营前三季净营运资金耗现 1.86 亿美元，主要是应收 | 前三季数据中心收入 23.98 亿元；集团经营现金 0.91 亿元，现金资本支出 2.36 亿元。终端回款未拆 |
| TTM CFO／现金 capex／简化 FCF | 36.655／5.183／31.472 亿美元 | 49.08／11.13／37.95 亿美元 | 7.739／1.313／6.426 亿美元 | 5.137／3.589／1.547 亿元人民币 |
| 净债与并购 | 9 月末净现金 7.83 亿美元，UIG 首款后静态净债 6.67 亿，最高 11.5 亿或有对价 | 9 月末净债约 192.88 亿美元，Boyd 净付款 95.5 亿已并表。COL €8.10 亿待交割 | 9 月末净债约 10.60 亿美元，Maverick 10 月 1 日交割后静态约 28.1 亿，另最高 5.5 亿或有对价 | 按可核借款和到期项减现金等价物约 16.89 亿元，减现金类及交易性金融资产口径约 12.87 亿元 |
| 护城河与集中度 | 电力及冷却联调、全球服务覆盖。直销为主并经总包及渠道，终端和渠道占比未披露 | 安规、安装基础和渠道覆盖最深。FY25 无单一直接客户超过 10%，终端穿透占比未披露 | 连接及箱柜规格、预制能力。FY25 最大客户约占集团销售 11% | 干式、液浸和海外认证交付。FY25 最大客户 7.53%，前五 23.07% |
| 主要竞争或失效路径 | 拆包采购压低集成和维保附加，接电延期耗费现金 | Boyd 和 COL 整合失败、杠杆或 DC 资本开支回报不及预期 | Maverick 整合、应收上升、同类机柜和液冷竞争 | 海外限制、长账期和库存、客户资格无法推进为量产 |
| 常规盘收盘／市值 | 178.85 美元／688.68 亿美元 | 329.02 美元／1,278.24 亿美元 | 109.35 美元／176.71 亿美元 | 48.70 元人民币／223.92 亿元人民币 |
| TTM GAAP PE／简化 FCF 收益率 | 33.43 倍／4.57% | 32.87 倍／2.97% | 26.41 倍／3.64% | 31.19 倍／0.69% |
| FY26 公司调整后 EPS 指引 PE | 7.10–7.20 美元，中点 25.01 倍 | 13.70–13.80 美元，中点 23.93 倍 | 5.36–5.39 美元，中点 20.34 倍 | 未取得可比公司指引 |

Eaton 的 firm 积压含航空等业务，一般性的 OEM 与渠道意向需变成确定订单才纳入。Eaton 已交割 Boyd，9 月 25 日签约的 COL 预期 2027Q1 交割。12 月 7 日 Dana 股东批准 Mobility 相关合并，交易仍有条件。nVent 表中 TTM 含终止经营，持续经营 EPS 为 4.11 美元，持续经营口径简化 FCF 约 6.73 亿美元。Maverick 交割桥已避免重复计算 9 月末预融资。A 股货币资金和现金等价物不同，债务近似还受一年内到期非流动项目定义约束。[ETN 10-K][etnk] · [ETN 10-Q][etnq] · [ETN Q3 演示][etni] · [Dana 决议][dana] · [NVT 10-K][nvtk] · [NVT 10-Q][nvtq] · [NVT Q3 演示][nvti] · [NVT 12 月 2 日会议][nvtdec] · [金盘年报][jink] · [三季报][jinq] · [订单公告][jinorders]

最新时点核查涵盖三家同业的监管公告、IR、交易交割与厂家资料。金盘 10 月 27 日取得中移能源原型项目中标，10 月 31 日披露，11 月签约并讨论 2027 年样机试点。12 月 9 日晚巨潮目录显示证券事务公告，转债提示文件落款 12 月 10 日，内容为可能触发下修，现阶段未核得实际下修或新增股数。同日后截至取证未找到 ETN 或 NVT 新决定财务分母的季报、重大交割或更新发行股数公告。有关最新股本以最近有效披露为准。[ETN 提交索引][etnidx] · [NVT 提交索引][nvtidx] · [金盘提示索引][jinidx] · [转债公告][jinbond] · [金盘样机签约][jin800]

> 产业追问（李录）——当业主能够从几家买到兼容的电力系统，决定项目利润的是原厂供货、并网调度，还是长期运营？

## 七、估值和安全边际

VRT 近四季销售 131.166 亿美元、净利 20.980 亿美元、稀释 EPS 5.35 美元。股本 385,060,421 股用于市值，稀释 EPS 使用公司期间加权口径。FY26 指引中点为收入 146.50 亿美元、调整后营业利润 35.15 亿美元，调整后营业利润率约 24%，GAAP EPS 6.29、调整后 7.15。差额包括无形摊销和收购或有对价等，其中某些费用伴随真实并购现金。静态 PB 12.52 倍、PS 5.25 倍、首款后 EV/TTM 收入 5.30 倍。以指引的调整后 EPS 同比 +70% 做单年 PEG 为 0.36，基数和增长持续性限制其解释力。年股息按新年化水平对应约 0.22%。无需换算币种，全部价格采用各地本币。[Q3 财报及指引][vrte] · [Q3 10-Q][vrtq] · [UIG][uig] · [股息公告][div]

以同一历史来源的前复权年末价格核对，2025 年末 161.81 美元除 FY25 最终披露稀释 EPS 3.41 美元约 47.45 倍。这是事后终值口径的历史锚点，不能还原财报公布前所知信息。按原时点可得的指引口径，2026 年 5 月 14 日历史收盘 376.23 美元除以 4 月公布的指引中点 6.35 美元，约为 59.25 倍，12 月同口径降至 25.01 倍。六月专题的约 80 倍和十一月同业表约 24.72 倍调整后 PE 只按原时点对照，历史倍数没有给当前新订单估值设置下限。[前复权年末价格][vstatsrat] · [五月历史价格][vmprice] · [一季度指引][vrteq1] · [FY25 10-K][vrtk] · [十一月同业估值](../nVent/nVent-research-20261107.md)

### 三年经营情景

以 FY26 调整后指引中点 EPS 7.15 起算。下表到 FY29，销量、范围、交货延迟和定价共同嵌在收入及利润率中。税率 24%，每年净利息 0.90 亿美元，假设 FY27、28、29 稀释股数分别为 3.95、3.97、3.99 亿股。调整后每股利润以收入乘调整后营业率、减净利息、扣税再除股数。路径含整合业务规模但没有单列未披露的 800 VDC 收入。年化回报按股价计算，现阶段的股息对结论影响小。

| 路径 | 订单与产能假设 | FY27／28／29 销售（亿美元） | FY27／28／29 调整后营业率 | FY27／28／29 EPS（美元） | FY26–29 EPS CAGR | FY29 PE／股价／年化价格回报 |
|---|---|---|---|---|---:|---|
| 下 | 并网延期，存货和预收节奏恶化，定价趋于正常 | 164／170／174 | 20%／19%／18.5% | 6.14／6.01／5.96 | -5.89% | 15 倍／89.40 美元／-20.64% |
| 中 | 大部分具备工地的订单按窗口转化，扩产和竞争吸收当期高利润 | 187.5／220／248 | 23%／23%／23% | 8.12／9.51／10.69 | +14.36% | 22 倍／235.25 美元／+9.57% |
| 上 | 瓶颈持续、交付如期、电冷联合中标与维保附加率提升 | 205／260／310 | 24.5%／25%／25.5% | 9.49／12.27／14.89 | +27.69% | 26 倍／387.03 美元／+29.35% |

下行 15 倍代表一般设备商的周期盈利折价。22 倍中性允许服务及安装基础的溢价，26 倍需要联合投标与回款兑现。三档系估值假设。把中性 FY29 收入保持 248 亿美元，终值利润率改为 21%，按 22 倍及 10% 折回的入场价约 161 美元。若同时把收入降至 220 亿、利润率降至 20%，在相同倍数和回报要求下入场价约 136 美元。该联合压力比单调低 PE 更能表示订单延期与议价回落。管理层 5 月 FY30 调整营业率 27% 以上和长期有机增长目标提供上行参照。[FY26 指引][vrte] · [FY30 公司目标][vrt30]

### 反向估值

以 178.85 美元买入、要求三年年化 10% 的价格回报，三年末按 18／22／26 倍退出时，FY29 EPS 需分别为 13.23／10.82／9.16 美元，对应复合增长 +22.75%／+14.81%／+8.59%。22 倍下，若保持 23% 调整后营业率，其余假设沿用中性情景，反推 FY29 收入约需 251 亿美元。中性只到 248 亿，实际进度几乎不能失误。

现金法以股权市值 688.68 亿美元为目标，股东现金流采用扣除利息、现金 capex 和软件的 FCF 近似，未来五年按一个隐含复合增速增长，美元股权回报率 10%，第六年起永续增速 3%。现值为五年 FCFE 逐期折现之和，加第六年 FCFE 除以 7 个百分点后折回。基期若取过去四季实际 31.402 亿美元，需要五年增长约 +12.63%。若以归零净营运资金流的约 21 亿美元起算，或假设现金随收入及产能爬坡正常化到 24 亿美元，需要约 +23.00% 或 +19.48%。后一组第五年约需 58–59 亿美元，终值占现值约 78%。代理量未扣未来并购现金，股份回购和筹资也未计入。高预收能显著改变表面隐含增速。

### 十年持仓压力测试

USD 资本成本 **10%**，12 月 8 日美国十年国债 5.01% 提供起点，余约 4.99 个百分点为权益风险补偿，β 以 1 作审计基准。长期边际 ROIC 取 20%。上界参照 TTM 税后经营利除以近两期平均账面投入资本约 41%，投入资本用归母权益加债减现金及短投。下界参考以 FY26 每股股息 0.40 美元及调整 EPS 7.15 美元，在 3% 增长下用股息反推的约 3.2%。两端都受当期预收或分红政策影响，稳态回报按增量资产假设。悲观、基准、乐观永续 g 为 1.5%／3%／4%（美元上限 4%），r−g 分别为 8.5／7／6 个百分点。[美国财政部利率][treas] · [余额及利润][vrtq] · [股息政策][div]

2030–2036 年调整后利润增速假定延续 5%／9%／12%，2036 年利润约 33.46／78.00／131.30 亿美元。终值倍数按 `(1 − g/ROIC) / (r − g)` 得 10.88／12.14／13.33 倍。以股息约 +0.22% 减年稀释约 0.30% 作持有期小额校正，三档十年 IRR 为 -6.25%／+3.16%／+9.70%。主观权重为 30%／55%／15%，工具给出基准 1.32%。在 r 为 8%／10%／12% 时分别为 4.71%／1.32%／-1.15%，边档在币种允许区间外。再用 9%／10%／11% 复核为 2.85%／1.32%／约 0.00%，仓位压力测试无翻转。并网、订单取消、定价和预付款回落进入经营情景。

**模型限制。** 重大现场安全事故未量化。客户级合同不可见，已售设备的独立安装进度和毛利无法外部核对，基于集团数据只能用联合情景进行压力测试。

三年模型反映订单从高增速进入交付时的利润和预期 PE，十年模型反映业务成熟、终值倍数收缩后的持仓容量。三年中性收益接近要求但留给执行的空间很小，现价观望基于这一点。十年结果约束仓位上限，预设为小仓评估，并保留经营数据改善后重算的空间。

> 估值追问（巴菲特）——在 22 倍退出假设下，如果一线厂商同时扩产，23% 的营业利润率能靠服务和交付能力维持多久？

## 八、决策和复核

| 投资维度 | 判断 | 置信度 |
|---|---|---|
| 生意质量 | 一体化设备供应加投运后服务，真实需求和已发生的具名交付可验证 | 高 |
| 护城河 | 全球服务、成套测试、工期和故障响应有优势。新建项目面对标准化及双供 | 中高 |
| 管理层 | 形成电力、模块、液冷协同，过去定价承压。当前考点是并购和扩产回报 | 中 |
| 最大风险 | 订单转化、营运资金和利润率由同一批高密度项目共同驱动 | 中高 |
| 产业趋势 | 带电机柜需求在扩张。交付速度、现金质量和短期瓶颈长度决定利润分配 | 中高 |
| 估值 | 三年 178.85 美元下中性年化 +9.57%，转化与定价正常化压低入场价。十年压力未过，区间内不翻转 | 算术高，经营假设中低 |

- **空仓**：现价观望。125–145 美元为分批研究评估带，以具备资金及工地的订单继续交付、营运资金中性 FCF 没有恶化为前提。下破 125 美元先查订单、交付和资产负债表。高于 145 美元继续等估值或经营证据。
- **已持有**：现价可小仓持有、等待披露。195 美元或以上进入估值警戒，若三年盈利路径无实质上修则复核仓位。若连续两个季度库存及应收增长持续快于销售，同时调整后营业率不高于 21% 或中性化 FCF 下行，暂停加仓并重算内在价值。若具名客户批量采用可复用电力系统、完成验收并有现金扩张，再重估增量回报。
- **复核节点**：12 月 10 日 Vertiv AI Live，复查具名订单、型号认证与实际部署。2027 年 2 月 19 日作 FY26 年报/全年业绩人工复核占位，前置收到披露即可执行。日期为研究提醒，实际财报时间以公司公告为准。重点看正式年末积压、合同负债净流入、UIG 期末债务和 2027 年度指引。[AI Live][ailive] · [公司财报日历][vqresults]

### 四种研究视角

- 巴菲特在 1992 年信中写道，“Growth is always a component in the calculation of value”。这里增长要按新增设备、库存和收款后的现金衡量。[巴菲特股东信][buffett]
- 芒格在毕业演讲里援引 Jacobi 的 “Invert, always invert.” 对 VRT 先验证哪个环节会令设备变成库存，再讨论增长率。[芒格演讲原文][munger]
- 段永平说“买股票就是买公司，买公司就是买其未来现金流（的折现）”。这项投资最终取决于交付之后、预收正常化之后仍能留下的现金。[雪球发言汇编原文][duan]
- 李录在哥大访问中说 “buy good securities at a bargain price”。懂机房的交付价值与当前股价提供多少安全边际需分别验证。[哥大访问][lilu]

> 决策追问——下一次披露中，什么数据可以证明公司用更少的营运资金交付更多带电机柜？

**同业结论。** VRT 的机房供配电与液冷整合敞口最高，维保使交付价值有机会留在 VRT。Eaton 配电认证、渠道及多终端质量最稳，供配电直接但集团更分散，Boyd 后杠杆更高。nVent 的整合深度仍待验证，当前调整后指引 PE 最低，优先验证 Maverick 并表后每股现金增量。VRT 的表面 TTM 现金收益率居首，归零净营运资金贡献后约 3.04%，与 Eaton 接近并低于 nVent 的未调整集团现金收益率。金盘上游供配电和国内 AIDC 接单强，0.69% 的 TTM 简化收益率使安全边际更多依赖回款。**研究优先级**按当前定价和可验证性为 nVent 现金兑现、Eaton 经营质量、VRT 订单转现金、金盘海外回款。VRT 在四家中优先用于跟踪高密度机柜实际投运。

**AI 分析置信度与投资确定性。** 集团报表、同日收盘、产品与具名项目里程碑置信度较高。合同取消率、终端集中度、预付款逐单兑现、服务附加率和 800 VDC 盈利缺口限制了投资确定性。行业增长兑现为每股现金仍需多个财报期验证。本报告用于学习研究。

## 数据核验附录

双源包括独立行情渠道，财务则用 SEC／巨潮原表与外部平台的独立数据整理交叉核对。两家平台共同依赖发行人时，结果属于转录和口径比对。订单、认证和交付按可取得的披露交叉，发行人独有指标按一手口径标注。金额采用百万本币时标为 M，市值及股本按下表注明。

| 验算输入 | 一手数据或同日计算 | 第二渠道或口径 |
|---|---|---|
| VRT FY25 营收与净利（百万美元） | 10,229.9／1,332.8 | Macrotrends 和 Stock Analysis 各约 10,230／1,333，净利偏差约 0.02%。[10-K][vrtk] · [MT 营收][vmr] · [MT 净利][vmn] · [SA][vsa] |
| VRT 近四季营收及利润（百万美元） | 13,116.6／2,098.0，EPS 5.35 | Yahoo 列 13,116.6／2,098.0，Stock Analysis EPS 5.35。[10-K][vrtk] · [10-Q][vrtq] · [Yahoo][vyf] · [SA][vstats] |
| VRT 近四季现金（百万美元） | CFO 3,665.5，capex 518.3，简化 FCF 3,147.2。原 FY25 Q3 9M CFO 1,134.9，最新可比值 1,108.9，减少 26.0 并移至收购现金流 | SA 3,666／518.3／3,147 的 TTM 一致。平台仍将 FY25 Q4 CFO 列 978.9，历史口径相差约 2.6%，采用发行人已发布的 1,004.9。[原 FY25 Q3][vrt25q3] · [FY25 全年业绩][vrtq4e] · [FY26 Q3][vrtq] · [SA 现金流][vscf] |
| VRT FY25 GAAP 营业利润（百万美元） | 1,829.7（利润率 17.89%） | Macrotrends 1,830。SA 标准化营业利润率 18.56% 含经营费用分类差异，故只用于追踪对齐后的指标。[10-K][vrtk] · [MT][vmo] · [SA][vsa] |
| VRT 9 月底现金（百万美元） | 现金 3,512.9，短投 198.8，贷款票据账面 2,928.5 | SA 现金约 3,513，MT 含短投约 3,712。SA 总债务包括租赁，因此总债务用公司原表。[10-Q][vrtq] · [SA][vsb] · [MT][vmc] |
| 12 月 8 日 VRT 价格／股数／市值 | 178.85 美元，385.060421 百万股，68.86806 十亿美元 | Yahoo 行情 178.85、SA 发行在外股数约 385.06 百万、同日市值约 68.87 十亿美元。工具市值偏差约 0.00%。[10-Q][vrtq] · [Yahoo][vy] · [SA][vp] · [同日市值复核][vstats] |
| ETN 估值输入（USD） | 388.50 百万股，TTM GAAP 净利 3,897 百万美元、稀释 EPS 10.01，指引中点 13.75 | 两个行情渠道 329.02，SA TTM 现金及 EPS 与原表对齐，MT 净利 3,896 百万美元（差约 0.03%）。[SEC 年报][etnk] · [季报][etnq] · [指引][etne] · [SA][etns] · [第一行情][etnp] · [第二行情][etny] · [MT][etnmt] |
| NVT 估值输入（USD） | 161.598060 百万股，TTM 总 GAAP 净利 679.5 百万美元、稀释 EPS 4.14，指引中点 5.375 | 两个行情渠道 109.35，SA TTM 现金与 EPS 同口径，MT 净利 679.5 百万美元。[SEC 年报][nvtk] · [季报][nvtq] · [指引][nvte] · [SA][nvts] · [第一行情][nvtp] · [第二行情][nvtx] · [MT][nvtmt] |
| 金盘估值输入（CNY） | 459.787393 百万股，TTM 归母 717.9062 百万元，TTM CFO 513.6622 百万元／capex 358.9213 百万元 | 同日双行情 48.70，以三季末股本推算市值 223.92 亿元。东方财富和中财现金表按对应期间核对，后续转债转股可能更改总股数。[年报][jink] · [季报][jinq] · [东方财富][jine] · [中财][jinc] · [第一行情][jinp1] · [第二行情][jinp2] |

三年 EPS、收盘倍数、收益率、现金归一化及情景使用仓库 financial_rigor 与 Decimal 复算，十年资本成本、分母宽度和风险归属另用 terminal_value 的审核和敏感性检查。季度调整 FCF 的定义随最近公司对账表，调整后利润与 GAAP 也可从原表复算。

**数据抽检准出。** 固定种子 20261209，从 158 个工具候选点按 15% 抽出 24 项。20 项有效，另增 9 项关键核验，合计 29 项全部通过，无偏差超过 1%。排除编号 96、102、110、112，分别为决策月份、两处财年缩写数字和季度编号被误识别为财务值。机构演示、同源转载及独立平台取数在下列条目中注明。情景补查仅复算算术。

- 编号 7，销售额 · FY25，报告／主核／副核为 10,229.9／10,229.9／10,230 百万美元。[VRT 年报][vrtk] · [Macrotrends 营收][vmr]
- 编号 12，毛利率 · FY25，报告／主核／副核为 36.32／36.317／36.32 %。[VRT 年报][vrtk] · [Stock Analysis 年度][vsa]
- 编号 41，销售额 · FY26 Q3，报告／主核／副核为 4,312.8／4,312.8／4,313 百万美元。[VRT 最新季报（TTM 搭配年报）][vrtq] · [Stock Analysis 季度][vsaq]
- 编号 47，亚太销售额 · FY26 Q1，报告／主核／副核为 513.7／513.7／513.7 百万美元。[VRT Q1 季报][vrtq1] · [6ix 转录公司演示][vq3deckcopy]
- 编号 50，欧洲、中东和非洲销售额 · FY25 Q4，报告／主核／副核为 501.7／501.7／501.7 百万美元。[VRT 全年业绩][vrtq4e] · [公司 Q1 演示][vq1deck]
- 编号 59，按性质列报的服务收入 · FY26 Q1，报告／主核／副核为 513.7／513.7／513.7 百万美元。[VRT Q1 季报][vrtq1] · [公司 Q1 业绩][vq1company]
- 编号 62，集团毛利率 · FY25 Q4，报告／主核／副核为 38.94／38.938／38.94 %。[VRT 全年业绩][vrtq4e] · [Stock Analysis 季度][vsaq]
- 编号 64，集团毛利率 · FY26 Q2，报告／主核／副核为 37.71／37.715／37.71 %。[VRT Q2 季报][vrtq2] · [Stock Analysis 季度][vsaq]
- 编号 65，集团毛利率 · FY26 Q3，报告／主核／副核为 38.11／38.105／38.1 %。[VRT 最新季报（TTM 搭配年报）][vrtq] · [Stock Analysis 季度][vsaq]
- 编号 68，GAAP 营业利润率 · FY26 Q2，报告／主核／副核为 19.48／19.482／19.482 %。[VRT Q2 季报][vrtq2] · [Macrotrends 营业利润及营收口径][vmo]
- 编号 71，GAAP 净利润 · FY26 Q1，报告／主核／副核为 390.1／390.1／390.1 百万美元。[VRT Q1 季报][vrtq1] · [Macrotrends 净利][vmn]
- 编号 70，GAAP 净利润 · FY25 Q4，报告／主核／副核为 445.6／445.6／445.6 百万美元。[VRT 全年业绩][vrtq4e] · [Macrotrends 净利][vmn]
- 编号 74，经营现金流 · FY25 Q4，报告／主核／副核为 1,004.9／1,004.9／1,004.9 百万美元。[VRT 全年业绩][vrtq4e] · [VRT 最新季报（TTM 搭配年报）][vrtq]
- 编号 85，公司调整后自由现金流 · FY26 Q3，报告／主核／副核为 652.2／652.2／652.2 百万美元。[VRT Q3 业绩][vrte] · [公司通稿镜像][vq3copy]
- 编号 108，AI 专属经营证据 · nVent（NVT），报告／主核为 800／800 V DC。[nVent 产品发布][nvtsc]（仅发布方）
- 编号 106，AI 专属经营证据 · Vertiv（VRT），报告／主核／副核为 800／800／800 V DC。[VRT 产品说明][dc] · [Visionbay 客户说明][vision]
- 编号 139，FY26 公司调整后 EPS 指引 PE · nVent（NVT），报告／主核／副核为 5.36／5.36／5.36 美元。[nVent 指引][nvte] · [同发行人演示][nvti]
- 编号 150，VRT 9 月底现金（百万美元） · 第二渠道或口径，报告／主核／副核为 3,513／3,512.9／3,513 百万美元。[VRT 最新季报（TTM 搭配年报）][vrtq] · [Stock Analysis 资产负债表][vsb]
- 编号 151，12 月 8 日 VRT 价格／股数／市值 · 一手数据或同日计算，报告／主核／副核为 178.85／178.85／178.85 美元。[Stock Analysis 收盘][vp] · [Yahoo 收盘][vy]
- 编号 154，ETN 估值输入（USD） · 第二渠道或口径，报告／主核／副核为 329.02／329.02／329.02 美元。[Stock Analysis 收盘][etnp] · [Yahoo 收盘][etny]
- 编号 201，NVT 同日常规盘收盘，报告／主核／副核为 109.35／109.35／109.35 美元。[Stock Analysis 收盘][nvtp] · [ChartExchange 收盘][nvtx]
- 编号 202，金盘同日常规盘收盘，报告／主核／副核为 48.7／48.7／48.7 人民币元。[Investing 收盘][jinp1] · [证券之星收盘][jinp2]
- 编号 203，VRT TTM GAAP 稀释 EPS，报告／主核／副核为 5.35／5.35／5.35 美元。[VRT 最新季报（TTM 搭配年报）][vrtq] · [Stock Analysis EPS][vstats]
- 编号 204，ETN TTM GAAP 稀释 EPS，报告／主核／副核为 10.01／10.01／10.01 美元。[Eaton 季报及年报][etnq] · [Stock Analysis ETN][etns]
- 编号 205，NVT TTM GAAP 稀释 EPS，报告／主核／副核为 4.14／4.14／4.14 美元。[nVent 季报及年报][nvtq] · [Stock Analysis NVT][nvts]
- 编号 206，金盘 TTM CFO，报告／主核／副核为 513.6622／513.6622／513.6622 百万元人民币。[巨潮季报与年报][jinq] · [中财现金流][jinc]
- 编号 207，VRT TTM 简化 FCF，报告／主核／副核为 3,147.2／3,147.2／3,147 百万美元。[VRT 最新季报（TTM 搭配年报）][vrtq] · [Stock Analysis 现金流][vscf]
- 编号 208，VRT FY29 中性目标价，报告／主核／副核为 235.25／235.3／235.2511 美元。仓库工具及 Decimal
- 编号 209，VRT 三年中性要求 EPS，报告／主核／副核为 10.82／10.8204／10.8204 美元。仓库工具及 Decimal

[vrtq]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026067893/vrt-20260930.htm
[vrtk]: https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm
[vrtk23]: https://www.sec.gov/Archives/edgar/data/1674101/000162828024006498/vrt-20231231.htm
[vrtq1]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026026556/vrt-20260331.htm
[vrtq2]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026050609/vrt-20260630.htm
[vrtq4e]: https://www.sec.gov/Archives/edgar/data/1674101/000167410126000006/exhibit991vrt02112026.htm
[vrt25q3]: https://www.sec.gov/Archives/edgar/data/1674101/000167410125000024/vrt-20250930.htm
[vrte]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm
[vrtidx]: https://data.sec.gov/submissions/CIK0001674101.json
[vrtir]: https://investors.vertiv.com/news/default.aspx
[vp]: https://stockanalysis.com/stocks/vrt/history/
[vy]: https://finance.yahoo.com/quote/VRT/
[vyf]: https://finance.yahoo.com/quote/VRT/financials/
[vsa]: https://stockanalysis.com/stocks/vrt/financials/
[vsaq]: https://stockanalysis.com/stocks/vrt/financials/income-statement/?p=quarterly
[vscf]: https://stockanalysis.com/stocks/vrt/financials/cash-flow-statement/
[vsb]: https://stockanalysis.com/stocks/vrt/financials/balance-sheet/
[vstats]: https://stockanalysis.com/stocks/vrt/statistics/
[vstatsrat]: https://stockanalysis.com/stocks/vrt/financials/ratios/
[vmr]: https://www.macrotrends.net/stocks/charts/VRT/vertiv-holdings/revenue/1000
[vmn]: https://www.macrotrends.net/stocks/charts/VRT/vertiv-holdings/income-from-continuous-operations
[vmo]: https://www.macrotrends.net/stocks/charts/VRT/vertiv-holdings/operating-income
[vmc]: https://www.macrotrends.net/stocks/charts/VRT/vertiv-holdings/cash-on-hand
[vmprice]: https://www.macrotrends.net/stocks/charts/VRT/vertiv-holdings/stock-price-history
[vrteq1]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026026379/q12026exhibit991vrt04222026.htm
[vrti]: https://s205.q4cdn.com/554782763/files/doc_presentations/2026/05/21/Vertiv-2026-Investor-Conference_May-19-2026.pdf#page=10
[vrt30]: https://s205.q4cdn.com/554782763/files/doc_presentations/2026/05/21/Vertiv-2026-Investor-Conference_May-19-2026.pdf#page=39
[vrttam]: https://s205.q4cdn.com/554782763/files/doc_presentations/2026/05/21/Vertiv-2026-Investor-Conference_May-19-2026.pdf#page=19
[vrtorders]: https://s205.q4cdn.com/554782763/files/doc_financials/2025/q4/Vertiv_Fourth-Quarter-2025-Results-Presentation.pdf#page=26
[vcall]: https://stockanalysis.com/stocks/vrt/transcripts/718594-q3-2026/
[vqresults]: https://investors.vertiv.com/financials/quarterly-results/default.aspx
[proxy]: https://www.sec.gov/Archives/edgar/data/1674101/000119312526174898/d18663ddef14a.htm
[form4]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026077115/xslF345X06/wk-form4_1796332664.xml
[resha]: https://investors.vertiv.com/news/news-details/2026/Vertiv-Appoints-Michael-Resha-to-Lead-Global-Manufacturing-and-Operational-Excellence/default.aspx
[uig]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026067393/vrt-20261027.htm
[div]: https://www.sec.gov/Archives/edgar/data/1674101/000162828026073564/vrt-20261113.htm
[purge]: https://www.vertiv.com/en-ca/about/news-and-events/corporate-news/vertiv-completes-acquisition-of-purgerite-expanding-leadership-in-liquid-cooling-services/
[king]: https://www.vertiv.com/en-ca/about/news-and-events/corporate-news/2026/vertiv-completes-acquisition-of-king-environmental-services-ltd.-expanding-global-fluid-management-services/
[thermo]: https://www.vertiv.com/en-in/about/news-and-events/news-releases/2026/vertiv-completes-acquisition-of-thermokey-expanding-heat-rejection-portfolio-for-ai-data-centers/
[ei]: https://investors.vertiv.com/news/news-details/2021/Vertiv-to-Acquire-the-EI-Engineering-Group/default.aspx
[amcap]: https://investors.vertiv.com/news/news-details/2026/Vertiv-Announces-Expansion-of-Manufacturing-Capacity-Spanning-Infrastructure-Solutions-Power-and-Rack-Systems-to-Meet-Rising-Demand/default.aspx
[ohi]: https://www.vertiv.com/en-emea/about/news-and-events/news-releases/2026/vertiv-to-expand-ohio-manufacturing-to-boost-u.s.-production-of-critical-thermal-management-technologies-for-ai-data-centers/
[johor]: https://investors.vertiv.com/news/news-details/2026/Vertiv-Increases-Manufacturing-Capacity-with-New-Facility-in-Malaysia-to-Support-Growing-Demand-for-AI-and-Digital-Infrastructure-Across-Asia/default.aspx
[uae]: https://www.vertiv.com/en-us/about/news-and-events/corporate-news/2026/vertiv-expands-uae-power-manufacturing-capacity-to-support-growing-ai-and-digital-infrastructure-demand/
[rpp]: https://investors.vertiv.com/news/news-details/2026/Vertiv-Introduces-High-Density-Remote-Power-Panel-for-Next-Generation-AI-Data-Centers/default.aspx
[mv]: https://investors.vertiv.com/news/news-details/2026/Vertiv-Introduces-Medium-Voltage-Power-System-to-Help-AI-Data-Centers-Connect-to-the-Grid-Faster-and-Free-Indoor-Space-for-Compute/default.aspx
[hut]: https://www.vertiv.com/en-emea/about/news-and-events/news-releases/2026/vertiv-industrializes-ai-deployment-with-digitally-orchestrated-infrastructure-collaborates-with-hut-8-to-scale/
[polar]: https://www.vertiv.com/en-cn/about/news-and-events/news-releases/2026/vertiv-targets-up-to-30-more-cumulative-ai-token-output-in-first-12-months-using-nvidia-dsx-polar-deploys-approach-at-norway-site/
[compass]: https://www.compassdatacenters.com/wp-content/uploads/2026/08/OutcomesReport-2026-07-20-26-HQP-1.pdf#page=32
[dsx]: https://nvidianews.nvidia.com/news/european-ecosystem-builds-worlds-most-efficient-ai-factories-with-nvidia-dsx
[cdulink]: https://www.vertiv.com/en-us/about/news-and-events/corporate-news/2026/vertiv-coolant-distribution-unit-qualified-as-nvidia-dsx-ready-for-ai-factory-infrastructure/
[dc]: https://www.vertiv.com/en-us/about/news-and-events/corporate-news/2026/vertiv-advances-800-vdc-power-architectures-to-support-growing-ai-data-center-demands/
[atlas]: https://www.vertiv.com/en-us/about/news-and-events/corporate-news/2026/vertiv-atlas-proves-ai-infrastructure-ahead-of-silicon/
[vision]: https://visionbay.ai/en/resources/blog/20260916-001
[nvocp]: https://blogs.nvidia.com/blog/ocp-global-summit-vera-rubin-scale-ai-factories/
[spec]: https://assets.vertiv.com/adaptivemedia/rendition?id=9dc0fb99c8db61e8f15e4efc860eb804fcb07e87#page=2
[ocp]: https://www.opencompute.org/news/powering-the-next-era-of-ai-how-google-microsoft-and-nvidia-are-standardizing-and-accelerating-the-industry-transition-to-lvdc/
[inf]: https://www.vertiv.com/en-us/about/news-and-events/corporate-news/2026/vertiv-and-infineon-deepen-strategic-partnership-for-critical-power-infrastructure/
[ul800]: https://www.ul.com/news/building-safety-path-next-generation-data-center-power
[ailive]: https://www.vertiv.com/en-us/about/news-and-events/events/2026/vertiv-ai-live-event-2026/
[iea]: https://www.iea.org/reports/powering-artificial-intelligence/executive-summary
[delloq]: https://www.delloro.com/newsroom/data-center-physical-infrastructure-market-grows-27-percent-y-y-to-14-billion-in-2q-2026/
[dellof]: https://www.delloro.com/newsroom/data-center-physical-infrastructure-market-forecast-to-reach-120-billion-by-2030/
[samsung]: https://news.samsung.com/global/samsung-electronics-to-acquire-modexus-solutions-expanding-ai-data-center-cooling-solutions-for-future-growth
[mod]: https://investors.modine.com/news/news-details/2026/Modexus-Solutions-and-Samsung-Announce-Definitive-Agreement-for-Samsung-to-Acquire-Modexus-for-267-35-Per-Share-in-Cash/default.aspx
[boyd]: https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-completes-acquisition-of-leading-liquid-cooling-solutions-provider-boyd-thermal.html
[etnk]: https://www.sec.gov/Archives/edgar/data/1551182/000155118226000007/etn-20251231.htm
[etnq]: https://www.sec.gov/Archives/edgar/data/1551182/000155118226000040/etn-20260930.htm
[etne]: https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm
[etni]: https://www.eaton.com/content/dam/eaton/company/investor-relations/quarterly-earnings/filings/2026/q3/q3-2026-analyst-presentation.pdf
[etnp]: https://stockanalysis.com/stocks/etn/history/
[etny]: https://finance.yahoo.com/quote/ETN/history/
[etns]: https://stockanalysis.com/stocks/etn/statistics/
[etnmt]: https://www.macrotrends.net/stocks/charts/ETN/eaton/net-income
[etnidx]: https://data.sec.gov/submissions/CIK0001551182.json
[etntrane]: https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/trane-technologies-and-eaton-collaborate-on-industry-first-reference-design.html
[etn800]: https://www.eaton.com.cn/cn/zh-cn/company/news-insights/news-releases/2026/eaton-mv-sst-solid-state-transformer-receives-tuv-sud-certification.html
[dana]: https://www.sec.gov/Archives/edgar/data/26780/000119312526489709/d174425dex991.htm
[nvtk]: https://www.sec.gov/Archives/edgar/data/1720635/000162828026008608/nvt-20251231.htm
[nvtq]: https://www.sec.gov/Archives/edgar/data/1720635/000162828026068596/nvt-20260930.htm
[nvte]: https://www.sec.gov/Archives/edgar/data/1720635/000162828026068391/q32026nvtpressrelease.htm
[nvti]: https://s22.q4cdn.com/268397047/files/content_files/2026-Q3-Earnings-Deck.pdf
[nvtdec]: https://investors.nvent.com/events-and-presentations/event-details/2026/Goldman-Sachs-Industrials-and-Materials-Conference-2026-0U_jywsvTK/default.aspx
[nvtp]: https://stockanalysis.com/stocks/nvt/history/
[nvtx]: https://chartexchange.com/symbol/nyse-nvt/historical/
[nvts]: https://stockanalysis.com/stocks/nvt/statistics/
[nvtmt]: https://www.macrotrends.net/stocks/charts/NVT/nvent-electric/net-income
[nvtidx]: https://data.sec.gov/submissions/CIK0001720635.json
[nvtsc]: https://investors.nvent.com/press-releases/press-release-details/2026/nVent-Features-Expanded-Liquid-Cooling-and-Power-Portfolio-at-SC26/default.aspx
[jink]: https://static.cninfo.com.cn/finalpage/2026-03-21/1225021733.PDF
[jinq]: https://static.cninfo.com.cn/finalpage/2026-10-14/1225603297.PDF
[jinorders]: https://static.cninfo.com.cn/finalpage/2026-10-31/1225650233.PDF#page=1
[jin800]: https://www.cnesa.org/information/detail/?column_id=4&id=8795
[jinidx]: https://www.cninfo.com.cn/new/commonUrl/pageOfSearch?code=688676&endDate=2026-12-10&orgId=9900044215&startDate=2026-12-10&url=disclosure%2Flist%2Fsearch
[jinbond]: https://static.cninfo.com.cn/finalpage/2026-12-10/1225715583.PDF
[jine]: https://emweb.securities.eastmoney.com/NewFinanceAnalysis/Index?code=SH688676&type=soft
[jinc]: https://quote.cfi.cn/quote.aspx?client=pc&contenttype=xjll&stockid=116640
[jinp1]: https://cn.investing.com/equities/hainan-jinpan-smart-tech-historical-data
[jinp2]: https://stock.stockstar.com/RB2026120900007365.shtml
[treas]: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202612
[buffett]: https://www.berkshirehathaway.com/letters/1992.html
[munger]: https://worldlypartners.com/wp-content/uploads/2024/01/1986-commencement-speech-by-charlie-munger-at-harvard-school-now-harvard-westlake.pdf#page=3
[duan]: https://xqdoc.imedao.com/17637ddde2f3d3feec8ee8c2.pdf#page=191
[lilu]: https://business.columbia.edu/sites/default/files-efs/imce-uploads/Graham%20%26%20Doddsville%20-%20Issue%2018%20-%20Spring%202013_0.pdf#page=24

[vq1deck]: https://s205.q4cdn.com/554782763/files/doc_financials/2026/q1/Vertiv-First-Quarter-2026-Results-Presentation.pdf#page=17
[vq1company]: https://s205.q4cdn.com/554782763/files/doc_financials/2026/q1/Vertiv-First-Quarter-2026-Earnings-Release.pdf
[vq3deckcopy]: https://6ix.com/deck/9ntxkv5s/vertiv-q3-2026-earnings-presentation
[vrtservice]: https://s205.q4cdn.com/554782763/files/doc_presentations/2026/05/19/Vertiv-2026-Investor-Conference_May-19-2026.pdf#page=30
[vhistorical]: https://investors.vertiv.com/news/news-details/2022/Vertivs-Fourth-Quarter-Challenged-by-Inflationary-and-Supply-Chain-Pressures-Expect-Pricing-Actions-Taken-to-Generate-Strong-Second-Half-2022-and-Provide-Momentum-Into-2023/default.aspx
[vq3copy]: https://www.prnewswire.com/news-releases/vertiv-reports-strong-third-quarter-2026-with-net-sales-growth-of-61-organic-orders-growth-over-100-and-diluted-eps-growth-of-91-adjusted-diluted-eps-growth-of-78-raises-full-year-2026-guidance-across-all-key-metrics-302921936.html

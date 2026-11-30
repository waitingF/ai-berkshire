# 安费诺（Amphenol Corporation, NYSE: APH）治理与资本配置研究

- **研究对象**：Amphenol Corporation（CIK 0000820313，NYSE: APH，Class A Common Stock，单一类别）
- **数据截止日**：2026-11-30（本文写作日；最新完整财年 = FY2025，最新季报 = 2026Q3）
- **资料口径**：仅使用一手资料——SEC EDGAR 的 DEF 14A（2026 年委托书）、Form 10-K（FY2016–FY2025）、8-K 及附件 99.1（业绩/拆股公告）、Form 4（2024-12 至 2026-11 共 86 份，逐笔解析）、SEC XBRL companyfacts API、公司 IR 站点
- **说明**：本文只陈述有来源的事实与可复算的推算，**不含投资建议**；查不到的一律写"数据不足"。公司于 2024 年（2024-05-20 公告）与 2026 年 9 月各实施一次 2:1 拆股（10-K FY2024 与 8-K 2026-08-06 分别披露），历史每股数据口径不一致处已逐一标注并做了可比折算。

---

## 0. 十行摘要（均为可核查事实）

1. Adam Norwitt：2009 年起任 CEO，2007 年起任 President，2026-05-21 起兼任董事长（Chairman），现年 56 岁（2026 年委托书披露），在公司约 27 年，此前为 Gibson Dunn 公司律师。
2. 高管薪酬**不含 ROIC、不含相对 TSR、不含 FCF 指标**：年度奖金 100% 目标 = 公司收入增速 7% + 调整后稀释 EPS 增速 11%（各占 50%）；长期激励 100% 为股票期权（每年授予、5 年匀速归属）。
3. 2025 年 CEO 薪酬表总额 $22.35M，其中 91% 为"风险薪酬"；按 SEC 口径的"实际支付薪酬"（CAP）为 **$141.58M**（2022 年为 **-$15.65M**）。
4. 董事与高管 16 人合计持股 **1.42%**；Norwitt 受益持股 8,219,557 股（**0.67%**），其中真实持股 2,795,652 股（**0.23%**），其余为可行权期权 5,423,905 股。单一类别股票，**经济权益与投票权不分离**。
5. 近 24 个月 Form 4：内部人**公开市场卖出 52 笔、9,151,606 股、约 $990.7M**；公开市场买入**仅 1 笔**（董事 Livingston，2026-02-05，10,000 股，$1.285M）。净卖出约 **$989M**。
6. 2016–2025 十年完成约 **50 起并购、披露对价合计约 $115 亿**；2026-01-09 完成史上最大并购 CommScope CCS（**$10.5B**）。
7. 回购规模远小于并购：2021–2025 年每年 $4.6–7.3 亿，2025 年 $665.2M（7.4M 股，均价约 $89.9）；同期期权行权带来 $553M 现金与净股本 +1.4%。
8. 分红连续上调：季度股息 $0.11（2023Q4）→ $0.165（2024Q3，+50%）→ $0.25（2025Q4，+51.5%）→ 拆股后 $0.15（2026-10-27 批准，+20%）；2025 年派息 $802.2M，占净利润 18.8%。
9. 按 XBRL 数据复算的 ROIC（NOPAT/平均投入资本）：2018–2024 年稳定在 **18.6%–21.3%**，2025 年跳升至 **29.0%**；2017 年 12.2% 系税改一次性税负所致（正常化后约 19.4%）。
10. 未发现：商誉减值（XBRL `GoodwillImpairmentLoss` 2022–2025 均为 0）、财报重述、审计师分歧、SEC 处罚、>12 万美元关联交易、"Lappin 家族"在 SEC 文件中的任何记载（EDGAR 全文检索 0 条）。

---

## 1. 管理层

### 1.1 CEO Adam Norwitt（R. Adam Norwitt，56 岁）

| 项目 | 事实 | 来源 |
|---|---|---|
| 现任职务 | President（2007 起）兼 CEO（2009 起）；2026-05-21 起兼 Chairman | DEF 14A 2026, p.6/p.15 |
| 公司内履历 | COO（2007–2008）→ SVP & Group GM, Worldwide RF & Microwave（2006）→ VP & Group GM（2004–2006）→ 多个运营团队 GM；含约 5 年常驻亚洲 | DEF 14A 2026, 董事简历 |
| 入职年限 | 在公司或其子公司约 **27 年** | DEF 14A 2026 |
| 此前经历 | Gibson, Dunn & Crutcher LLP 公司律师 | 同上 |
| 教育 | Georgetown 外交学院国际政治 BS；Michigan 法学院 JD；INSEAD MBA；通晓法语与中文 | 同上 |
| 其他上市公司董事 | 无 | 同上 |
| 任期评价（公司自述） | "has been our chief executive officer for more than 17 years, with a broad array of prior experience within our Company" | DEF 14A 2026, p.6 |

### 1.2 过往业绩记录（可量化、有来源的部分）

| 指标 | 数值 | 口径/来源 |
|---|---|---|
| 收入 | FY2009 **$2,820M** → FY2025 **$23,095M**（约 8.2 倍，2009→2025 年 CAGR ≈ 14.0%） | XBRL `SalesRevenueGoodsNet`(2009)、10-K FY2025 |
| 2025 年增速 | 收入 +52%（有机 +38%）；GAAP 稀释 EPS +74%；调整后稀释 EPS +77% | 8-K 2026-01-28（EX-99.1） |
| 2026 年指引 | 全年收入 $36.9–37.1B（约 +60%）；调整后稀释 EPS $2.82–2.84（约 +70%） | 8-K 2026-10-28（EX-99.1） |
| 股东总回报（TSR） | 2020-12-31 投 $100 → 2025-12-31 **$432.58**（+332.6%，5 年 CAGR ≈ 34.0%）；同业 DJUSEC 指数 $236.57 | DEF 14A 2026, Pay Versus Performance 表 |
| 逐年 TSR 指数 | 2021 $134.93 / 2022 $118.78 / 2023 $156.17 / 2024 $220.64 / 2025 $432.58 | 同上 |
| ROIC | 2018–2024 年 18.6%–21.3%；2025 年 29.0%（本文复算，见 §3.6） | XBRL companyfacts + 本文计算 |
| 商誉减值 | 无。"Such evaluations to date have not resulted in the need to recognize an impairment" | 10-K FY2025, Item 1A |

> 反面论据：2025–2026 年收入高增中很大一部分来自并购（Andrew、Trexon、CommScope 并表），公司自己披露 2025 年有机增速为 38%，低于表观 52%；TSR 的 5 年窗口恰好覆盖 AI 数据中心资本开支上行周期，不能单独归因于管理层能力。

### 1.3 CFO 与主要事业部负责人

| 姓名 | 年龄 | 职务与任期 | 关键履历 | 来源 |
|---|---|---|---|---|
| Craig A. Lampo | 56 | EVP（2026 起）兼 SVP & CFO（2015 起）；此前 VP & Controller（2004–2015）、Treasurer（2004–2006）；公司约 22 年 | Deloitte 高级审计经理（2002–2004）；Arthur Andersen（1993–2002） | DEF 14A 2026, p.29 |
| Luc Walter | 67 | President, Harsh Environment Solutions Division（2022 起）；SVP（2004–2021）；公司约 **42 年** | 历任国际军工/航空航天运营集团 GM | DEF 14A 2026, p.30 |
| William J. Doherty | 61 | President, Communications Solutions Division（2022 起）；SVP（2018–2021）；公司约 23 年 | 背板连接器、高速产品部门 GM；随 Teradyne 连接系统部门 2005 年被并购加入 | DEF 14A 2026, p.31 |
| Peter J. Straub | 58 | President, Interconnect and Sensor Systems Division（2024-01-01 起）；公司约 30 年 | 2013 年随 GE Advanced Sensors 收购加入 | DEF 14A 2026, p.29 |
| Lance E. D'Amico | 57 | EVP、Secretary & General Counsel（2016 起）；公司约 10 年 | UTi Worldwide 总法律顾问；Cravath 律师 | DEF 14A 2026, p.29 |
| David M. Silverman | 48 | EVP（2026 起）、SVP Human Resources（2019 起）；公司约 19 年 | 曾任 Amphenol Alden 运营单元 GM | DEF 14A 2026, p.29 |
| Michael R. Ivas | 55 | SVP（2026 起）、Corporate Controller（2015 起）；公司约 24 年 | PwC 审计 | DEF 14A 2026, p.29 |

事业部负责人年龄偏高（Walter 67、Doherty 61、Straub 58）是继任链条上需要关注的客观事实（见 §4.4）。

### 1.4 高管薪酬结构：业绩指标是收入与 EPS，不是 ROIC 也不是 TSR

**薪酬三大件**（25 年未变，公司自述 "This core compensation structure has not changed in more than 25 years"）：

1. 基本工资；
2. 年度管理激励计划（Management Incentive Plan，现金）；
3. 年度股票期权（**20%/年、5 年匀速归属**，行权价 = 授予日收盘价）；
4. 保险与退休（DC SERP 等，养老金自 2006-12-31 起冻结）。

**2025 年奖金考核指标（关键）**

| 对象 | 100% 目标的量化指标 | 200% 上限所需 | 权重 |
|---|---|---|---|
| CEO 与 CFO（总部职能） | 公司**收入增速 7%** + 公司**调整后稀释 EPS 增速 11%** | 收入 ≥17.5% 且 调整后 EPS ≥27.5% | 各 50% |
| 事业部总裁（Walter/Doherty/Straub） | **事业部收入增速 7%** + **事业部营业利润增速 11%**（并按营业利润预算调整） | 收入 ≥17.5% 且 营业利润 ≥27.5% | 各 50% |

- 硬约束："As a general rule, no incentive plan payment is made to employees with Company-wide responsibilities if Adjusted Diluted EPS declines year-over-year."
- 公司对指标选择的原话："The Company continues to believe that the key drivers to generating shareholder value are revenue growth, operating income growth and EPS growth."
- **没有** ROIC / ROE / 相对 TSR / FCF 作为奖金考核指标；现金流、资产负债表管理只出现在"定性调整因子"清单里。
- 来源：DEF 14A 2026，Annual Cash Incentive Plans 与 2025 Management Incentive Plan Determination 章节。

**2025 年实际薪酬（Summary Compensation Table，美元）**

| 高管 | 工资 | 期权授予日公允价值 | 年度奖金 | 其他 | 合计 |
|---|---:|---:|---:|---:|---:|
| R.A. Norwitt（CEO） | 1,565,000 | 14,649,006 | 5,634,000 | 493,082 | **22,351,288** |
| C.A. Lampo（CFO） | 730,000 | 4,195,103 | 1,460,000 | 137,924 | **6,526,027** |
| L. Walter（Harsh Environment） | 815,000 | 3,570,760 | 1,304,000 | 139,680 | **5,831,540** |
| W.J. Doherty（Communications） | 750,000 | 3,570,760 | 1,200,000 | 136,809 | **5,657,569** |
| P.J. Straub（Interconnect & Sensor） | 600,000 | 3,570,760 | 912,000 | 87,986 | **5,170,746** |

- CEO 2024 年合计 $17,156,750、2023 年 $10,944,707（同一张表）。
- CEO 奖金公式：$1,565,000 × 180% × 200% = **$5,634,000**，为计划上限（2025 年量化乘数 200%）。
- 2025-05 授予 CEO 602,344 份期权，行权价 **$86.88**（拆股前），授予日价值 $14,649,006。
- 2026 年 1 月：CEO 基本工资 +5.4% 至 $1,650,000，奖金目标比例由 180% 提高到 200%；CFO 工资 +13% 至 $825,000，目标比例 100%→110%。
- CEO 薪酬比（SEC 口径）：全球中位数员工 **1,188:1**；美国中位数员工 **335:1**。

### 1.5 CEO 薪酬与股东回报的挂钩方式（按 SEC Pay Versus Performance 表）

| 年份 | CEO 薪酬表合计 | CEO "实际支付薪酬"(CAP) | 公司 TSR 指数($100) | 同业指数 | 净销售额($M) | GAAP 稀释 EPS |
|---|---:|---:|---:|---:|---:|---:|
| 2021 | 13,092,697 | 51,014,697 | 134.93 | 125.35 | 10,876 | 1.26 |
| 2022 | 13,955,683 | **-15,652,877** | 118.78 | 103.42 | 12,623 | 1.53 |
| 2023 | 10,944,707 | 31,137,666 | 156.17 | 132.15 | 12,555 | 1.55 |
| 2024 | 17,156,750 | 63,396,927 | 220.64 | 176.57 | 15,223 | 1.92 |
| 2025 | 22,351,288 | **141,580,126** | 432.58 | 236.57 | 23,095 | 3.34 |

- **挂钩机制是"间接"的**：期权价值随股价，加上 CEO 强制持股要求（**≥6 倍基本工资**；CFO ≥3 倍；非员工董事 ≥5 倍年度现金津贴）。
- **不是"直接"挂钩**：奖金公式中没有 TSR 或 ROIC 门槛；2022 年 CAP 为负（$-15.65M）而现金奖金照发的情形说明下行保护主要来自股权而非现金薪酬。
- 公司对 CEO 期权授予理由的原话："In granting this award to Mr. Norwitt, the Committee considered the Company's ongoing substantial growth in the scale and complexity of the Company during Mr. Norwitt's tenure as CEO as well as the importance of closely aligning Mr. Norwitt's interests with those of the Company's stockholders."
- 2025 年股东"薪酬话语权"（say-on-pay）赞成率 **>91%**（2024 年年度会议亦有 >91%）。

---

## 2. 股权与利益一致性

### 2.1 股本结构：单一类别，经济权益 = 投票权

- 公司仅有一类普通股（Class A Common Stock，$0.001 面值），**无 AB 股、无超级投票权、无 VIE**（10-K FY2025 封面 + 章程描述）。
- 流通在外：2026-01-31 为 **1,229,214,930 股**（XBRL `dei:EntityCommonStockSharesOutstanding`）；2026-10-27 为 2,469,261,188 股（2026-09-02 完成 2:1 拆股后）。
- 结论：**不存在经济权益与投票权的分离**，下文持股比例同时等于投票权比例（期权除外，期权未行权前无投票权）。

### 2.2 董事与高管合计持股

| 项目 | 股数 | 占流通股 |
|---|---:|---:|
| 全部董事与高管（16 人，合计） | 17,469,159 | **1.42%** |
| 其中：R.A. Norwitt（CEO） | 8,219,557（受益持有，含期权） | **0.67%** |
| Norwitt 真实持股（直接 1,931,475 + 信托 864,177） | 2,795,652 | **0.23%** |
| Norwitt 可行权期权（60 天内） | 5,423,905 | 0.44%（若全部行权） |
| 非员工董事合计（8 人，含 2026 年退任的 Loeffler） | 1,665,146 | 0.14% |
| 其中 M.H. Loeffler（2026 年退任董事长） | 1,335,506 | 0.11% |

- 持股基准日 2026-03-23，比例按 1,229,214,930 股计算（本文复算）。
- 董事持股：Livingston 138,080、Falck 94,794、Wolff 41,154、Lane 24,846、Altobello 18,842、Singh 11,376、Lamba 548。
- 来源：DEF 14A 2026, "Security Ownership of Directors and Executive Officers", p.5。

### 2.3 近 24 个月内部人交易（Form 4 逐笔汇总，2024-12-01 至 2026-11-30）

- **样本**：EDGAR 上该窗口内 **86 份 Form 4**（不含 4/A），共解析 **227 笔**交易；16 名申报人。
- **汇总结果**：

| 交易类型 | 笔数 | 股数 | 金额 |
|---|---:|---:|---:|
| 公开市场卖出（Code S） | 52 | **9,151,606** | **约 $990.7M**（均价约 $108.25） |
| 公开市场买入（Code P） | **1** | **10,000** | **约 $1.285M** |
| 期权行权（Code M） | 55（普通股与衍生品各一条记录，共 110 条） | 9,381,106 | 行权成本约 $203.6M |
| 授予（Code A） | 31 | — | — |
| 赠与（Code G） | 32 | 未逐笔折算（含重复记录） | — |
| **净买入/卖出** | — | — | **净卖出约 $989M** |

- **按人拆解（卖出）**：

| 内部人 | 卖出笔数 | 卖出股数 | 卖出金额 |
|---|---:|---:|---:|
| R.A. Norwitt（CEO） | 9 | 4,224,788 | **$436.7M** |
| C.A. Lampo（CFO） | 7 | 1,231,200 | $146.9M |
| L. Walter | 5 | 1,041,118 | $104.9M |
| W.J. Doherty | 8 | 772,000 | $79.4M |
| L.E. D'Amico | 10 | 705,000 | $79.1M |
| D.M. Silverman | 6 | 627,500 | $72.4M |
| M.R. Ivas | 4 | 330,000 | $42.8M |
| P.J. Straub | 3 | 220,000 | $28.5M |

- **唯一一笔公开市场买入**：董事 Robert A. Livingston，2026-02-05，10,000 股，成交价 **$128.508**。
- **Norwitt 卖出明细（价格区间 $75.73–$162.27，均价 $103.36）**：

| 日期 | 股数 | 价格 |
|---|---:|---:|
| 2025-04-25 | 2,000,000 | $75.73 |
| 2026-02-12 | 93,052 | $147.17 |
| 2026-02-12 | 515,281 | $147.27 |
| 2026-05-01 | 61,072 | $143.90 |
| 2026-05-04 | 52,203 | $142.04 |
| 2026-05-05 | 17,500 | $143.21 |
| 2026-07-31 | 186,104 | $162.27 |
| 2026-07-31 | 500,000 | $161.57 |
| 2026-11-02 | 799,576 | $82.48（拆股后，约合 $164.96 拆股前） |

- **模式判断（事实层面）**：几乎所有卖出都紧跟期权行权（Code M → S），属于"行权即卖"的常规变现；2026-07-31 与 2026-11-02 两笔大额卖出发生在股价历史高位区。**近 24 个月无任何高管公开市场增持**。
- **EDGAR 检索路径**：
 - 公司全部 Form 4 列表：`https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000820313&type=4&dateb=&owner=include&count=100`
 - 内部人持仓全景（按申报人）：`https://www.sec.gov/cgi-bin/own-disp?action=getowner&CIK=0000820313`
 - 单份文件 XML 路径格式：`https://www.sec.gov/Archives/edgar/data/820313/{accession_no_dashes}/{primary_doc}.xml`

### 2.4 大股东

| 股东 | 股数 | 占比 | 备注（申报口径） |
|---|---:|---:|---|
| The Vanguard Group | 125,227,087 | **10.2%** | 基于 2025-10-30 的 13G/A；**2026-03-26 已申报因内部重组不再视为受益所有人**，股份将分散至 Vanguard Capital Management / Vanguard Portfolio Management |
| BlackRock, Inc. | 97,700,524 | **8.0%** | 基于 2024-01-25 的 13G/A（唯一投票权 89,513,826 股） |
| FMR LLC（Fidelity） | 86,361,390 | **7.0%** | 基于 2026-02-05 的 13G/A（唯一投票权 77,882,504 股） |

- 前三大机构合计约 **25%**，均为被动/资产管理机构，无战略股东、无家族控股股东。
- 来源：DEF 14A 2026, "Beneficial Ownership" 表及脚注。

---

## 3. 资本配置

### 3.1 十年并购：数量与金额

| 年份 | 并购数量 | 披露投入金额 | 代表交易 | 来源 |
|---|---:|---:|---|---|
| 2016 | 5 | 约 $1.3B | FCI Asia（$1.2B，当时史上最大） | 10-K FY2016 |
| 2017 | 5（含 7 个业务） | $266M | — | 10-K FY2018 |
| 2018 | 3 | $159M | — | 10-K FY2018 |
| 2019 | 9 | $937M | SSI Controls（约 $400M，2019-01） | 10-K FY2018/FY2020 |
| 2020 | 2 | $50M | 宣布以 $1.7B 收购 MTS | 10-K FY2020 |
| 2021 | 7 | 约 $1.5B（净，扣除 MTS Test & Simulation 剥离所得） | MTS Sensors（2021-04）、Halo（2021-12） | 10-K FY2021 |
| 2022 | 2 | $288M | — | 10-K FY2022 |
| 2023 | 10 | $970M | — | 10-K FY2023 |
| 2024 | 2 | $2,156.4M | Carlisle Interconnect Technologies（CIT，$1,995.3M，2024-05-21 交割） | 10-K FY2024 |
| 2025 | 5 | $3,818.6M | Andrew（$2,022.7M，2025-01-31）、Trexon（$1,050.3M，2025-11-06） | 10-K FY2025, Note 11 |
| **2016–2025 合计** | **约 50 起** | **约 $11.4–11.5B**（各年披露加总） | | |
| 2026 年初至今 | 5 起（CommScope、Empire Electronics 已交割；AdvancedPCB、Dexgreen、Humanetics Sensors 已签约） | **CommScope CCS $10.5B**（2026-01-09）+ Empire Electronics（2026-09）+ AdvancedPCB / Dexgreen / Humanetics Sensors（已签约，四家合计约 $1.6B） | 8-K 2026-10-28；10-K FY2025, Note 15 |

- 现金流量表中"收购支付现金净额"2016–2025 合计 **$12,175M**（含跨年度支付），与上表口径略有差异。
- 十年并购投入（约 $11.5B）≈ 同期累计净利润 $17.15B 的 **0.67 倍**，也略高于同期"分红 + 回购"合计 **$10.38B**（分红 $3.93B + 回购 $6.45B）——**并购是第一顺位的资本用途**。

### 3.2 代表性交易的"回报证据"（公司未披露单笔 IRR/ROIC，只列可观察证据）

| 交易 | 价格 | 公司披露的可观察回报证据 | 局限 |
|---|---|---|---|
| **CommScope CCS（2026-01-09 交割）** | **$10.5B 现金**（史上最大） | 2026Q3 公司将 CCS 全年收入预期从 $4.6B 上调至 **$5.1B**，对 2026 年调整后 EPS 增厚从 $0.15 上调至 **$0.18**；称 "continued better-than-expected performance of the CommScope business" | 无单独利润/ROIC 披露；$10.5B/$5.1B ≈ **2.1x 市销率**（本文算术推算）；并购使 2026 年净利息费用从 $367.8M 升至约 $800M |
| **Andrew（OWN + DAS，2025-01-31）** | **$2,022.7M**（净现金，2024-07-18 签约） | 产生商誉 $874.0M + 可辨认无形资产 $800M；2025 年 Communications Networks 端市场收入增加 $1,374.3M，"driven primarily by contributions from acquisitions, in particular the acquisition of Andrew" | 无形资产按 12–15 年摊销、backlog 0.25 年，摊销压低账面回报；无独立分部利润 |
| **Trexon（2025-11-06）** | **$1,050.3M** | 商誉 $708.2M + 无形资产 $318M；国防市场高可靠互连能力 | 同上 |
| **CIT / Carlisle Interconnect（2024-05-21）** | **$1,995.3M** | 2025 年商用航空端市场收入 +$322.2M，"primarily due to contributions from acquisitions, in particular the CIT acquisition" | 同上 |
| **SSI Controls（2019-01）** | 约 **$400M** + 业绩对赌 | 公司称"expected to strengthen our customer base and product offerings in our automotive and industrial end markets"；SSI 落入 Interconnect & Sensor Systems | 无事后回报披露 |
| **MTS（2021-04 交割 Sensors 业务）** | 宣布 $1.7B | 2021 年以 $1.5B 净额完成 7 起收购（含 MTS Sensors、Halo）；**2021-12 将 MTS 的 Test & Simulation 业务剥离** | 一进一出，交易结构复杂；无净回报披露 |
| **FCI Asia（2016）** | 约 $1.2B | 当时史上最大；此后 IT datacom 成为公司最大增长引擎 | 无单笔回报披露 |
| **"ExaX"** | — | **数据不足**：EDGAR 全文检索（CIK 0000820313）对 "ExaX" 命中 **0 条**，公司 10-K/委托书中均无此名 | 疑为名称误记 |
| **"Andrew 2007"** | — | **数据不足**：公司文件中的 Andrew 交易为 2025 年（见上）。10-K 与 8-K 均无 2007 年 Andrew 交易记载 | 疑与 2007 年 CommScope 收购 Andrew Corp 混淆（该事件不属本公司文件范围） |

- **整体性证据（非单笔）**：在累计投入约 $115 亿并购的同时，复算 ROIC 未下滑（2018–2024 年 18.6%–21.3%），且 **从未计提商誉减值**——这是"并购未破坏资本回报"的间接证据，但不等于每笔交易都创造了价值。
- 会计口径提示：2025 年末商誉 $10,575.4M 占总资产 $36.2B 的 29%、占本文口径投入资本的 **59%**；若未来减值，将直接冲击账面 ROIC。

### 3.3 回购：规模、均价、时机

| 期间 | 金额 | 回购股数（当期报告口径） | 当期均价 | 折合当前股本口径* | 来源 |
|---|---:|---:|---:|---:|---|
| 2021 | $457.9M | 6.2M | 约 $73.9 | **约 $18.5** | 10-K FY2024 |
| 2022 | $730.5M | 9.9M | 约 $73.8 | **约 $18.5** | 10-K FY2024 |
| 2023 | $585.1M | 7.2M | 约 $81.3 | **约 $20.3** | 10-K FY2023/FY2024 |
| 2024 | $689.3M（2024 计划 $463.7M / 7.0M 股 + 2021 计划 $225.6M / 4.1M 股） | 11.1M | 约 $62.1 | **约 $31.1** | 10-K FY2024/FY2025 |
| 2025 | **$665.2M** | 7.4M | 约 **$89.9** | **约 $45.0** | 10-K FY2025 |
| 2025Q4 单季 | $171.3M | 1.3M | 约 **$131.5** | **约 $65.8** | 10-K FY2025；8-K 2026-01-28 |
| 2026-01 单月 | $44.2M | 0.3M | 约 **$147**（估算） | **约 $73.5** | 10-K FY2025 |
| 2026Q3 单季 | $245M | 3.0M | 约 **$81.7** | **约 $81.7** | 8-K 2026-10-28 |

\* 折算说明（本文推算）：2024-05-20 公告、2024 年实施的 2:1 拆股使 2024 年中之前的价格需 ÷2，2026-09-02 实施的 2:1 拆股再 ÷2；故 2021–2023 年"当期均价"÷4、2024–2026Q1÷2、2026Q3 不再调整，得到可比的"当前股本口径"。数据源：10-K FY2024（"On May 20, 2024, the Company announced ... a two-for-one split"）、8-K 2026-08-06。

- **授权**：2024-04-23 董事会批准 3 年 **$2.0B** 计划（至 2027-04-28）；截至 2026-02-01 剩余授权 $826.9M；公司预计 2026-12-31 前用完。**2026-10-27 董事会批准新的 3 年 $4.0B 计划，2027-01-01 生效**。
- **是否在高位回购**：按可比的"当前股本口径"，回购均价从 2021–2022 年的约 **$18.5** 一路抬升到 2025 年的约 $45、2026Q3 的约 **$81.7**，即在股价上涨过程中持续以越来越高的价格回购，**没有出现"越跌越买"的逆周期放量**；金额上 2022 年 $730M 是 2021–2025 年最高的一年（价格最低区），此后基本平稳在 $6–7 亿/年，2026 年才因完成 $2B 计划而回到季度 $245M 的节奏。
- **规模判断**：2025 年回购 $665M，仅相当于当年自由现金流 $4.4B 的 **15%**、净利润 $4,270M 的 16%；同期期权行权带来 $553M 现金且股本净增 1.4%（1,209.3M → 1,226.6M 股），**回购的首要功能更像对冲股权激励稀释，而非价值型资本返还**。
- 数据口径提示：公司在 2024 年与 2026 年各做一次 2:1 拆股，历史股数与均价在不同年报中的拆股调整基准不一致；上表"当期均价"保持各文件原始口径，"当前股本口径"为本文折算，仅作数量级参考。

### 3.4 分红政策与派息率

| 年份 | 支付股息 | 净利润 | 派息率（/净利润） | 季度股息（当时口径） |
|---|---:|---:|---:|---|
| 2023 | $500.6M | $1,928M | 26.0% | $0.11（Q4 起，自 $0.105 上调） |
| 2024 | $595.1M | $2,424M | 24.6% | $0.165（Q3 起，+50%） |
| 2025 | $802.2M | $4,270M | **18.8%** | $0.25（Q4 起，+51.5%） |
| 2026 | — | 指引调整后 EPS $2.82–2.84 | — | $0.125（拆股后）→ **$0.15**（2026-10-27 批准，+20%，2027-01-13 支付） |

- 2025 年自由现金流 $4.4B，派息 $802M ≈ FCF 的 **18%**；"资本返还股东"合计（回购+分红）2025 年近 **$15 亿**。
- 政策表述："While the Company currently expects a cash dividend to be paid in the future, future dividend payments remain within the discretion of the Board..."（10-K FY2025）
- 结论：**低派息率、连续大幅提息、以并购为先**的资本配置优先级清晰（并购 > 分红 > 回购）。

### 3.5 资本开支强度

| 年份 | 资本开支 | 占收入 |
|---|---:|---:|
| 2016 | $191M | 3.0% |
| 2017 | $227M | 3.2% |
| 2018 | $311M | 3.8% |
| 2019 | $295M | 3.6% |
| 2020 | $277M | 3.2% |
| 2021 | $360M | 3.3% |
| 2022 | $384M | 3.0% |
| 2023 | $373M | 3.0% |
| 2024 | $665M | 4.4% |
| 2025 | $997M（购置 PP&E $1,040.3M） | **4.3%** |

- 公司自述："Capital expenditures have historically been in the range of 3% to 4% of net sales."（10-K FY2025）
- 2024–2025 年 capex 强度从长期 3%–4% 上抬至 4.3%–4.4%；公司**未单独披露**"AI 产能投资"金额（**数据不足**），仅在 MD&A 中说明 IT datacom 收入 2025 年增加 $4,593.7M，源于 "continued acceleration in and strong demand for products used in next-generation AI-related applications"——即需求侧有明确披露，供给侧（专项产能资本开支）无拆分数据。

### 3.6 ROIC 十年趋势（本文复算）

**口径**：NOPAT = 营业利润 ×(1 − 当年有效税率)；投入资本 = 总债务（含一年内到期）+ 股东权益 − 现金及等价物；ROIC = NOPAT / 期初期末平均投入资本。数据源为 SEC XBRL companyfacts（10-K 口径）。若用 22% 固定税率替换当年有效税率，最后一列为"正常化 ROIC"。

| 年份 | 收入($M) | 营业利润率 | 有效税率 | NOPAT($M) | 投入资本($M) | ROIC | 正常化 ROIC |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2016 | 6,286 | 19.2% | 27.0% | 879 | 5,651 | 15.6% | 16.6% |
| 2017 | 7,011 | 20.4% | **51.1%** | 697 | 5,813 | 12.2% | **19.4%** |
| 2018 | 8,202 | 20.6% | 23.4% | 1,292 | 6,308 | 21.3% | 21.7% |
| 2019 | 8,225 | 19.7% | 22.2% | 1,260 | 7,246 | 18.6% | 18.6% |
| 2020 | 8,599 | 19.1% | 20.5% | 1,302 | 7,549 | 17.6% | 17.3% |
| 2021 | 10,876 | 19.4% | 20.6% | 1,672 | 9,905 | 19.2% | 18.8% |
| 2022 | 12,623 | 20.5% | 22.3% | 2,009 | 10,220 | 20.0% | 20.0% |
| 2023 | 12,555 | 20.4% | 20.7% | 2,029 | 11,209 | 18.9% | 18.6% |
| 2024 | 15,223 | 20.7% | 18.9% | 2,559 | 13,361 | 20.8% | 20.0% |
| 2025 | 23,095 | 25.4% | 23.1% | 4,511 | 17,784 | **29.0%** | 29.4% |

- **趋势**：2018–2024 年 ROIC 在 **18.6%–21.3%** 的窄区间波动，说明持续并购+TJCA 税改后税率下降（21% 左右）没有导致资本回报下滑；2025 年跳升至 29%，本文推断主要来自 Andrew/Trexon 并表后的收入杠杆与经营利润率提升（营业利润率 20.7%→25.4%），而非单位资本效率的独立改善——公司未披露能直接证实这一归因的拆分数据。
- **反面论据**：2025 年投入资本因并购与发债从 $13.4B 增至 $17.8B；CommScope $10.5B 在 2026 年才计入，若整合不及预期，2026 年 ROIC 将被摊薄。商誉已占投入资本 59%，账面 ROIC 对减值高度敏感。
- 交叉验证：本文 ROIC 与公司披露的"Adjusted Operating Margin"（2025 年 26.2%）方向一致，但分母口径为公司未披露的自建指标。

---

## 4. 继任安排与董事会

### 4.1 董事会结构（2026 年委托书口径）

| 项目 | 事实 |
|---|---|
| 董事人数 | 现 9 人；2026-05-21 年会选举 8 人（Loeffler 不再连任），年会后为 8 人 |
| 选举制度 | **每年改选全部董事**（非分类董事会），无争议选举采多数票制 |
| 独立性 | 除 Norwitt 外全部独立；年会后 7 名独立董事 + 1 名执行董事（Norwitt） |
| 董事长/CEO | 2026-05-21 起 **合并**：Norwitt 任 Chairman；Loeffler 退任前为董事长 |
| 首席独立董事 | **David P. Falck**（2013 年起董事、2016 年起 Presiding Director），2026 年起 Lead Independent Director |
| 委员会 | 审计：Altobello（主席）、Falck、Livingston、Wolff；薪酬：Livingston（主席）、Altobello、Falck、Singh；另有执行、财务、提名/公司治理委员会 |
| 出席率 | 除两名董事各缺席一次特别会议外，全部董事 2025 年出席率 100% |
| 董事薪酬 | 年度现金津贴 + 委员会主席费 + 年度限制性股票；Lead Independent Director 费用 2026 年由 $45,000 提至 $50,000；Norwitt 兼任董事长**不额外领取董事长费** |

- 董事提名与换届：公司称董事长交接是 "the result of robust succession planning and thoughtful deliberation by the full Board"。
- 潜在治理瑕疵（结构层面）：CEO 与董事长合一（Amphenol 历史上长期分设），削弱了单一制衡；但配有首席独立董事与全部独立的审计/薪酬委员会。

### 4.2 "家族影响"：SEC 文件中未发现

- **"Lappin" 检索结果**：EDGAR 全文检索（CIK 0000820313，覆盖 2001 年至今全部申报）对 "Lappin" **命中 0 条**；委托书、10-K、Form 4 中均无该姓氏的自然人、信托或关联方。
- **Norwitt 家族**：委托书披露 Norwitt 有 864,177 股由"其拥有唯一投票权的信托"持有（sole voting power），但**未披露任何家族成员为董事、高管或关联方**；其亲属未被列为受益所有人。
- **公司无家族控股股东**：前三大股东均为资产管理机构（Vanguard 10.2%、BlackRock 8.0%、FMR 7.0%）；董事与高管合计仅 1.42%。
- **历史沿革（二手来源，非公司申报文件，标注为待核实）**：公开资料记载 Amphenol 于 1987 年被 LPL Investment Group（DeGeorge 家族主导）以约 $4.3 亿收购、1991 年重新上市。该"家族"为 **DeGeorge**，并非 Lappin。**结论：以 SEC 一手文件为准，"Lappin 家族与 Amphenol 的关系"未发现任何证据；"家族影响"在现行治理中体现为 0，唯一可见的家族性因素是 Norwitt 的家族信托持股。**

### 4.3 关键人风险

| 维度 | 事实 | 风险判断依据 |
|---|---|---|
| 权力集中 | CEO + President + 2026 年起 Chairman；公司文化强调 "unique entrepreneurial culture" | 单一关键人依赖度高 |
| 任期 | CEO 17 年（2009 起），公司内 27 年；现年 56 岁 | 无公开的接班时间表，但年龄上继任压力不迫近 |
| 公开继任者 | **未披露**（委托书、10-K 均无 named successor 或 CEO 继任计划细节） | 数据不足 |
| 内部候选人池 | 公司未披露候选人安排。可观察事实：CFO Lampo（56 岁，2026 年升任 EVP）、三位事业部总裁（Doherty 61 / Walter 67 / Straub 58） | 事业部负责人年龄结构偏高 |
| 组织深度 | 约 **1,300 名**管理人员参与核心薪酬计划；公司自述为"扁平结构、各总经理对损益表与资产负债表负责" | 分散式组织降低单点依赖 |
| 激励机制 | 期权 5 年归属，CEO 强制持股 ≥6 倍工资，实际持股远超要求 | 留任经济动机强 |

- 10-K 治理披露：董事会"每季度例会审议关键人员变动，并至少每年与管理层讨论继任规划"。

### 4.4 董事会层面的其他观察

- 董事会稳定性高但换血慢：Falck（2013）、Livingston、Loeffler（长期董事长，2026 年退任）；2026 年新任董事 Sanjiv Lamba（2026-01 加入，2025 年未领董事薪酬）。
- 董事提名未披露年龄上限或强制退休政策（**数据不足**）。
- 审计委员会三名"财务专家"（Altobello、Wolff、Livingston），审计师为 Deloitte & Touche LLP（2026 年续聘议案）。

---

## 5. 争议与治理瑕疵

| 类别 | 结论 | 证据 |
|---|---|---|
| 会计问题 / 财报重述 | **未发现**。10-K Item 9 "Changes in and Disagreements with Accountants" 答 "None"；管理层与 Deloitte 均出具有效内部控制意见 | 10-K FY2025, Item 9/9A |
| 商誉减值历史 | **未发现**。XBRL `GoodwillImpairmentLoss` 2022–2025 年均为 0；10-K 明确 "Such evaluations to date have not resulted in the need to recognize an impairment"；商誉从 2016 年 $3,679M 增至 2025 年 $10,575M，从未减值 | 10-K FY2025；XBRL companyfacts |
| 无形资产减值 | **未发现**。`ImpairmentOfIntangibleAssetsExcludingGoodwill` 2021–2025 年均为 0 | XBRL |
| 重大诉讼 | **未发现重大诉讼**。10-K Item 3 引用 Note 14："the Company does not believe that the resolution of any existing legal or regulatory action is expected to have a material adverse effect" | 10-K FY2025, Item 3 & Note 14 |
| 监管处罚 / SEC 执法 | **未发现**。窗口内无 8-K Item 4.02（不追溯前期报表）、无 SEC 民事处罚或禁令类披露 | EDGAR 8-K 清单 2014–2026 |
| 环境事项 | 常规合规，公司称 "currently in substantial compliance"，成本不重大 | 10-K Item 1 / Note 14 |
| 税务争议 | 存在进行中的税务审计；2025 年末未确认税收利益（含罚息）**$311.7M**（2024 年 $209.7M），其中约 $108.9M 可能在 12 个月内因审计结束/时效届满而变化；2023 年有 $18.6M 税务审计结算的离散收益 | 10-K FY2025, 所得税附注 |
| 关联交易 | **未发现**。"No other related party transactions were identified during or subsequent to 2025 where the amount involved exceeded $120,000"；且有书面关联交易审查政策（不论金额均需报总法律顾问） | DEF 14A 2026, Certain Relationships and Related Party Transactions |
| 其他治理瑕疵 | ① 2026 年起 CEO/董事长合一；② 董事与高管合计持股仅 1.42%、内部人 24 个月净卖出约 $989M；③ 奖金指标不含 ROIC/TSR；④ CEO 薪酬比 1,188:1 | 见 §1、§2、§4 |

- 一次性事项（非治理瑕疵，但影响可比性）：2017Q4 因美国税改（TCJA）计提约 $400M 临时税负，导致 2017 年有效税率 51.1%、GAAP 稀释 EPS 降至 $2.06（2018 年 $3.85）。
- 交易结构类事项：2021 年以 $1.7B 收购 MTS 后，同年 12 月将 MTS 的 Test & Simulation 业务剥离，形成"一进一出"，公司披露 2021 年并购净投入 $1.5B。属资本配置动作，不构成治理瑕疵。

---

## 6. 管理层对资本配置的原话（英文原句 + 中文翻译）

> 说明：以下引文全部出自 SEC 一手文件（8-K 附件 99.1 新闻稿、DEF 14A、10-K），未使用电话会记录或第三方转述。

**（1）并购纪律与"成功的并购计划"（2026Q3 业绩稿，Norwitt）**
> "In turn, we have expanded our range of high-technology interconnect products, both through our organic innovation efforts as well as through our successful acquisition program. This expanded technology position coupled with our unique entrepreneurial culture has strengthened our competitive advantage."
>
> 中文：反过来，我们通过有机创新以及**成功的并购计划**，扩展了高科技互连产品组合。这种扩展后的技术地位，加上我们独特的创业文化，强化了我们的竞争优势。
>
> 来源：8-K 2026-10-28, EX-99.1

**（2）资本返还的执行方式（2026Q3 业绩稿）**
> "The Company continues to deploy its financial strength in a variety of ways to increase shareholder value. During the third quarter, the Company purchased 3.0 million shares of its common stock for $245 million and paid dividends of $308 million, resulting in total capital returned to shareholders of $553 million."
>
> 中文：公司继续以多种方式运用其财务实力来提升股东价值。第三季度，公司以 2.45 亿美元回购 300 万股普通股，并支付 3.08 亿美元股息，合计向股东返还资本 5.53 亿美元。
>
> 来源：8-K 2026-10-28, EX-99.1

**（3）回购计划的规模与时点（公司公告原文）**
> "The Company expects to complete all repurchases remaining under the existing three-year, $2 billion stock repurchase plan by December 31, 2026. On October 27, 2026, the Board of Directors approved a new three-year $4 billion stock repurchase plan which will become effective on January 1, 2027."
>
> 中文：公司预计将在 2026 年 12 月 31 日前完成现有三年期 20 亿美元回购计划的全部剩余回购。2026 年 10 月 27 日，董事会批准了新的三年期 40 亿美元回购计划，自 2027 年 1 月 1 日起生效。
>
> 来源：8-K 2026-10-28, EX-99.1

**（4）并购的战略逻辑（10-K 对 Andrew 交易的表述）**
> "The acquisition of Andrew provides a wide range of products, technologies and capabilities such as communications networks solutions, with advanced technologies in the area of base station antennas and related interconnect solutions, as well as distributed antenna systems, that are highly complementary to Amphenol's existing product portfolio for next-generation wireless networks."
>
> 中文：收购 Andrew 带来了广泛的产品、技术与能力，例如通信网络解决方案，包括基站天线及相关互连解决方案、分布式天线系统等先进技术，与安费诺面向下一代无线网络的现有产品组合高度互补。
>
> 来源：10-K FY2025, Item 1

**（5）对 AI 需求的表述（10-K MD&A，公司口径）**
> "Net sales to the IT datacom market increased approximately $4,593.7, as we experienced robust growth across a broad array of applications, in particular the continued acceleration in and strong demand for products used in next-generation AI-related applications, along with growth in networking equipment, servers, cloud storage and peripherals."
>
> 中文：面向 IT 数据通信市场的净销售额增加约 45.937 亿美元，因为我们在广泛的应用中实现了强劲增长，尤其是**下一代 AI 相关应用所用产品的持续加速与强劲需求**，同时网络设备、服务器、云存储与外围设备也在增长。
>
> 来源：10-K FY2025, Item 7

**（6）对"电子革命"与长期价值的判断（2025Q4 业绩稿，Norwitt）**
> "The revolution in electronics continues to accelerate, with new innovations creating exciting growth opportunities for Amphenol across each of our diversified end markets."
> "I am confident in the ability of our outstanding entrepreneurial management team to continue to dynamically adjust to changing market conditions, to capitalize on the wide array of growth opportunities that arise in all market cycles and to continue to generate sustainable long-term value."
>
> 中文：电子革命仍在加速，新的创新正在为我们每一个多元化终端市场创造令人兴奋的增长机会。我相信我们杰出的创业型管理团队有能力继续动态适应变化的市场环境，把握所有市场周期中出现的广泛增长机会，并持续创造可持续的长期价值。
>
> 来源：8-K 2026-01-28, EX-99.1

**（7）薪酬委员会对"什么创造股东价值"的表述（这是理解其激励设计的钥匙）**
> "The Company continues to believe that the key drivers to generating shareholder value are revenue growth, operating income growth and EPS growth."
>
> 中文：公司始终认为，**收入增长、营业利润增长与 EPS 增长**是创造股东价值的关键驱动因素。
>
> 来源：DEF 14A 2026, Compensation Discussion & Analysis

**（8）CEO 期权授予的理由（薪酬委员会）**
> "In granting this award to Mr. Norwitt, the Committee considered the Company's ongoing substantial growth in the scale and complexity of the Company during Mr. Norwitt's tenure as CEO as well as the importance of closely aligning Mr. Norwitt's interests with those of the Company's stockholders to generate long-term shareholder value."
>
> 中文：在向 Norwitt 先生授予该奖励时，委员会考虑了公司在其担任 CEO 期间规模与复杂度的持续大幅增长，以及将 Norwitt 先生的利益与公司股东利益紧密绑定、以创造长期股东价值的重要性。
>
> 来源：DEF 14A 2026, CEO Compensation

**（9）董事长/CEO 合并的理由（董事会）**
> "The Board's decision to combine the roles of Chairman and Chief Executive Officer under Mr. Norwitt reflects the Board's strong belief that he has demonstrated the leadership and strategic vision necessary to lead the Board and the Company."
>
> 中文：董事会决定将董事长与首席执行官的职责合并由 Norwitt 先生担任，反映了董事会坚定认为他已展现出领导董事会与公司所需的领导力与战略眼光。
>
> 来源：DEF 14A 2026, Leadership Structure

---

## 7. 数据缺口与检索路径

| 缺口 | 状态 | 说明 / 路径 |
|---|---|---|
| 单笔并购的 IRR / 投资回报 | **数据不足** | 公司未披露任何单笔交易的投后回报；只能以收入贡献、EPS 增厚、商誉/无形资产规模作替代证据 |
| "ExaX" 交易 | **数据不足** | EDGAR 全文检索 "ExaX" + CIK 0000820313 = 0 条 |
| "Andrew 2007" | **数据不足/疑似误记** | 公司文件中的 Andrew 为 2025-01-31 交割的 OWN+DAS 收购（$2,022.7M） |
| Lappin 家族关系 | **未发现** | EDGAR 全文检索 "Lappin" = 0 条（2001 年至今） |
| 历史回购精确均价 | **部分数据不足** | 2024/2026 两次 2:1 拆股导致年报股数口径不一致；仅 2025 年、2025Q4、2026-01、2026Q3 均价可精确对应 |
| CEO 继任时间表 | **数据不足** | 委托书与 10-K 均未披露 named successor |
| AI 专项资本开支金额 | **数据不足** | 公司只披露总 capex 与 IT datacom 收入增量 |
| 电话会/投资者日原文 | 未使用 | 本报告限定 SEC 一手文件；电话会记录非 SEC 申报，未采信 |

**Form 4 自主复核路径**（若需逐笔验证）：
1. 公司全部 Form 4 列表页：`https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000820313&type=4&owner=include&count=100`
2. 按内部人查看持仓与交易：`https://www.sec.gov/cgi-bin/own-disp?action=getowner&CIK=0000820313`
3. 单份 Form 4 的机器可读 XML：`https://www.sec.gov/Archives/edgar/data/820313/{accession_no_without_dashes}/{primary_document}.xml`
 （注意：列表页给出的 `primaryDocument` 可能带 `xslF345X05/` 前缀，那是渲染版本；取原始 XML 需去掉该前缀）
4. 本文口径：2024-12-01 至 2026-11-30 的 86 份 Form 4（不含 4/A），逐笔解析 `nonDerivativeTransaction` 与 `derivativeTransaction`。

---

## 8. 来源列表

**委托书（DEF 14A）**
1. DEF 14A，2026-04-08（2026 年年会） — https://www.sec.gov/Archives/edgar/data/820313/000110465926040688/tm261344-1_def14a.htm
2. DEF 14A，2025-04-04（用于对照薪酬与治理表述） — https://www.sec.gov/Archives/edgar/data/820313/000110465925032005/tm2427714-4_def14a.htm

**年报（Form 10-K）**
3. 10-K FY2025（2026-02-11） — https://www.sec.gov/Archives/edgar/data/820313/000110465926013549/aph-20251231x10k.htm
4. 10-K FY2024（2025-02-07） — https://www.sec.gov/Archives/edgar/data/820313/000155837025000714/aph-20241231x10k.htm
5. 10-K FY2023（2024-02-07） — https://www.sec.gov/Archives/edgar/data/820313/000155837024000866/aph-20231231x10k.htm
6. 10-K FY2022（2023-02-08） — https://www.sec.gov/Archives/edgar/data/820313/000155837023001036/aph-20221231x10k.htm
7. 10-K FY2021（2022-02-09） — https://www.sec.gov/Archives/edgar/data/820313/000155837022000961/aph-20211231x10k.htm
8. 10-K FY2020（2021-02-10） — https://www.sec.gov/Archives/edgar/data/820313/000155837021000881/aph-20201231x10k.htm
9. 10-K FY2018（2019-02-13） — https://www.sec.gov/Archives/edgar/data/820313/000155837019000636/aph-20181231x10k.htm
10. 10-K FY2016（2017-02-17） — https://www.sec.gov/Archives/edgar/data/820313/000155837017000659/aph-20161231x10k.htm

**8-K 与附件 99.1**
11. 8-K 2026-10-28（2026Q3 业绩、股息 +20%、新 $4B 回购计划、AI 需求表述） — https://www.sec.gov/Archives/edgar/data/820313/000110465926119421/aph-ex99d1.htm
12. 8-K 2026-08-06（2:1 拆股公告） — https://www.sec.gov/Archives/edgar/data/820313/000110465926091969/tm2622441d1_ex99-1.htm
13. 8-K 2026-07-29（2026Q2 业绩） — https://www.sec.gov/Archives/edgar/data/820313/000110465926087904/aph-20260729xex99d1.htm
14. 8-K 2026-04-29（2026Q1 业绩） — https://www.sec.gov/Archives/edgar/data/820313/000110465926050984/aph-20260429xex99d1.htm
15. 8-K 2026-01-28（2025Q4/全年业绩、$15 亿资本返还、CommScope 增厚指引） — https://www.sec.gov/Archives/edgar/data/820313/000110465926007259/aph-20260128xex99d1.htm

**内部人交易（Form 4）与结构化数据**
16. 公司 Form 4 全量列表（EDGAR） — https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000820313&type=4&owner=include&count=100
17. EDGAR 内部人持仓汇总 — https://www.sec.gov/cgi-bin/own-disp?action=getowner&CIK=0000820313
18. SEC XBRL companyfacts（APH） — https://data.sec.gov/api/xbrl/companyfacts/CIK0000820313.json
19. EDGAR Submissions API — https://data.sec.gov/submissions/CIK0000820313.json

**公司 IR**
20. Amphenol Investor Relations — https://investors.amphenol.com

**二手来源（仅用于"历史沿革"一条，已标注待核实）**
21. Amphenol 1987 年由 LPL Investment Group 收购的历史记载（Reference for Business） — https://www.referenceforbusiness.com/history2/94/Amphenol-Corporation.html

---

## 附：本文所用复算口径一览

| 指标 | 公式 | 数据来源 |
|---|---|---|
| Norwitt 持股比例 | 8,219,557 ÷ 1,229,214,930 = 0.669% | DEF 14A 2026 + XBRL dei |
| 董事高管合计比例 | 17,469,159 ÷ 1,229,214,930 = 1.42% | DEF 14A 2026 + XBRL dei |
| 内部人净卖出 | 卖出 $990.7M − 买入 $1.285M = $989.4M | 86 份 Form 4 解析 |
| ROIC | 营业利润×(1−有效税率) ÷ 平均(总债务+权益−现金) | XBRL companyfacts |
| 派息率 | 支付股息 ÷ 净利润 | XBRL + 10-K |
| 回购均价 | 回购金额 ÷ 回购股数（按所引年报口径） | 10-K FY2024/FY2025、8-K |
| CommScope 市销率 | $10.5B ÷ $5.1B ≈ 2.1x | 10-K FY2025 + 8-K 2026-10-28 |

*本文为研究记录，不构成投资建议。*

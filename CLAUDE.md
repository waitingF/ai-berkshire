# AI Berkshire — 项目指令

## 项目概述

基于 Claude Code 的价值投资研究 Skill 合集。四大师框架：巴菲特、芒格、段永平、李录。
GitHub: xbtlin/ai-berkshire

## 项目结构

```
skills/          — 投研 Skill 定义（.md），复制到 ~/.claude/commands/ 使用
tools/           — 辅助工具（financial_rigor.py 精确计算、twstock_data.py 台股FinMind取数）
reports/         — 投资研究报告输出
assets/          — 图片等静态资源
```

## 报告目录结构

所有报告按**公司名**建文件夹，公司相关的所有报告放在对应文件夹内：

```
reports/
├── AI产业研究/              — AI产业链全景研究（置顶）
│   ├── AI五层蛋糕-产业全景研究-20260605.md
│   └── AI五层蛋糕-公众号-20260605.md
├── 腾讯/                    — 腾讯所有研究报告
│   ├── 腾讯-research-20260408.md
│   ├── 腾讯-earnings-2025Q4.md
│   ├── 腾讯-management-20260409.md
│   └── 腾讯-thesis.md
├── 拼多多/                  — 拼多多所有研究报告
├── 泡泡玛特/                — 泡泡玛特所有研究报告
├── 核电-industry-20260409.md — 行业报告放根目录
├── AI产业研究/AI算力-funnel-20260509.md — AI 主题漏斗可归入 AI产业研究/
├── AI产业研究/AI-轮动判断-20260509.md — AI 主题综合判断可归入 AI产业研究/
├── 重点标的看板.md            — 历史重点标的总览（只读归档）
├── 标的跟踪表.md          — 历史买卖建议与复盘（只读归档）
├── daily-monitor/             — 当前每日价格与买入条件监控（公告与事件监控已移除）
├── trigger-scan/              — 历史触发扫描归档（不再更新、不再作为 Pages 活动入口）
├── portfolio-latest.md       — 组合报告放根目录
└── 多公司对比-checklist-20260408.md — 多公司报告放根目录
```

研究和复核标的时，将 `reports/重点标的看板.md` 和 `reports/标的跟踪表.md` 视为只读归档。新增价位和复检节点按每日监控规则登记。

## 每日监控（价格与买入条件）

- **数据源**：`data/triggers.json`（结构化触发区间 + 事件），设计见 `docs/2026-08-21-标的触发监控-design.md`
- **扫描**：`python3 tools/daily_monitor.py`；`--watch` 定点扫描，`--check` 只读校验
- **范围**：基于腾讯及 Yahoo Finance 行情核对价带，按各下行区间的 `buy_review` 和研究证据核验首笔条件，登记方法见 `skills/trigger-monitor.md`。保留原价格提醒。无自动公告采集、AI 判断、研报缺口检查和事件监控
- **自动任务**：沿用 GitHub Actions 与本机 launchd 配置；运行时间以各自配置为准
- **主动刷新**：直接运行 `python3 tools/daily_monitor.py`，不依赖 DeepSeek 或 SEC 凭证；Server酱通知仍使用 `SERVERCHAN_SENDKEY`
- **报告**：`reports/daily-monitor/daily-monitor-{YYYYMMDD}.md` + latest Markdown/JSON
- **状态**：`data/monitoring-state.json` 为机器状态，与人工配置 `data/triggers.json` 分离；只更新价格与行情健康度，已有公告、事件和研究状态保留
- **研究同步**：公司研究、决策、财报和投资逻辑复检定稿时，价带不变也按 `skills/trigger-monitor.md` 用 `tools/sync_buy_reviews.py` 逐市场写入并回查 `zones[].buy_review`。单独更新经营证据时保留定价链接，回复中交代未满足和待核实项。
- **登记规则**：研究报告产出**明确买卖/观望建议价位带或复检节点**时，必须登记到 `data/triggers.json`（新报告用 `/trigger-monitor` skill 协助登记：新增 zone/event 或新建 target），并更新 `updated` 字段；复检完成的事件标 `"done": true`。**未登记价格不在监控内；已登记事件仅供人工复核，当前每日监控不提醒事件**。改完先跑 `bash scripts/prepush-check.sh` 本地验证（零通知），确认后再提交。

## 报告命名规范

| Skill | 文件命名格式 | 示例 |
|------|---------|------|
| /investment-team | `reports/{公司名}/` 内含4个视角+最终报告 | `reports/拼多多/最终报告.md` |
| /investment-research | `reports/{公司名}/{公司名}-research-{YYYYMMDD}.md` | `reports/腾讯/腾讯-research-20260408.md` |
| /investment-checklist | 单公司：`reports/{公司名}/{公司名}-checklist-{YYYYMMDD}.md`；多公司对比放根目录 | `reports/腾讯/腾讯-checklist-20260408.md` |
| /industry-research | `{行业名}-industry-{YYYYMMDD}.md`（根目录） | `reports/核电-industry-20260409.md` |
| /industry-funnel | `{行业名}-funnel-{YYYYMMDD}.md`（行业/主题报告；AI 类可放 `AI产业研究/`） | `reports/AI产业研究/AI算力-funnel-20260509.md` |
| /private-company-research | `reports/{公司名}/{公司名}-private-{YYYYMMDD}.md` | `reports/字节跳动/字节跳动-private-20260408.md` |
| /earnings-review | `reports/{公司名}/{公司名}-earnings-{期间}.md` | `reports/腾讯/腾讯-earnings-2025Q4.md` |
| /earnings-team | `reports/{公司名}/` 内含4个大师视角+研究底稿+公众号文章+读者评审 | `reports/腾讯/腾讯-earnings-2025Q4.md`（公众号定稿） |
| /thesis-tracker | `reports/{公司名}/{公司名}-thesis.md`（长期维护） | `reports/腾讯/腾讯-thesis.md` |
| /daily-monitor | `reports/daily-monitor/daily-monitor-{YYYYMMDD}.md` + latest Markdown/JSON | `reports/daily-monitor/daily-monitor-20260825.md` |
| /portfolio-review | `portfolio-latest.md`（根目录，持续更新） | `reports/portfolio-latest.md` |
| /management-deep-dive | `reports/{公司名}/{公司名}-management-{YYYYMMDD}.md` | `reports/腾讯/腾讯-management-20260409.md` |

## /investment-team 文件结构

```
reports/{公司名}/
├── README.md                         — 研究框架概览+核心结论
├── 01-商业模式分析-段永平视角.md
├── 02-财务估值分析-巴菲特视角.md
├── 03-行业竞争分析-芒格视角.md
├── 04-风险管理层评估-李录视角.md
└── 最终报告.md                       — Team Lead 综合报告
```

## 投研分析核心原则（最高优先级）

- **客观、客观、客观**——所有投研分析必须基于事实和数据，严禁主观臆断
- 严格区分"事实"与"观点"：事实用数据支撑，观点必须明确标注为"观点"或"推测"
- **不预设立场**：不预设看多或看空，先摆数据、再推逻辑、最后得结论。结论必须从数据中自然推出
- 禁止使用"我认为"、"我觉得"、"显然"等主观表述，改用"数据显示"、"证据表明"、"根据XX来源"
- **呈现正反两面**：每个核心判断都必须附带反面论据（"但另一方面..."），让读者自己权衡
- 对不确定的事情诚实说"不确定"或"数据不足"，不要用推测填充确定性
- 所有skill（investment-team、investment-research、earnings-review等）在执行时都必须遵守以上原则

## 报告语言与风格

- 所有报告使用**中文**
- 风格：直接、犀利、不说废话
- 数据必须标注来源，关键数据至少2个来源交叉验证
- 估计值必须注明"估计"
- 评分使用★符号（★1-5），不含半星
- 穿插巴菲特/芒格/段永平/李录的语录点评

## GitHub 操作

- 本地克隆路径：`~/ai-berkshire/`
- 远程仓库：`https://github.com/xbtlin/ai-berkshire.git`
- 推送前先 `git pull --rebase origin main`（远程经常有新提交）
- commit message 用中文，描述清楚改了什么
- 不要推送中间过程文件（如 data_collection.md），只推最终报告

## 常用命令

```bash
# 手动整理报告后推送到 GitHub
cd ~/ai-berkshire
git add -- reports/xxx.md
python3 tools/reports_index.py
git add -- reports/_index/config.json reports/README.md reports/index.json README.md
git commit -m "添加xxx报告"
git pull --rebase origin main
git push origin main
```

```bash
# 只检查索引是否过期，不写盘（CI 也跑这条）
python3 tools/reports_index.py --check
```

## 注意事项

- 市值必须手算校验：股价 × 总股本，与报告市值对比
- 货币单位要明确（港币/人民币/美元/新台币），防止混淆
- PE/ROE等指标用 tools/financial_rigor.py 精确计算
- 台股数据用 tools/twstock_data.py（FinMind）获取，并按 skills/financial-data.md 台股章节交叉验证
- 报告写完后主动询问是否推送到GitHub
- Agent 定稿后执行 `python3 tools/reports_index.py --index-company-report <成品路径>` 或
  `--index-topic-report <成品路径>`，自动暂存指定成品、登记归属并刷新索引。手动整理报告时可用上面的命令。
- 新报告文件名带 `-YYYYMMDD` 后缀、正文首行写 `# 标题`，索引即可自动识别；
  需要覆盖时在文件头加 YAML front-matter（`title` / `date` / `type`），
  规范见 `reports/_index/README.md`
- 新专题由专题后置动作登记。筛选池目录在 `reports/_index/config.json` 的 `screens` 中维护。

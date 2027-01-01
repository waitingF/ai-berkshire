---
name: investment-decision
description: 对上市公司给出简短的最终投资决策和行动清单，核验决定动作的数据与估值，定稿后登记并验证价位和复核触发点。适用于只需要决策与行动条件的单标的研究或复核。
---

## Codex adapter note

This skill is generated from `skills/investment-decision.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# 投资决策与行动清单

对 $ARGUMENTS 中的标的执行以下流程。每个标的交付一份短报告。所有路径和命令以仓库根目录为基准。

## 1. 确认标的和当前证据

- 先运行 `date`，用当天作为查找最新资料的基准。按交易所、代码和中英文全称确认公司与交易证券，核对 ADR、本地股票、币种和报价单位。通过 `reports/` 和 `data/triggers.json` 的既有链接复用同一公司的报告目录及标的 ID。
- 优先看最近的决策依据、最新一期已披露财报及之后会改变结论的公告。旧报告用于定位原判断与待验证问题。首次覆盖时直接建立基线。取最新可核验行情，注明时点及收盘或盘中口径，并写明资料缺口。
- 同时上市的 A/H 股按同一公司覆盖两地证券，即使输入只给出其中一个代码。确认两地代码、股类和币种，核验同一交易日的两地报价，注明各自时点。使用不同日期的报价时，分别注明日期及比较限制。

## 2. 核验关键数据和估值

- 按 `skills/financial-data.md` 双源核验支撑结论的关键财务数据、股价、股本和市值。一手披露优先，按期间、股类、币种、单位和会计口径对齐。用 `tools/financial_rigor.py` 的 `cross-validate --tolerance 1`、`verify-market-cap` 和适用的 `verify-valuation` 验算。偏差超过 1% 时查原件并记录原因。关键数据缺失或冲突未解时给出「观望待核」及补证条件，暂缓依赖该数据的价格或仓位动作。
- 快速检查赚钱机制、护城河、管理层与资本配置、行业变化，找出最可能推翻本次结论的反证，并明确什么证据会改变动作。按决策需要取证。
- 给出行动价位时，选用适合公司的估值口径，用 `tools/financial_rigor.py` 复算基准和下行情景、现价的安全边际以及估值到行动价位的推导。记录可复算的关键参数和依据。十年折现按需启用。用到十年 IRR 或终值倍数时，按 `skills/investment-research-lite.md` 的十年折现规则用 `tools/terminal_value.py` 做参数审计和敏感性测试，定稿以最终参数重跑审计，并将十年结果用于仓位压力测试。
- 对 A/H 股分别推导 A 股（人民币元/股）和 H 股（港元/股）的价格评估区间，并用各自现价复算安全边际。可共用公司估值，按有来源及日期的汇率转换每股价值，说明影响行动边界的市场或股类假设。直接从一地行动价折算另一地时，须先验证两地适用相同估值和安全边际假设。

## 3. 写短报告并审计

写入 `reports/{既有或新建的公司目录}/{公司名}-decision-{YYYYMMDD}.md`。首行用一级标题，标题下标明交易所、代码、币种和数据截止日。正文只用「最终决策」和「行动清单」两个二级标题。

- **最终决策** — 先给「买入／观望／回避」，再写决定性依据、最大反证和会影响判断的数据缺口。已有覆盖时用一句话说明动作维持或变化的原因。把可核验的关键事实、来源链接和简短估值依据放在对应判断旁。
- **行动清单** — 分别写空仓者和持仓者当前怎么做，列出买入或加仓、减仓或退出的条件，以及何时复核、届时查什么。适用时写清市场、币种、价格边界、经营前提和可支持的仓位上限。已确认的财报日期与建议的人工复核日期分别标注。
- A/H 股报告的标题下列出两地代码，行动清单各列一行，分别给出价格区间上下限、对应动作及经营前提。「观望」或「回避」时，有估值支持的区间可用于复核。某一市场因关键证据缺失或旧估值前提失效而无法给出可靠区间时，仍须列出该市场并标明「暂不设价带」、具体原因及重新设定所需证据。

运行 `python3 tools/report_audit.py extract --report <报告路径> --seed <固定整数>`。把关键事实写成可抽取的简短键值行或 Markdown 表格，确保决定动作的事实逐项核验，即使未被抽中。对抽到的可核实事实填写两源核验值及来源，运行 `python3 tools/report_audit.py verdict --results '<核验结果 JSON>' --report <报告路径> --output-json`。把预测、估值参数和模型输出作为假设或推算复算。抽样混入这些项目时，记录排除原因。

准出要求审计返回 `PASS` 且 `total` 大于零，实际有效项均有双源核验，并已处理影响结论的偏差和警告。发现错误后修正并复核最终值。若可核实的数据不足以准出，只交付标注审计缺口的「观望待核」与补证清单，价格配置限于有完整估值及核验证据的定稿。将核验来源、审计覆盖范围和结果压缩到「最终决策」中，临时审计文件放在系统临时目录。

## 4. 登记并验证触发点

- 报告定稿后，按 `skills/trigger-monitor.md` 把有估值依据的行动价位登记到 `data/triggers.json` 的 `zones`，把明确日期的财报或人工复核节点登记到 `events`。待核报告可以登记已明确的人工复核节点。估值倍数写入说明。准出后将首笔前提、经营门槛和红线同步到 `zones[].buy_review`，价带不变也要按上述登记规则执行 `tools/sync_buy_reviews.py` 写入和回查。待核报告不得刷新通过状态。复用同标的 ID，核对相应市场、动作、附加条件及报告链接，保留有效记录并去重。
- 只有明确复核并继承旧区间时，才把旧区间作为本次价格依据。仅新增复核节点且已有价格依据时，将本次报告路径放在 `source` 或事件说明中，保留日报使用的价格依据链接。若定稿明确替代旧价格判断，按触发监控规则同步更新主报告链接、下行价带和上行警戒线。
- A/H 股沿用同一标的 ID，在 `codes` 核对两地代码，按 `market: A` 和 `market: H` 分别登记审计通过的价带。逐市场核对登记边界、币种、动作和报告依据，并核验日报中已登记的两地价带。暂不设价带的市场在报告和最终回复中交代原因，只有经本次复核仍有效的旧价带可以保留。
- 更新 `updated` 后，执行 `python3 tools/trigger_scanner.py --check` 和 `python3 tools/daily_monitor.py --check`。用临时状态及报告目录定点验证本标的，核对日报显示的下行价带和研究链接。在 `data/triggers.json` 中逐项核对动作、附加条件、上行警戒线以及财报与复核节点。

```bash
runtime_dir=$(mktemp -d)
python3 tools/daily_monitor.py --watch '<标的 ID>' \
  --state-file "$runtime_dir/state.json" \
  --report-dir "$runtime_dir/reports"
```

- 最终回复给出决策、行动、报告链接和触发点状态。「每日监控同步」按市场说明核验结果、未满足和待核实项或跳过原因，不增加短报告章节。若登记或验证失败，写清失败项和当前状态。

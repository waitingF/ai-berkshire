---
name: trigger-monitor
description: Use after company research, investment decisions, earnings or thesis reviews to sync operating evidence to daily monitoring, including unchanged price bands, and register price or event triggers.
---

## Codex adapter note

This skill is generated from `skills/trigger-monitor.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# 标的触发监控：价位登记 + 事件跟踪

研究开始时按代码和市场查 `data/triggers.json`，把现有价带、经营门槛、红线和证据缺口列入本次核对范围。公开报告定稿并通过适用的审计后，直接完成登记和验证，价格不变也要核对经营条件。

**核心原则：未登记价格不在监控内；事件登记仅供人工复核，当前每日监控不自动扫描或提醒事件。**

## 价带与监控主索引同源

- 切换监控主报告时，同时核对并更新该标的的 `zones`、`action`、`note` 和上行警戒线，使日报链接与实际监控条件一致。`source` 写明价格依据报告、日期及替代关系。
- 每日监控的标的链接可展示公司索引中日期更新的研究，独立于定价依据。定价主索引采用最新包含明确价带的公司研究或财报精读。无新价带的财报、Checklist、复检等只更新经营证据时，把路径放在 `buy_review.evidence_report`，保留定价用的 `links`、`source`、价格与动作。
- 最新财报若明确延续原方案或要求进入其引用的原研究带，可以继承该区间；`links` 保留被引用报告，`source` 和 `note` 交代数值出处及最新经营前提。
- 定稿明确撤销原定价方案且没有替代或继承区间时，保留报告和人工复核记录，令 `zones` 为空。PE/PS 条件只记入说明，不猜测静态价格。
- 上行警戒采用报告明确给出的价格复核阈值；旧线没有新报告依据时停用，不能把模型乐观目标价临时改成卖出线。

## 何时登记（强制时机）

| 时机 | 动作 |
|------|------|
| 研究报告产出时 | 含**明确买卖/观望价位带**或**复检节点** → 立即登记 |
| 公司研究、投资决策、财报或投资逻辑复检定稿 | 对所有下行价带逐项同步 `zones[].buy_review`，含原先只有备注的价带。仅对实际完成的对应事件标 `"done": true` |
| 多公司或专题定稿 | 对给出具体行动价位或核实了公司级必要条件的标的逐家执行。跳过仅列名、排名、行业判断的公司 |
| 人工复核 | 根据研究报告核对 `data/triggers.json` 并补漏登记 |
| 价位带修正 | 直接改 JSON 后跑 `--check` |

无下行价带且本次没有明确价位时，保留已有记录，只登记明确节点。仅有 PE/PS 倍数不推算股价。草稿、未通过审计、历史对比、纯筛选、传闻、私有组合或用户指定仅本地的材料不能更新公开经营核验。

## 如何登记（改 data/triggers.json）

**先查重，再修改**：按交易所及股票代码查找 `targets`，再用公司中文/英文全称、`source` 和 `links` 中的既有报告核对同一公司；ADR 与本地上市证券也要核实归属。若已有同标的 target，沿用其 `id` 和 `name`，在该条内维护代码、去重后的报告链接、价位带和事件，保留仍有效的历史记录及已完成事件。若因中英文命名已有重复 target，合并到同一条，修复引用后删除重复项；遵守下方同市场价位带约束。只有确认没有现有 target 时才新建，不能仅因报告目录或输入语言不同就建第二条。报告链接应指向复用后的同标的目录，并确认文件存在。

### ① 给已有标的加价位带（zones）

```json
"zones": [
  {"label": "加仓带", "dir": "range", "low": 400, "high": 430,
   "market": "H", "action": "评估加仓",
   "note": "仅当红线未触或Q3证实FCF转正+AI回收"}
]
```

- `dir`：`below`（价格 ≤ high 触发）/ `range`（价格进入区间或低于 low，统一在价格 ≤ high 时触发）/ `above`（价格 ≥ low 触发 `WARN`）
- `market`：必须对应 `codes` 里的键（A/H/US/KR/JP/FR/UK/SE/NL/DE/AU/TW），否则 `--check` 报错。海外本地行情使用 `yahoo:` 代码，例如 `"UK": "yahoo:CHG.L"`；币种和后缀约束见 [每日监控](daily-monitor.md) 的“行情市场与计价”。
- `action`：报告稳健结论（买入/分批/观望/回避）；`note`：触发附加条件（红线、前提）

同一标的、同一市场的组合约束：

- 下行评估条件只能有一个：`below` 或 `range` 二选一；`range` 必须同时提供 `low/high`。
- 可以额外登记一个 `above` 估值警戒线，用于“不追高/复核仓位”，触发状态为 `WARN`，不代表卖出。
- 同时存在下行评估条件和 `above` 时，必须满足 `above.low > 下行条件.high`，避免同一价格同时触发相反含义。
- 允许：`below`、`range`、`above`、`below + above`、`range + above`。
- 禁止：`below + range`、多个 `above`、`below + range + above`、上下条件重叠。

```json
"zones": [
  {"label": "研究性分批评估带", "dir": "range", "low": 80, "high": 90,
   "market": "US", "action": "分批评估", "note": "仍须核验经营条件"},
  {"label": "估值警戒线", "dir": "above", "low": 120,
   "market": "US", "action": "不追高，复核仓位", "note": "仅为研究警戒"}
]
```

### 价带的经营等条件（buy_review）

从定稿的买入前提、硬性否决项及原价带的 `note` 提取必要条件，逐一核对原清单，不因新报告漏提而删项。仅有研究观察区间时用 `review`。没有可验证的必要条件时登记「首笔前提待明确」为 `pending`，写明缺口。各市场独立核对。下例为写入后的价带。

```json
{
  "label": "条件评估带", "market": "US", "dir": "range", "low": 10, "high": 16,
  "action": "核验后评估首笔", "note": "12 美元以上仅复核，跌破 10 美元先重估。",
  "buy_review": {
    "scope": "entry", "entry_high": 12,
    "evidence_report": "reports/示例/示例-earnings-2026Q3.md",
    "as_of": "2026-11-27", "valid_until": "2027-02-25",
    "checks": [
      {"label": "毛利率", "op": ">=", "threshold": 36, "unit": "%", "actual": 37.31, "evidence": "2026Q3"},
      {"label": "游戏收入同比恢复", "status": "fail", "evidence": "2026Q3 同比下降 6.51%"},
      {"label": "现金流与付款健康", "status": "pending", "evidence": "缺完整现金流和付款明细"}
    ]
  }
}
```

- `scope` 用 `entry` 表示首笔条件，`review` 表示仅触发研究复核，`add` 表示所列条件只适用于加仓。后两类不会进入「全部满足」。若首笔区间更窄，按报告填 `entry_low` 和／或 `entry_high`（含边界），保留原价格提醒。例：54 美元以下复核、42–46 美元才评估首笔时，保留 `below` 的 54 美元上限，首笔下限填 42、上限填 46。不要把加仓门槛、风险承受能力或仓位建议当成已经通过的首笔条件。
- `as_of` 取 `evidence_report` 的核验日期，不早于定价报告。旧清单未指定该字段时仍按最新定价报告核对。`valid_until` 为最后有效日（含），按最早需复查的条件确定。沿用仍有效的旧证据须标明原出处和期间，不得借本次更新延长其有效期。无法重新证实、口径变动或已经过期的项目改为待核实，不沿用通过结论。
- `checks` 必须非空，逐项填 `label` 和 `evidence`。同口径数值填 `op`（`>`、`>=`、`<`、`<=`）、`threshold`、`unit`、`actual`，百分数用 36 表示 36%。缺实绩填 `null`，勿用预测、累计数或相近指标替代。定性或多期条件填 `status`（`pass`、`fail`、`pending`），在依据中写明期间、观测结果或缺口。连续期数不足时不能判为通过。
- 表中显示已通过项数和总项数。只要有明确失败项即未满足。其余存在未知项时为待核实。未登记清单的旧区间展示原研究备注，不能将自由文本作为通过依据。保持价格通知和机器状态独立。

### 定稿后执行研究同步（必须）

1. 先按上述规则处理明确变动的价位、链接和事件。核对公开定稿路径位于 `reports/`，正文能识别公司名、标的 ID 或行情代码，并标明实际的 `研究日期：YYYY-MM-DD` 或 `最新追踪更新：YYYY-MM-DD`。期间名、下次复检日和运行日不能替代核验日期。
2. 对有下行价带的公司，由本次研究的执行者按定稿整理临时 JSON 并完成同步，无需用户另行调用登记 Skill。键覆盖该标的全部下行市场，值为上例 `buy_review` 去掉自动写入的 `as_of` 和 `evidence_report`，例如 `{"US":{"scope":"review","valid_until":"2027-02-25","checks":[{"label":"现金流转正","status":"pending","evidence":"缺本季现金流量表"}]}}`。不要把临时文件写进报告或仓库。
3. 在仓库根目录设置 `target_id` 为现有 ID、`report` 为定稿相对路径、`reviews` 为该临时文件路径。主线程逐家公司执行，先写入后只读回查。若已同步到同一定稿且逐项一致，可只回查。

```bash
python3 tools/sync_buy_reviews.py --target "$target_id" --report "$report" --apply "$reviews"
python3 tools/sync_buy_reviews.py --target "$target_id" --report "$report"
```

工具只写该标的各下行价带的核验对象及文件级 `updated`，不提取报告文本中的判断。仅当定稿明确改变门槛、适用范围或首笔边界，核对依据后才在写入命令加 `--replace-rules`。不因校验失败而放宽门槛。失败时修正再复查，未解决须报告原因。

4. 完成下方「改完必做」。在最终回复的「每日监控同步」中逐市场列出价带变化、核验日期、通过数/总数、未满足和待核实项及校验结果。无适用价带或未通过准出时交代跳过原因。区分本地登记和页面发布，行情不可用时只报告经营核验。

### ② 加/改事件（events）

```json
"events": [
  {"date": "2026-09-30", "type": "财报", "label": "2026Q3财报",
   "note": "盯Q3 FCF转正、AI预付款回收", "market": "H"}
]
```

- 处理完 → 加 `"done": true`；演变成新周期事件 → 另加新事件

### ③ 新标的全新建 target

```json
{"id": "新标的", "name": "xx", "group": "重点",
 "codes": {"H": "hk0xxxx"}, "source": "来源",
 "links": [...], "zones": [...], "events": [...]}
```

### 改完必做

1. 更新文件顶部 `"updated": "YYYY-MM-DD"`
2. 执行 `python3 tools/trigger_scanner.py --check` 和 `python3 tools/daily_monitor.py --check`，确认配置与机器状态合法
3. 用临时状态与报告目录定点验证，避免污染正式运行状态：

```bash
runtime_dir=$(mktemp -d)
python3 tools/daily_monitor.py --watch "$target_id" \
  --state-file "$runtime_dir/state.json" \
  --report-dir "$runtime_dir/reports"
```

对照定稿核对临时 Markdown 和 JSON 的定价链接、经营核验链接、各市场的价格边界及 `metadata.buy_review` 逐项状态和最终结果。不能把价格触发或经营条件单独通过说成全部满足。

## 每日扫描与提醒

- **扫描**：`python3 tools/daily_monitor.py`（主动刷新 `reports/daily-monitor/` 中的日期报告与 latest Markdown/JSON，运行价格监控并按已登记研究核对买入条件）
- **GitHub Actions**：`.github/workflows/daily-monitor.yml` 按 workflow 中的工作日配置运行；只通知价格状态与行情源健康度变化，未配置 `SERVERCHAN_SENDKEY` 则跳过通知

## 提交前本地预检

任何涉及 `data/triggers.json` 或扫描器的改动，push 前必须：

```bash
bash scripts/prepush-check.sh
```

流程保留旧扫描器结构校验，并验证统一每日监控的价格状态兼容性。任一步失败即终止。**预检通过 ≠ 已提交**，需用户确认后再 commit + push（先 `git pull --rebase origin main`）。

## 边界

- 触发只表示价位到达，**不代表买入信号**：是否建仓以对应 thesis/研究报告的红线与条件为准（`note` 字段带出）。
- 当前每日监控使用腾讯与 Yahoo Finance 本地市场行情快照，休市时展示最近交易时点；Yahoo 行情可能延迟。价格保留当地币种（GBp 为便士），不自动换汇或替换为 ADR。旧 `trigger_scanner.py` 扫描仅用于兼容预检，活动行情入口为 `daily_monitor.py`。

*本监控用于学习研究跟踪，不构成投资建议。*

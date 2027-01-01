---
name: daily-monitor
description: Use when the user asks to refresh, validate, interpret, troubleshoot, or configure the repository's daily price and buy-condition monitoring workflow.
---

## Codex adapter note

This skill is generated from `skills/daily-monitor.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# 每日监控：价格监控

对 `$ARGUMENTS` 执行价格监控。输入为 `data/triggers.json` 中的价格区间、经营等条件及研究证据和腾讯 / Yahoo Finance 行情快照；结果用于研究复核，不构成买卖或仓位结论。

## 执行契约

1. 先运行 `date`，以 Asia/Shanghai 当日为数据截止日。
2. 先只读校验：`python3 tools/daily_monitor.py --check`。
3. 主动刷新：`python3 tools/daily_monitor.py`；该命令直接更新日期报告、latest Markdown/JSON 和价格机器状态，无需 AI 或公告源凭证。
4. 读取 `reports/daily-monitor/daily-monitor-latest.md` 与同名 JSON；页面展示所有已登记标的的 `价格监控`，包含价格区间、现价、距边界、状态、币种、行情时间、行情源和已登记本地研究链接。同一标的多个价格区间分别展示；未登记有效价格区间的标的展示行情、标注未评级。
5. 解释 P0/P1/P2 和行情源健康度。达到区间只触发研究复核，不能自动改变 thesis、人工登记或组合。

## 买入条件核验

- 先筛「价格符合」，查看现价在闭区间内或不高于单边上限的标的。P0 也包含跌破下沿的标的，这些记录要先复核，不进入「价格符合」。
- 展开「经营等条件」查看已通过项数、逐项结果、实绩、依据及有效期。经营等数据来自 [触发点登记](trigger-monitor.md) 的 `zones[].buy_review`，每日按原规则重算已登记数据和已同步的专项证据，不自动拉取财报。没有清单的旧价带保留原备注并显示待核实。
- 「全部满足」要求在首笔范围内（包括较窄的 `entry_low`、`entry_high`）、核验日期与依据报告一致且不早于定价报告、核验未过期且所有必要条件通过。仅作研究复核或仅适用于加仓的条件不会进入该筛选。行情异常、经营条件待核实或过期时不能作通过判断。
- 标的链接按研究日期比较已登记报告与 `reports/index.json` 中公司分组与标的 ID 或名称一致的成品。只取明确日期或文件名日期，同日优先保留登记链接。定价与展示不同时，核验明细另列定价依据，核验仍按定价报告和经营证据计算。
- 经营核验可单独引用财报或复检定稿 `evidence_report`，不改变价格依据。没有单列报告时，沿用定价报告日期。发现缺口请在研究定稿时按 `skills/trigger-monitor.md` 同步，日报不回写清单。
- JSON 逐条查看 `metadata.buy_review` 下的 `price_status`、`checks`、`conditions_status` 和 `result`，只有 `result=pass` 表示首笔条件全部满足。条件变化不会产生新的价格通知。

## 财报和重大事件核验

- [专项核验](earnings-verify.md) 仅在核验完成后通过 `tools/publish_buy_review.py` 一次发布所有市场的证据，独立保存于 `data/buy-review-state.json`。每日监控只读该文件，没有事件时使用原研究。
- 正式核验期间，线上沿用上次已发布结果，仍按原有效期判断。Dot 单独记录进度和风险，尚未发布的事件不会出现在网页。旧版本未结状态和研究版本冲突保留保守处理。
- 展开明细查看公告、报告期、原文位置、逐项核验日期和有效期。只有获得新证据的项目才更新有效期。新研究改变了原规则时，旧版本结果不能直接套用。
- 发布触发 Pages 重新构建。以 `tools/publish_buy_review.py 事件文件 --verify` 回读线上各市场证据，区分已入库和线上已刷新。

## 范围与状态

- 正常输出仅写 `reports/daily-monitor/` 与 `data/monitoring-state.json`；人工配置 `data/triggers.json` 保持不变。
- 当前流程已移除 CNINFO/HKEX/SEC 公告采集、正文抽取、DeepSeek 判断、研报完整性检查和事件监控；暂不建立独立公告页面。
- 保留已有公告游标、待处理文档、事件及研究缺口状态；本流程仅更新 `price_states`、行情源健康度与运行日期。
- 行情源失败时仍生成 `DEGRADED` 报告；只对价格状态变化及行情首次故障、恢复产生通知事项，持续状态不重复通知。
- Python 刷新命令本身不提交、不推送、不发送通知。定时监控与 `scripts/run-daily-monitor-local.sh` 提交机器产物，Pages 在部署时重新取价。
- 自动运行时间以 `.github/workflows/daily-monitor.yml` 和本机 launchd 配置为准。
- `reports/trigger-scan/` 为历史归档；过去的合并日报保留，Pages 活动入口仍钉 `reports/daily-monitor/daily-monitor-latest.md`。

## 行情市场与计价

- A/H/US/KR/JP 沿用腾讯代码；FR/UK/SE/NL/DE/AU/TW 使用 Yahoo Finance 本地证券代码，格式为 `"codes": {"UK": "yahoo:CHG.L"}`，无需 API Key。
- Yahoo 后缀与币种：FR `.PA` / EUR，UK `.L` / GBp，SE `.ST` / SEK，NL `.AS` / EUR，DE `.DE` / EUR，AU `.AX` / AUD，TW `.TW` / TWD。代码须与市场匹配；不能使用美元 ADR 替代本地币种行情。GBp 为便士，100 GBp = 1 GBP，保留原币种，不自动换汇。
- Yahoo 仅接受与登记代码和预期币种一致的 `regularMarketPrice`，并保留报价时间；可能延迟，休市时展示最近交易时点。页面行情时间统一转换为 Asia/Shanghai，不能把运行时间当成成交时间。
- 两个 Yahoo 查询域名依次尝试；个别代码缺失、接口限流或不可用时保留其他有效报价并标记 `DEGRADED`，不使用历史缓存冒充新行情。
- 接入行情不等于新增价格条件；`zones` 为空的标的仍为未评级。配置行情代码后移除过时的 `quote_unavailable_reason`，保留研究依据、事件和链接。

## 指定标的与离线验证

定点扫描使用独立状态和输出目录，避免覆盖全量价格页：

```bash
runtime_dir=$(mktemp -d)
python3 tools/daily_monitor.py --watch 标的名 \
  --state-file "$runtime_dir/state.json" \
  --report-dir "$runtime_dir/reports"
```

离线验证只读取合成行情夹具，不联网：

```bash
runtime_dir=$(mktemp -d)
python3 tools/daily_monitor.py \
  --offline-fixtures tests/fixtures/daily-monitor \
  --state-file "$runtime_dir/state.json" \
  --report-dir "$runtime_dir/reports" \
  --json
```

## 展示与排序

- P0 表示达到已登记研究复核条件；P1 表示距边界不超过 5% 或行情待核验；P2 表示尚未接近或此前条件已解除。三档全部展示；未登记价格区间的标的用 `-` 表示未评级，排在末尾。上涨警戒线不参与价格监控。
- 先按 P0 → P1 → P2 → 未评级排序。已达到价格条件的 P0 按距边界百分比从大到小排列；尚未达到条件的 P1/P2 分别从小到大排列，让最接近价格区间的标的优先显示。缺失距离排同级末尾，距离相同再按名称、事项标题和唯一标识稳定排序。
- 距离统一为 `abs(现价 - 触发边界) / 触发边界`；`below` 取上限，区间取上界，仅有下限时取下限。P0 也显示百分比；排序使用未四舍五入的数值。

## 推送后自动刷新

每次有新提交推送到 `main`，GitHub Pages 构建先按该次推送的 `data/triggers.json` 查询所有已登记的行情代码，再部署更新后的价格日报。也可以手动运行 Pages 工作流刷新。页面刷新产物仅用于该次构建，Git 中的日报由定时或主动刷新流程更新。

Pages 取价使用监控状态的临时副本，保留定时监控的通知基线。行情缺失时可部署标注 `DEGRADED` 的报告；监控程序无法生成报告时，本次部署失败。每个新 clone 可运行 `bash scripts/install-git-hooks.sh`，启用本地提交和推送前的离线校验。

监控结果用于学习和研究，不构成投资建议。

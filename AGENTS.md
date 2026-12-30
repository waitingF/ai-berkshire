# AI Berkshire Codex Guide

This repository contains investment research workflows, reports, and shared
validation tools. Keep compatibility with Claude Code, Codex, Cursor, and
DeepSeek Harness users.

## Project Layout

- `skills/*.md`: Claude Code slash-command source files.
- `codex-skills/*/SKILL.md`: Codex skill packages. Most are generated from
  `skills/*.md`; Codex-only hand-written packages are allowed when clearly
  marked and no same-named `skills/*.md` source exists.
- `cursor-skills/*/SKILL.md`: Cursor skill packages generated from
  `skills/*.md`.
- `dsh-skills/*/SKILL.md`: DeepSeek Harness skill packages generated from
  `skills/*.md`.
- `tools/*.py`: shared financial validation and data tools used by both systems.
- `reports/`: research outputs. Do not rewrite unrelated reports while changing
  tooling or skills. `reports/daily-monitor/` holds the active weekday price
  monitor. `reports/trigger-scan/` is a historical archive and is not updated
  or composed into the active Pages entry.
- `scripts/sync-codex-skills.py`: regenerates Codex skills from `skills/*.md`.
- `scripts/install-codex-skills.sh` / `scripts/install-codex-skills.bat`:
  installs Codex skills locally.
- `scripts/install-claude-commands.sh` / `scripts/install-claude-commands.bat`:
  installs Claude Code commands locally.
- `scripts/sync-cursor-skills.py`: regenerates Cursor skills from `skills/*.md`.
- `scripts/install-cursor-skills.sh` / `scripts/install-cursor-skills.bat`:
  installs Cursor skills locally (`~/.cursor/skills` or `.cursor/skills`).
- `scripts/generate-dsh-skills.py`: regenerates DeepSeek Harness skills from
  `skills/*.md` (supports `--check`).
- `scripts/install-dsh-skills.sh` / `scripts/install-dsh-skills.bat`:
  installs DeepSeek Harness skills locally (`<repo>/.dsh/skills` project root
  or `$DSH_HOME/skills` user root).

## Compatibility Rules

- Treat `skills/*.md` as the canonical workflow source.
- After changing any file in `skills/`, run:
  `python3 scripts/sync-codex-skills.py`
  `python3 scripts/sync-cursor-skills.py`
  and `python3 scripts/generate-dsh-skills.py`
- Do not manually edit generated `codex-skills/*/SKILL.md`,
  `cursor-skills/*/SKILL.md`, or `dsh-skills/*/SKILL.md` unless also updating
  the corresponding source in `skills/`.
- Do not install generated skills into `~/.cursor/skills-cursor`; that
  directory is reserved by Cursor.
- For Codex-only hand-written packages under `codex-skills/`, keep them clearly
  marked as Codex-only and do not create a same-named `skills/*.md` file unless
  intentionally adopting the workflow for Claude Code too.
- Keep tool paths compatible with the documented checkout path:
  `~/ai-berkshire/tools/...`
- Keep `CLAUDE.md` for Claude Code behavior and this `AGENTS.md` for Codex
  behavior.

## Research Quality Rules

- Before starting any research, run the `date` command to confirm today's
  date. Treat that date as the baseline for "latest" data (prices, market cap,
  most recent filings), and state the data cutoff date in the report header.
  Never assume the current date from training data.
- Financial data must come from at least two independent sources when the skill
  requires verification.
- Use exact arithmetic tools for market cap, valuation, cross-source checks, and
  scenario analysis:
  `python3 tools/financial_rigor.py ...`
- Use report audit tooling before treating generated research as publishable:
  `python3 tools/report_audit.py ...`
- After finalizing repository research, use
  `python3 tools/reports_index.py --index-company-report <final-report>` for
  a company report or `--index-topic-report <final-report>` for a topic report.
  Pass only public-ready reports intended for the research library. The command
  stages the specified reports, registers new groups, and refreshes the indexes.
- Clearly label low-confidence conclusions, incomplete data, and source gaps.
- This project is for learning and research, not investment advice.

## Trigger Monitoring Rules (标的触发监控)

- Any research report containing an explicit buy/wait/avoid price band or a
  review/earnings checkpoint must register it in `data/triggers.json`
  (zones/events; see `skills/trigger-monitor.md`). **Unregistered price zones are not
  monitored; registered events are retained for manual review only.**
- For a filing or material-event verification dispatched by Dot, follow
  `skills/earnings-verify.md`. For authorized live events only, validate with
  `tools/earnings_verify.py check`, then use `tools/publish_buy_review.py`
  to publish the completed evidence once and verify it after deployment.
  Only `data/buy-review-state.json` may change. Keep intermediate states
  private to Dot. Never publish tests, replays, prices or rule changes.
- At research, earnings and thesis sign-off, follow `skills/trigger-monitor.md`
  to apply and verify each target’s downside `zones[].buy_review` with
  `tools/sync_buy_reviews.py`, even when prices stay unchanged. Preserve pricing
  links for evidence-only updates. Report missing or unverified conditions.
- After updating `data/triggers.json`, bump the `updated` field and run
  `python3 tools/trigger_scanner.py --check` and `python3 tools/daily_monitor.py --check`.
- Before pushing any change touching `data/triggers.json` or
  `tools/trigger_scanner.py`, run `bash scripts/prepush-check.sh` (local
  validation, no notifications) and get explicit user confirmation to commit.
- Daily monitor: `python3 tools/daily_monitor.py` refreshes `价格监控`
  using Tencent and Yahoo Finance quotes. Maintain per-zone `buy_review` checks
  and evidence with the research report (see `skills/trigger-monitor.md`).
  Price alerts stay independent of these checks. Announcement collection, AI
  triage, research-gap checks and event monitoring are removed from this flow.
  Keep existing announcement/event state intact. Schedules are configured in
  `.github/workflows/daily-monitor.yml` and local launchd settings.
- `data/triggers.json` remains human-authored configuration while
  `data/monitoring-state.json` is machine-authored runtime state. Do not merge
  them. Do not commit downloaded PDFs, full announcement text, extracted text,
  complete model prompts, or secrets.
- Pages pins `reports/daily-monitor/daily-monitor-latest.md` as "每日监控".
  The active page displays prices and registered buying conditions. Historical
  combined daily reports and trigger-scan files remain browsable as archives.
- Treat `reports/重点标的看板.md` and `reports/标的跟踪表.md` as read-only
  archives during company research and review. Pages keeps their direct URLs
  for historical references and omits them from the homepage and shared navigation.

## Editing Rules

- Preserve existing report files unless the task specifically asks to change
  them.
- Keep changes scoped to the requested skill, tool, script, or documentation.
- Before finishing a skill/tool change, run the relevant syntax or generation
  check. For compatibility changes, run:
  `python3 scripts/sync-codex-skills.py`
  `python3 scripts/sync-cursor-skills.py`
  and `python3 scripts/generate-dsh-skills.py`
- To verify generated Codex/Cursor artifacts are current without rewriting
  files, run:
  `python3 scripts/sync-codex-skills.py --check`
  `python3 scripts/sync-cursor-skills.py --check`
  and `python3 scripts/generate-dsh-skills.py --check`

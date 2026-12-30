#!/usr/bin/env python3
"""Prepare and validate per-event evidence. Never modify the research ledger."""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.daily_monitoring.buy_review import check_status, review_date_issue
from tools.daily_monitoring.config import load_targets
from tools.daily_monitoring.context import primary_research_report, review_evidence_report
from tools.daily_monitoring.earnings import (
    HEADER, RESULT, STAGES, STATE_PATH, basis, load_events, read_json, rules, validate_event,
    validate_renewals,
)


def template(target: dict, today: date) -> dict:
    markets = {}
    for market, review in rules(target).items():
        checks = {}
        for check in review["checks"]:
            if check["label"] in checks:
                raise ValueError(f"{market} 有重名条件，请先复核原研究")
            value = {"actual": None} if "op" in check else {"status": "pending"}
            checks[check["label"]] = {**value, "evidence": "", "locator": "", "valid_until": ""}
        markets[market] = checks
    return {
        "target_id": target["id"], "basis": basis(target), "event_id": "", "title": "",
        "published_on": "", "period": "", "source_url": "",
        "verified_on": today.isoformat(), "markets": markets,
    }


def _research_check(root: Path, target: dict, today: date) -> None:
    primary = primary_research_report(root, root, target)
    research_date = primary[1].isoformat() if primary and primary[1] else None
    for review in rules(target).values():
        source = review.get("evidence_report")
        report = review_evidence_report(root, root, source) if source else None
        # Old evidence may expire. The original research must still match the ledger.
        issue = review_date_issue(review, research_date, report[1] if report else None,
                                  today, check_expiry=False)
        if issue:
            raise ValueError(issue)


def _transition(records: list, incoming: dict) -> bool:
    for index, prior in enumerate(records):
        if prior["event_id"] != incoming["event_id"]:
            continue
        if prior == incoming:
            return False
        if any(prior[key] != incoming[key] for key in HEADER - {"basis"}):
            raise ValueError("同一事件的公告信息发生变化，更正公告需使用新版本 ID")
        if prior["basis"] == incoming["basis"]:
            if prior["stage"] == "completed":
                raise ValueError("已完成的核验不可覆盖，请对更正或补充披露单独建档")
            if incoming["stage"] == "pending" or (
                prior["stage"] == "awaiting_sync" and incoming["stage"] == "running"
            ):
                raise ValueError("拒绝倒退核验状态")
        records[index] = incoming
        return True
    records.append(incoming)
    return True


def _write(root: Path, original: bytes | None, ledger: bytes, records: list) -> None:
    path = root / STATE_PATH
    data = {"schema": 1, "events": records}
    # Serialize local writers, then check the exact input snapshot before replacing it.
    lock = path.with_suffix(".lock")
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError("另一核验正在同步，请稍后重试") from None
    try:
        with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
            candidate = Path(tmp) / path.name
            candidate.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
                                 + "\n", encoding="utf-8")
            if (path.read_bytes() if path.exists() else None) != original or (
                root / "data/triggers.json"
            ).read_bytes() != ledger:
                raise ValueError("研究或核验状态已变化，请重新读取后再核验")
            candidate.replace(path)
    finally:
        lock.rmdir()


def sync_event(root: Path, payload: dict, stage: str, today: date, *, apply: bool = False) -> str:
    if not isinstance(payload, dict) or set(payload) not in (HEADER, HEADER | RESULT):
        raise ValueError("请使用 template 生成的事件，不得增加字段")
    triggers = root / "data/triggers.json"
    ledger = triggers.read_bytes()
    targets = load_targets(triggers)
    target = next((t for t in targets if t["id"] == payload["target_id"]), None)
    if not target or payload["basis"] != basis(target):
        raise ValueError("标的不存在或原研究已变更，请按当前版本重新核验")
    registered = rules(target)
    event = {key: value for key, value in payload.items() if key in HEADER}
    event["stage"] = stage
    lines = []
    if stage in ("completed", "awaiting_sync"):
        validate_event({**payload, "stage": "completed"}, target, today)
        _research_check(root, target, today)
        for market, review in registered.items():
            totals = Counter()
            for rule in review["checks"]:
                patch = payload["markets"][market][rule["label"]]
                if "unchanged" in patch:
                    totals["kept"] += 1
                else:
                    totals[check_status({**rule, **patch})] += 1
            lines.append(f"{market} 新证据通过 {totals['pass']}，未满足 {totals['fail']}，"
                         f"待核实 {totals['pending']}，原样沿用 {totals['kept']}")
        if stage == "completed":
            event.update({key: payload[key] for key in ("verified_on", "markets")})
    validate_event(event, target, today)
    path = root / STATE_PATH
    original = path.read_bytes() if path.exists() else None
    grouped = load_events(root, targets, today)
    changed = _transition(grouped.setdefault(target["id"], []), event)
    validate_renewals(grouped[target["id"]])
    if apply and changed:
        _write(root, original, ledger, [ev for records in grouped.values() for ev in records])
    action = "只读校验通过" if not apply else "已写入本地" if changed else "已存在，无变化"
    return "\n".join([f"{target['id']} {event['event_id']} {STAGES[stage]}，{action}", *lines])


def main(argv=None, *, root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description="财报与重大事件专项核验，只更新独立证据状态")
    commands = parser.add_subparsers(dest="action", required=True)
    prepare = commands.add_parser("template", help="按标的生成逐市场模板")
    prepare.add_argument("--target", required=True)
    for name, help_text in (("check", "只读检查"), ("apply", "同步至本地专项核验状态")):
        sub = commands.add_parser(name, help=help_text)
        sub.add_argument("file", type=Path)
        sub.add_argument("--stage", choices=STAGES, default="completed")
    args = parser.parse_args(argv)
    today = datetime.now(ZoneInfo("Asia/Shanghai")).date()
    try:
        if args.action == "template":
            targets = load_targets(root / "data/triggers.json")
            target = next((t for t in targets if t["id"] == args.target), None)
            if not target:
                raise ValueError("请提供准确的标的 ID")
            print(json.dumps(template(target, today), ensure_ascii=False, indent=2))
        else:
            print(sync_event(root, read_json(args.file), args.stage, today, apply=args.action == "apply"))
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(f"专项核验失败，{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

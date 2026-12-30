#!/usr/bin/env python3
"""Check or apply a researcher's per-market operating evidence, without fetching quotes."""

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

from tools.daily_monitoring.buy_review import check_status, review_date_issue, validate_buy_review
from tools.daily_monitoring.config import load_targets
from tools.daily_monitoring.context import primary_research_report, review_evidence_report


def _unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"重复的 JSON 键：{key}")
        obj[key] = value
    return obj


def _rules(review: dict) -> dict:
    return {check["label"]: (check.get("op"), check.get("threshold"), check.get("unit"))
            for check in review["checks"]}


def _check_revision(previous: dict, review: dict, replace_rules: bool) -> None:
    if len(_rules(review)) != len(review["checks"]):
        raise ValueError("核验条件名称重复")
    if not previous:
        return
    if review["as_of"] < previous["as_of"]:
        raise ValueError("不能用更早的报告覆盖已登记核验")
    if previous["checks"] == review["checks"] and review["valid_until"] > previous["valid_until"]:
        raise ValueError("不能仅延长有效期，请逐项复核并更新证据")
    if not replace_rules and (
        previous["scope"] != review["scope"]
        or previous.get("entry_low") != review.get("entry_low")
        or previous.get("entry_high") != review.get("entry_high")
        or not _rules(previous).items() <= _rules(review).items()
    ):
        raise ValueError("适用范围、首笔边界或原门槛发生变化，需核对定稿后使用 --replace-rules")


def sync_reviews(root: Path, target_id: str, report: str, today: date, *,
                 updates: dict | None = None, replace_rules: bool = False) -> list[str]:
    path = root / "data/triggers.json"
    original = path.read_bytes()
    data = json.loads(original, object_pairs_hook=_unique_keys)
    matches = [t for t in data["targets"] if t["id"] == target_id]
    if len(matches) != 1:
        raise ValueError(f"须提供唯一的已登记标的 ID：{target_id}")
    target = matches[0]
    zones = {z["market"]: z for z in target.get("zones", []) if z.get("dir") != "above"}
    if not zones:
        raise ValueError("无下行价带，不新增价位或买入判断")
    if updates is not None and (not isinstance(updates, dict) or updates.keys() != zones.keys()):
        raise ValueError(f"必须逐市场核对全部下行价带，需提交：{', '.join(zones)}")

    price = primary_research_report(root, root, target)
    evidence = review_evidence_report(root, root, report)
    if not price or not price[1]:
        raise ValueError("请先登记有日期的有效定价报告")
    if not evidence or not evidence[1]:
        raise ValueError("经营核验报告缺失或无法确定日期，请标注研究日期或最新追踪更新")
    if report not in target.get("links", []):
        # Supplementary research must identify this company, even for sector reports.
        text = (root / report).read_text(encoding="utf-8").casefold()
        aliases = [target_id, target.get("name"), *target.get("codes", {}).values()]
        if not any(alias and alias.casefold() in text for alias in aliases):
            raise ValueError("经营核验报告正文未注明标的 ID、名称或行情代码")

    summary = []
    for market, zone in zones.items():
        previous = zone.get("buy_review") or {}
        review = previous
        try:
            if updates is not None:
                supplied = updates[market]
                if not isinstance(supplied, dict) or {"as_of", "evidence_report"} & supplied.keys():
                    raise ValueError("请提供核验对象，as_of 和 evidence_report 由定稿自动确定")
                review = {**supplied, "as_of": evidence[1].isoformat(), "evidence_report": report}
                zone["buy_review"] = review
            if not review:
                raise ValueError("缺少 buy_review 核验清单")
            validate_buy_review(zone)
            if updates is not None:
                _check_revision(previous, review, replace_rules)
            else:
                source = review.get("evidence_report")
                if (source and source != report) or (not source and price != evidence):
                    raise ValueError("核验清单尚未同步到指定报告")
            if issue := review_date_issue(review, price[1].isoformat(), evidence[1], today):
                raise ValueError(issue)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{target_id} / {market}：{exc}") from exc
        counts = Counter(check_status(row) for row in review["checks"])
        summary.append(
            f"{market} {review['as_of']} 经营核验通过 {counts['pass']}/{len(review['checks'])}，"
            f"未满足 {counts['fail']}，待核实 {counts['pending']}，有效至 {review['valid_until']}"
        )

    if updates is not None:
        data["updated"] = today.isoformat()
        # Validate the complete candidate before replacing the human-authored file.
        with tempfile.TemporaryDirectory(dir=path.parent) as folder:
            candidate = Path(folder) / path.name
            candidate.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
                                 + "\n", encoding="utf-8")
            load_targets(candidate)
            if path.read_bytes() != original:
                raise ValueError("监控配置已被其他任务更新，请重新核对")
            candidate.replace(path)
    else:
        load_targets(path)
    return summary


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="按定稿核对经营条件。默认只读，--apply 写入逐市场清单。")
    parser.add_argument("--target", required=True, help="triggers.json 中的标的 ID")
    parser.add_argument("--report", required=True, help="相对仓库根目录的公开定稿路径")
    parser.add_argument("--apply", type=Path, metavar="JSON", help="以市场为键的核验清单")
    parser.add_argument("--replace-rules", action="store_true", help="定稿明确替换原买入规则时使用")
    args = parser.parse_args(argv)
    if args.replace_rules and args.apply is None:
        parser.error("--replace-rules 必须配合 --apply")
    try:
        updates = None
        if args.apply is not None:
            updates = json.loads(args.apply.read_text(encoding="utf-8"), object_pairs_hook=_unique_keys)
            if not isinstance(updates, dict):
                raise ValueError("输入须为按市场分组的 JSON 对象")
        today = datetime.now(ZoneInfo("Asia/Shanghai")).date()
        summary = sync_reviews(ROOT, args.target, args.report, today, updates=updates,
                               replace_rules=args.replace_rules)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"研究同步失败：{exc}", file=sys.stderr)
        return 1
    action = "已写入" if updates is not None else "只读核对通过"
    print(f"{args.target} {action}，" + "，".join(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Evaluate the registered research checks separately from price alerts."""

from __future__ import annotations

import math
import operator
from datetime import date
from decimal import Decimal
from pathlib import PurePosixPath
from typing import Any

from .earnings import STAGES
from .models import MonitorItem


COMPARISONS = {">=": operator.ge, ">": operator.gt, "<=": operator.le, "<": operator.lt}
CHECK_LABELS = {"pass": "已满足", "fail": "未满足", "pending": "待核实"}
SCOPE_LABELS = {"entry": "首笔买入", "add": "仅核对加仓", "review": "仅作研究复核"}
PRICE_LABELS = {
    "in_range": "区间内", "under_limit": "符合上限", "below_range": "跌破下沿",
    "above_limit": "高于上限", "no_price": "行情待核验", "no_zone": "未设价位",
}
RESULT_LABELS = {
    **CHECK_LABELS, "review": "仅作复核", "add": "仅核加仓",
    "above_limit": "价格未到", "below_range": "跌破下沿",
    "no_price": "行情待核验", "no_zone": "未设价位",
}


def _number(value: Any) -> bool:
    return type(value) in (int, float) and math.isfinite(value)


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def valid_evidence_path(source: Any) -> bool:
    if not _text(source) or not source.startswith("reports/") or "\\" in source:
        return False
    path = PurePosixPath(source)
    return (
        path.suffix == ".md" and ".." not in path.parts
        and path.name != "portfolio-latest.md"
        and path.parts[1] not in {"daily-monitor", "trigger-scan"}
    )


def validate_buy_review(zone: dict[str, Any]) -> None:
    if "buy_review" not in zone:
        return
    review = zone["buy_review"]
    if zone.get("dir") == "above" or not isinstance(review, dict):
        raise ValueError("只允许在下行区间登记买入核验对象")
    extra = review.keys() - {
        "scope", "as_of", "valid_until", "checks", "entry_low", "entry_high", "evidence_report",
    }
    if extra:
        raise ValueError(f"未知核验字段 {sorted(extra)}")
    if "evidence_report" in review and not valid_evidence_path(review["evidence_report"]):
        raise ValueError("evidence_report 必须指向 reports/ 内的公开研究 Markdown")
    if review.get("scope") not in SCOPE_LABELS:
        raise ValueError("scope 必须是 entry、add 或 review")
    for field in ("as_of", "valid_until"):
        value = review.get(field)
        try:
            parsed = date.fromisoformat(value)
        except (TypeError, ValueError):
            raise ValueError(f"{field} 必须是 YYYY-MM-DD") from None
        if parsed.isoformat() != value:
            raise ValueError(f"{field} 必须是 YYYY-MM-DD")
    if review["valid_until"] < review["as_of"]:
        raise ValueError("valid_until 不能早于 as_of")
    for key in ("entry_low", "entry_high"):
        if key not in review:
            continue
        limit = review[key]
        if (review["scope"] != "entry" or not _number(limit) or limit <= 0
                or not _number(zone.get("high")) or limit > zone["high"]
                or (_number(zone.get("low")) and limit < zone["low"])):
            raise ValueError(f"{key} 必须是首笔评估区间内的正数")
    if "entry_low" in review and "entry_high" in review and review["entry_low"] > review["entry_high"]:
        raise ValueError("entry_low 不能高于 entry_high")
    checks = review.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError("checks 必须是非空数组")
    for check in checks:
        if not isinstance(check, dict) or not _text(check.get("label")):
            raise ValueError("各项条件必须填写 label")
        if not _text(check.get("evidence")):
            raise ValueError("各项条件必须填写 evidence，注明依据或待核实原因")
        fields = check.keys() - {"label", "evidence"}
        if "status" in check:
            if check["status"] not in CHECK_LABELS or fields != {"status"}:
                raise ValueError("定性 status 只接受 pass、fail、pending，不能混用数值条件")
        elif (
            fields - {"op", "threshold", "unit", "actual"}
            or check.get("op") not in COMPARISONS
            or not _number(check.get("threshold"))
            or not _text(check.get("unit"))
            or (check.get("actual") is not None and not _number(check["actual"]))
        ):
            raise ValueError("数值条件需填写 op、threshold 和 unit，actual 只能为数字或空")


def check_status(check: dict[str, Any]) -> str:
    if "status" in check:
        return check["status"]
    if check.get("actual") is None:
        return "pending"
    compare = COMPARISONS[check["op"]]
    passed = compare(Decimal(str(check["actual"])), Decimal(str(check["threshold"])))
    return "pass" if passed else "fail"


def _price_status(item: MonitorItem) -> str:
    meta = item.metadata
    if item.status == "NO_ZONE":
        return "no_zone"
    price = meta.get("price")
    if not _number(price) or price <= 0 or item.status in {"NO_QUOTE", "NO_DATA"}:
        return "no_price"
    if not _number(meta.get("high")):
        return "no_zone"
    if price > meta["high"]:
        return "above_limit"
    if meta.get("direction") == "below":
        return "under_limit"
    if meta.get("direction", "range") != "range" or not _number(meta.get("low")):
        return "no_zone"
    # The original TRIGGERED notification also includes prices below the band.
    return "below_range" if price < meta["low"] else "in_range"


def review_date_issue(
    review: dict, research_date: str | None, evidence_date: date | None, today: date,
    *, check_expiry: bool = True,
) -> str | None:
    if today.isoformat() < review["as_of"]:
        return "核验日期晚于监控日"
    if check_expiry and today.isoformat() > review["valid_until"]:
        return "核验已过期"
    if "evidence_report" in review:
        if not evidence_date or evidence_date.isoformat() != review["as_of"]:
            return "经营核验报告缺失或日期不符"
        if not research_date or research_date > review["as_of"]:
            return "定价报告缺失或已有更新的研究"
    elif research_date != review["as_of"]:
        return "核验日期与最新研究不符或依据报告缺失"
    return None


def evaluate_buy_review(
    item: MonitorItem, review: dict | None, today: date,
    *, evidence: tuple[str, date | None] | None = None,
    verification: dict | None = None,
) -> dict[str, Any]:
    """Only an explicit entry checklist with current evidence can pass."""
    price = _price_status(item)
    result = {"price_status": price, "conditions_status": "pending", "checks": []}
    in_band = price in {"in_range", "under_limit"}
    result["result"] = "pending" if in_band else price
    if not review:
        return result

    # Copy only inputs. A stored verdict must never override the daily calculation.
    result.update({key: review[key] for key in ("scope", "as_of", "valid_until")})
    for key in ("entry_low", "entry_high"):
        if key in review:
            result[key] = review[key]
    if evidence:
        result["evidence_link"] = evidence[0]
    issue = review_date_issue(
        review, item.metadata.get("pricing_date", item.metadata.get("research_date")),
        evidence[1] if evidence else None, today,
        check_expiry=not verification,
    )
    updates = {}
    if verification:
        updates = verification["updates"]
        event = verification["event"]
        result["event"] = event
        result["outstanding"] = verification["outstanding"]
        if event["stage"] == "stale":
            issue = "研究版本已变化，需重新核验"
        elif event["stage"] != "completed":
            issue = STAGES[event["stage"]]
    if issue:
        result["reason"] = issue

    for rule in review["checks"]:
        check = {**rule, **updates.get(rule["label"], {})}
        if verification:
            check.setdefault("as_of", review["as_of"])
            check.setdefault("valid_until", review["valid_until"])
            if today.isoformat() > check["valid_until"]:
                check["expired"] = True
        check["status"] = "pending" if issue or check.get("expired") else check_status(check)
        result["checks"].append(check)
    if verification:
        result["research_as_of"] = review["as_of"]
        result["as_of"] = max(c["as_of"] for c in result["checks"])
        result["valid_until"] = min(c["valid_until"] for c in result["checks"])
    states = {check["status"] for check in result["checks"]}
    if "fail" in states:
        result["conditions_status"] = "fail"
    elif states == {"pass"}:
        result["conditions_status"] = "pass"

    if in_band:
        if review["scope"] != "entry":
            result["result"] = review["scope"]
        elif (
            ("entry_low" in review and item.metadata["price"] < review["entry_low"])
            or ("entry_high" in review and item.metadata["price"] > review["entry_high"])
        ):
            result["result"] = "review"
        else:
            result["result"] = result["conditions_status"]
    return result

"""Validated, event-scoped evidence for the existing human-authored buy rules."""

from __future__ import annotations

import hashlib
import json
import math
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


STATE_PATH = Path("data/buy-review-state.json")
STAGES = {
    "pending": "待核验", "running": "核验中", "awaiting_sync": "核验完成待同步",
    "failed": "核验失败", "completed": "核验完成",
}
HEADER = {"target_id", "event_id", "title", "period", "published_on", "source_url", "basis"}
RESULT = {"verified_on", "markets"}


def _unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"重复字段 {key}")
        obj[key] = value
    return obj


def read_json(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique)
    if not isinstance(data, dict):
        raise ValueError(f"{path.name} 需要 JSON 对象")
    return data


def rules(target: dict) -> dict:
    zones = [z for z in target.get("zones", []) if z.get("dir") != "above"]
    if not zones or not all(z.get("buy_review") for z in zones):
        raise ValueError("需先逐市场登记原研究的下行条件")
    return {z["market"]: z["buy_review"] for z in zones}


def basis(target: dict) -> str:
    # Bind a job to the exact registered conditions, price bands and research links.
    fields = {key: target.get(key) for key in ("id", "links", "codes", "zones")}
    raw = json.dumps(fields, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def _text(value, field: str) -> None:
    if not isinstance(value, str) or not value.strip() or len(value) > 1200 or value != value.strip():
        raise ValueError(f"{field} 需要非空、无首尾空白的简短文本")


def _day(value, field: str) -> str:
    _text(value, field)
    if date.fromisoformat(value).isoformat() != value:
        raise ValueError(f"{field} 应为 YYYY-MM-DD")
    return value


def _url(value) -> None:
    _text(value, "source_url")
    parts = urlsplit(value)
    if (parts.scheme != "https" or not parts.hostname or parts.username is not None
            or re.search(r'[\s<>|"\\\x00-\x1f]', value)):
        raise ValueError("请提供不含凭据的公开 HTTPS 原文链接")


def _validate_patch(patch: dict, rule: dict | None, verified: str) -> None:
    if not isinstance(patch, dict):
        raise ValueError("逐项证据必须是对象")
    if set(patch) == {"unchanged"}:
        _text(patch["unchanged"], "沿用原因")
        return
    fields = set(patch) - {"source_url"}
    if "source_url" in patch:
        _url(patch["source_url"])
    kind = "actual" if "actual" in patch else "status"
    if fields != {kind, "valid_until", "evidence", "locator"}:
        raise ValueError("只接收实绩或定性状态、有效期、证据摘要、原文位置和来源")
    if rule is not None and (kind == "actual") != ("op" in rule):
        raise ValueError("数值条件只能提交 actual，由程序按原阈值计算")
    if kind == "actual":
        value = patch["actual"]
        if value is not None and not (type(value) is int or (type(value) is float and math.isfinite(value))):
            raise ValueError("实绩须为有限数或 null")
    elif patch["status"] not in ("pass", "fail", "pending"):
        raise ValueError("定性状态只能是 pass、fail、pending")
    for key in ("evidence", "locator"):
        _text(patch[key], key)
    if _day(patch["valid_until"], "valid_until") < verified:
        raise ValueError("有效期早于核验日")


def validate_event(event: dict, target: dict | None, today: date | None = None) -> None:
    if not isinstance(event, dict) or event.get("stage") not in tuple(STAGES):
        raise ValueError("未知专项核验状态")
    completed = event["stage"] == "completed"
    if set(event) != HEADER | {"stage"} | (RESULT if completed else set()):
        raise ValueError("事件字段不完整或含未授权字段")
    for field in HEADER:
        _text(event[field], field)
    if not re.fullmatch("[0-9a-f]{64}", event["basis"]):
        raise ValueError("无效的研究版本")
    _url(event["source_url"])
    published = _day(event["published_on"], "published_on")
    if today and published > today.isoformat():
        raise ValueError("事件尚未发布")
    if not completed:
        return
    verified = _day(event["verified_on"], "verified_on")
    if verified < published or (today and verified > today.isoformat()):
        raise ValueError("核验日须在公告日和今天之间")
    expected = rules(target) if target is not None else None
    markets = event["markets"]
    if not isinstance(markets, dict) or not markets or (expected and markets.keys() != expected.keys()):
        raise ValueError("必须覆盖全部已登记下行市场，不能新增市场")
    for market, patches in markets.items():
        if not isinstance(patches, dict) or not patches:
            raise ValueError(f"{market} 缺少核验结果")
        by_label = {}
        if expected:
            review = expected[market]
            if verified < review["as_of"]:
                raise ValueError("核验日早于原研究")
            by_label = {c["label"]: c for c in review["checks"]}
            if len(by_label) != len(review["checks"]) or patches.keys() != by_label.keys():
                raise ValueError(f"{market} 需按原名称逐项核验，不得增删、改名或重复")
        for label, patch in patches.items():
            try:
                _validate_patch(patch, by_label.get(label), verified)
            except ValueError as exc:
                raise ValueError(f"{market} / {label}  {exc}") from exc


def validate_renewals(events: list[dict]) -> None:
    """Do not allow a second event ID to silently renew the same observation."""
    seen = {}
    for event in sorted(events, key=lambda e: e["published_on"]):
        if event["stage"] != "completed":
            continue
        for market, patches in event["markets"].items():
            for label, patch in patches.items():
                if "unchanged" in patch:
                    continue
                key = (event["basis"], market, label, patch.get("source_url", event["source_url"]),
                       patch["locator"], patch["evidence"], patch.get("actual"), patch.get("status"))
                if key in seen and patch["valid_until"] > seen[key]:
                    raise ValueError(f"{market} / {label} 不能用相同证据延长有效期")
                seen[key] = patch["valid_until"]


def load_events(root: Path, targets: list[dict], today: date | None = None) -> dict[str, list[dict]]:
    path = root / STATE_PATH
    if not path.exists():
        return {}
    data = read_json(path)
    if (set(data) != {"schema", "events"} or type(data["schema"]) is not int
            or data["schema"] != 1 or not isinstance(data["events"], list)):
        raise ValueError("专项核验状态格式错误")
    by_id = {target["id"]: target for target in targets}
    grouped = {}
    seen = set()
    for event in data["events"]:
        if not isinstance(event, dict) or not isinstance(event.get("target_id"), str):
            raise ValueError("事件缺少标的 ID")
        target = by_id.get(event["target_id"])
        current = target is not None and event.get("basis") == basis(target)
        validate_event(event, target if current else None, today)
        key = event["target_id"], event["event_id"]
        if key in seen:
            raise ValueError(f"重复事件 {key}")
        seen.add(key)
        grouped.setdefault(key[0], []).append(event)
    for events in grouped.values():
        validate_renewals(events)
    return grouped


def market_evidence(target: dict, market: str, events: list[dict], today: date) -> dict:
    """Replay by publication order. No completion can clear another outstanding event."""
    if not events:
        return {}
    fingerprint = basis(target)
    registered = next(z["buy_review"] for z in target["zones"]
                      if z["market"] == market and z.get("buy_review"))
    updates = {}
    outstanding = []
    latest = None
    for event in sorted(events, key=lambda e: e["published_on"]):
        if event["published_on"] > today.isoformat():
            continue
        stage = event["stage"]
        if event["basis"] != fingerprint:
            if registered["as_of"] > event.get("verified_on", event["published_on"]):
                continue  # A later human research sign-off superseded this version.
            stage = "stale"
        elif stage == "completed" and event["verified_on"] > today.isoformat():
            stage = "pending"
        latest = {k: event[k] for k in ("event_id", "title", "period", "published_on", "source_url")}
        latest["stage"] = stage
        if stage != "completed":
            outstanding.append(latest)
            continue
        for label, patch in event["markets"][market].items():
            if "unchanged" in patch:
                updates.setdefault(label, {})["unchanged"] = patch["unchanged"]
                continue
            updates[label] = {
                "source_url": event["source_url"], **patch, "as_of": event["verified_on"],
                "period": event["period"], "event_id": event["event_id"],
            }
    if not latest:
        return {}
    return {"event": outstanding[-1] if outstanding else latest,
            "outstanding": len(outstanding), "updates": updates}

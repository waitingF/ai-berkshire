#!/usr/bin/env python3
"""Publish one finished operating review to main. Default is a read-only preflight."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl
from urllib.request import urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.daily_monitoring.config import load_targets
from tools.daily_monitoring.earnings import STATE_PATH, read_json, load_events, rules
from tools.earnings_verify import sync_event

ORIGINS = {
    "https://github.com/waitingF/ai-berkshire",
    "https://github.com/waitingF/ai-berkshire.git",
    "git@github.com:waitingF/ai-berkshire.git",
    "ssh://git@github.com/waitingF/ai-berkshire.git",
}
BRANCH = "refs/heads/main"
TRACKING = "refs/remotes/origin/main"
STATE = STATE_PATH.as_posix()
SNAPSHOT = "https://waitingf.github.io/ai-berkshire/reports/daily-monitor/daily-monitor-latest.json"
NON_LIVE = re.compile(
    r"(?i)(?:^|[^a-z0-9])(?:test|demo|sandbox|sample|mock|offline|fixture|replay|backfill|dry[-_ ]?run)"
    r"(?![a-z])|联调|模拟数据|历史回放|测试事件|演示数据|勿发布"
)


def _public_source(value: str) -> None:
    parsed = urlsplit(value)
    host = (parsed.hostname or "").lower().rstrip(".")
    if (not host or "." not in host or host.endswith((".local", ".internal", ".test", ".invalid"))
            or any(host == h or host.endswith("." + h) for h in (
                "example.org", "example.com", "example.net", "chatgpt.com", "localhost"))
            or re.fullmatch(r"[0-9.]+", host) or ":" in host
            or any(re.search(r"token|signature|credential|secret|session|api[_-]?key|^sig$", key, re.I)
                   for key, _ in parse_qsl(parsed.query, keep_blank_values=True))):
        raise ValueError("仅允许公开原文，不得使用演示、私有或带凭据的链接")


def _live_event(payload: dict) -> None:
    if any(NON_LIVE.search(payload[key]) for key in ("title", "event_id", "period")):
        raise ValueError("禁止发布测试、演示或历史回放事件")
    _public_source(payload["source_url"])
    for market in payload["markets"].values():
        for check in market.values():
            if "source_url" in check:
                _public_source(check["source_url"])
            for key in ("evidence", "locator", "unchanged"):
                if NON_LIVE.search(check.get(key, "")):
                    raise ValueError("禁止发布测试证据")


def prepare(root: Path, payload: dict, today: date) -> dict | None:
    """Validate against this snapshot, returning an append-only candidate or a no-op."""
    path = root / STATE_PATH
    if path.is_symlink() or not path.is_file() or path.resolve().parent != root.resolve() / "data":
        raise ValueError("找不到受控的经营核验状态文件")
    sync_event(root, payload, "completed", today)
    _live_event(payload)
    state = read_json(path)
    new = {**payload, "stage": "completed"}
    previous = [e for e in state["events"] if e["target_id"] == payload["target_id"]]
    for event in previous:
        if event["event_id"] == payload["event_id"]:
            if event == new:
                return None
            raise ValueError("正式记录不可替换，需以新披露的独立版本重新核验")
    target = next(t for t in load_targets(root / "data/triggers.json") if t["id"] == payload["target_id"])
    cutoff = max([r["as_of"] for r in rules(target).values()]
                 + [e["published_on"] for e in previous])
    if payload["published_on"] < cutoff:
        raise ValueError("公告早于现行研究或更新披露，暂停自动发布并交人工复核")
    if previous and any(e["stage"] != "completed" for e in previous):
        raise ValueError("存在旧流程未结事件，先核对正式状态")
    state["events"].append(new)
    return state


def git(root: Path, *args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, timeout=180)
    if proc.returncode:
        # Never echo raw remote errors containing authorization or private URLs.
        raise RuntimeError(f"Git {args[0]} 失败，退出码 {proc.returncode}")
    return proc.stdout.strip()


def fetch_main(root: Path) -> str:
    for args in ((), ("--push",)):
        if git(root, "remote", "get-url", *args, "--all", "origin") not in ORIGINS:
            raise ValueError("仅允许使用 waitingF/ai-berkshire 的唯一 origin")
    git(root, "fetch", "--quiet", "--no-tags", "origin", f"{BRANCH}:{TRACKING}")
    return git(root, "rev-parse", "--verify", TRACKING)


@contextmanager
def snapshot(root: Path, sha: str):
    # Keep all local changes (including the caller's index) out of the commit.
    with tempfile.TemporaryDirectory(prefix="earnings-publication-") as tmp:
        work = Path(tmp) / "snapshot"
        git(root, "worktree", "add", "--quiet", "--detach", str(work), sha)
        try:
            yield work
        finally:
            # This path is always our own fresh, disposable worktree.
            git(root, "worktree", "remove", "--force", str(work))


def _commit(work: Path, parent: str, candidate: dict, today: date) -> str:
    path = work / STATE_PATH
    path.write_text(json.dumps(candidate, ensure_ascii=False, allow_nan=False, indent=2) + "\n",
                    encoding="utf-8")
    load_events(work, load_targets(work / "data/triggers.json"), today)
    git(work, "add", "--", STATE)
    git(work, "diff", "--cached", "--check")
    git(work, "commit", "--only", "-m", "同步一项已完成的经营条件核验", "--", STATE)
    commit = git(work, "rev-parse", "HEAD")
    if (git(work, "show", "-s", "--format=%P", commit) != parent
            or git(work, "diff", "--name-only", parent, commit) != STATE
            or json.loads(git(work, "show", f"{commit}:{STATE}")) != candidate):
        raise ValueError("拒绝发布，提交内容超出单个核验事件范围")
    return commit


def _recorded(root: Path, sha: str, payload: dict) -> bool:
    state = json.loads(git(root, "show", f"{sha}:{STATE}"))
    return {**payload, "stage": "completed"} in state["events"]


def publish(root: Path, payload: dict, today: date) -> dict:
    for _ in range(3):
        base = fetch_main(root)
        with snapshot(root, base) as work:
            candidate = prepare(work, payload, today)
            if candidate is None:
                return {"status": "already_present", "main": base}
            commit = _commit(work, base, candidate, today)
            try:
                git(work, "push", "origin", f"{commit}:{BRANCH}")
            except (RuntimeError, subprocess.TimeoutExpired):
                # A lost reply may still mean success. Never push a stale commit again.
                head = fetch_main(root)
                if _recorded(root, head, payload):
                    return {"status": "confirmed_after_retry", "main": head}
                if head == base:
                    raise RuntimeError("推送失败，main 未变化，保留结果待重试") from None
                continue
            head = fetch_main(root)
            if not _recorded(root, head, payload):
                raise RuntimeError("未在远端确认完整事件，请回读后再处理")
            return {"status": "pushed", "commit": commit, "main": head}
    raise RuntimeError("main 连续变化，保留单事件结果待重试")


def check_dashboard(payload: dict, data: dict) -> dict:
    rows = {item["metadata"]["market"]: item["metadata"].get("buy_review", {})
            for item in data["items"]
            if item.get("target_id") == payload["target_id"] and item.get("section") == "price"}
    if rows.keys() != payload["markets"].keys():
        raise ValueError("线上市场记录不完整")
    results = {}
    for market, expected in payload["markets"].items():
        review = rows[market]
        event = review.get("event") or {}
        if (event.get("stage") != "completed" or review.get("outstanding")
                or any(event.get(k) != payload[k] for k in (
                    "event_id", "title", "period", "published_on", "source_url"))):
            raise ValueError(f"{market} 线上尚未显示本次完成事件或已有更新的公告")
        checks = {c["label"]: c for c in review["checks"]}
        if checks.keys() != expected.keys():
            raise ValueError(f"{market} 线上条件清单已变更")
        for label, patch in expected.items():
            row = checks[label]
            facts = dict(patch)
            if "unchanged" not in patch:
                facts.update(as_of=payload["verified_on"], event_id=payload["event_id"],
                             source_url=patch.get("source_url", payload["source_url"]))
            if any(k not in row or row[k] != v for k, v in facts.items()):
                raise ValueError(f"{market} 线上证据未匹配，请核对部署或有效期")
        results[market] = {"conditions": review["conditions_status"], "result": review["result"]}
    return results


def verify(root: Path, payload: dict) -> dict:
    head = fetch_main(root)
    if not _recorded(root, head, payload):
        raise ValueError("远端 main 未包含该完整事件")
    with urlopen(f"{SNAPSHOT}?v={head}", timeout=30) as response:
        markets = check_dashboard(payload, json.load(response))
    return {"status": "online", "main": head, "markets": markets}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="只发布一条真实、已完成的专项核验。默认只读本地预检。")
    parser.add_argument("event", type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--publish", action="store_true", help="在最新 main 重验并只推送经营证据")
    modes.add_argument("--verify", action="store_true", help="只读确认远端 main 和线上每日监控")
    args = parser.parse_args(argv)
    try:
        payload = read_json(args.event)
        today = datetime.now(ZoneInfo("Asia/Shanghai")).date()
        if args.publish:
            result = publish(ROOT, payload, today)
        elif args.verify:
            result = verify(ROOT, payload)
        else:
            changed = prepare(ROOT, payload, today) is not None
            result = {"status": "ready" if changed else "already_present"}
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (ValueError, RuntimeError, TypeError, KeyError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"发布或回读未完成，{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

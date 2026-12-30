"""One-stage production publisher tests use a private, local bare Git remote only."""

import json
import subprocess
import tempfile
import unittest
from copy import deepcopy
from datetime import date
from pathlib import Path
from unittest.mock import patch

from tools import publish_buy_review as publisher
from tools.earnings_verify import template
from tools.daily_monitoring.runner import MonitorOptions, MonitorServices, run_monitor


TODAY = date(2026, 12, 30)
STATE = publisher.STATE


def git(root, *args):
    return subprocess.check_output(["git", *args], text=True, cwd=root, stderr=subprocess.PIPE).strip()


class PublisherTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "agent"
        self.root.mkdir()
        self.remote = self.root.parent / "upstream.git"
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.name", "Local test")
        git(self.root, "config", "user.email", "test@example.org")
        git(self.root, "init", "--bare", "-q", "-b", "main", str(self.remote))
        git(self.root, "remote", "add", "origin", str(self.remote))
        self.origins = patch.object(publisher, "ORIGINS", {str(self.remote)})
        self.origins.start()
        self.addCleanup(self.origins.stop)
        (self.root / "data").mkdir()
        (self.root / "reports").mkdir()
        (self.root / "reports/issuer-20261201.md").write_text("# 样例")
        self.target = {
            "id": "AB", "links": ["reports/issuer-20261201.md"],
            "codes": {"A": "sh600001", "H": "hk00001"},
            "zones": [{
                "market": market, "dir": "below", "high": 10, "label": "首笔",
                "buy_review": {"scope": "entry", "as_of": "2026-12-01", "valid_until": "2027-01-31",
                               "checks": [{"label": "回款", "status": "pending", "evidence": "待核实"}]},
            } for market in ("A", "H")],
        }
        (self.root / "data/triggers.json").write_text(json.dumps({"targets": [self.target]}))
        (self.root / STATE).write_text('{"schema":1,"events":[]}')
        git(self.root, "add", "--", "data", "reports")
        git(self.root, "commit", "-q", "-m", "baseline")
        git(self.root, "push", "-q", "origin", "main")
        self.original = self.head()
        self.event = template(self.target, TODAY)
        self.event.update(event_id="issuer:101", published_on="2026-12-29", title="季度报告",
                          period="2026Q3", source_url="https://www1.hkexnews.hk/filing.pdf")
        for market, checks in self.event["markets"].items():
            checks["回款"].update(status="pass" if market == "A" else "pending", locator="附注三",
                                  evidence="按市场核对", valid_until="2027-01-31")

    def head(self):
        return git(self.remote, "rev-parse", "main")

    def events(self):
        return json.loads(git(self.remote, "show", f"main:{STATE}"))["events"]

    def send(self, event=None):
        return publisher.publish(self.root, event or self.event, TODAY)

    def test_one_commit_one_file_and_untouched_working_copy(self):
        (self.root / "scratch").write_text("unrelated")
        git(self.root, "add", "scratch")
        (self.root / STATE).write_text("uncommitted local state")
        initial_status = git(self.root, "status", "--porcelain")
        result = self.send()
        self.assertEqual(result["status"], "pushed")
        self.assertEqual(self.head(), result["commit"])
        self.assertEqual(git(self.remote, "rev-parse", "main^"), self.original)
        self.assertEqual(git(self.remote, "diff", "--name-only", self.original, "main"), STATE)
        self.assertEqual(self.events(), [{**self.event, "stage": "completed"}])
        self.assertEqual(self.send()["status"], "already_present")
        self.assertEqual(self.head(), result["commit"])
        self.assertEqual(git(self.root, "status", "--porcelain"), initial_status)
        self.assertEqual((self.root / STATE).read_text(), "uncommitted local state")
        self.assertEqual(git(self.root, "worktree", "list").count("\n"), 0)

    def test_preflight_is_read_only_and_non_live_or_invalid_inputs_never_push(self):
        candidate = publisher.prepare(self.root, self.event, TODAY)
        self.assertEqual(len(candidate["events"]), 1)
        self.assertEqual(json.loads((self.root / STATE).read_text())["events"], [])
        for change in ({"stage": "running"}, {"stage": "completed"}, {"markets": {}},
                       {"event_id": "TEST-BYD-2026Q3-28f3956c"}, {"title": "历史回放"},
                       {"source_url": "https://example.org/sample.pdf"},
                       {"source_url": "https://www.sec.gov/abc?token=private"},
                       {"published_on": "2026-11-30"}, {"basis": "0"*64}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.send({**self.event, **change})
        self.assertEqual(self.head(), self.original)

    def test_real_remote_not_accepted_in_local_tests(self):
        with patch.object(publisher, "ORIGINS", set()):
            with self.assertRaises(ValueError):
                self.send()
        self.assertEqual(self.head(), self.original)

    def test_conflicting_duplicate_and_recent_disclosure_are_protected(self):
        self.send()
        head = self.head()
        different = deepcopy(self.event)
        different["markets"]["A"]["回款"]["status"] = "fail"
        with self.assertRaises(ValueError):
            self.send(different)
        with self.assertRaises(ValueError):
            self.send({**self.event, "event_id": "issuer:099", "published_on": "2026-12-28"})
        self.assertEqual(self.head(), head)

    def test_main_advances_during_push_replay_only_this_event(self):
        original_git = publisher.git
        competing = {**self.event, "event_id": "issuer:100", "published_on": "2026-12-28"}
        triggered = False
        def race(root, *args):
            nonlocal triggered
            if args[0] == "push" and not triggered:
                triggered = True
                self.send(competing)
            return original_git(root, *args)
        with patch.object(publisher, "git", side_effect=race):
            self.send()
        self.assertEqual([e["event_id"] for e in self.events()], ["issuer:100", "issuer:101"])
        self.assertEqual(git(self.remote, "rev-list", "--count", f"{self.original}..main"), "2")

    def test_lost_response_and_rejected_push(self):
        original_git = publisher.git
        def fail(root, *args):
            if args[0] == "push":
                raise RuntimeError("unavailable")
            return original_git(root, *args)
        with patch.object(publisher, "git", side_effect=fail):
            with self.assertRaises(RuntimeError):
                self.send()
        self.assertEqual(self.head(), self.original)
        def lost(root, *args):
            output = original_git(root, *args)
            if args[0] == "push":
                raise RuntimeError("response lost")
            return output
        with patch.object(publisher, "git", side_effect=lost):
            self.assertEqual(self.send()["status"], "confirmed_after_retry")
        self.assertEqual(len(self.events()), 1)

    def test_live_readback_requires_both_markets_and_exact_evidence(self):
        result = self.send()
        with publisher.snapshot(self.root, result["commit"]) as work:
            run = run_monitor(
                MonitorOptions(work, work/"data/triggers.json", work/"prices.json", work/"monitor", TODAY),
                MonitorServices(lambda codes: {c: {"price": 9} for c in codes}),
            )
            payload = json.loads(run.report_paths.latest_json.read_text())
        checked = publisher.check_dashboard(self.event, payload)
        self.assertEqual(checked["A"]["result"], "pass")
        self.assertEqual(checked["H"]["result"], "pending")
        bad = deepcopy(payload)
        bad["items"][0]["metadata"]["buy_review"]["checks"][0]["locator"] = "其他页"
        with self.assertRaises(ValueError):
            publisher.check_dashboard(self.event, bad)
        payload["items"].pop()
        with self.assertRaises(ValueError):
            publisher.check_dashboard(self.event, payload)

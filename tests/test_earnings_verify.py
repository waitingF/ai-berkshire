"""Exercise the file boundary, the price monitor and the rendered dashboard together."""

import json
import tempfile
import unittest
from contextlib import redirect_stdout
from copy import deepcopy
from datetime import date
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from tools.earnings_verify import main, template, sync_event
from tools.daily_monitoring.earnings import STATE_PATH, load_events, read_json
from tools.daily_monitoring.runner import MonitorOptions, MonitorServices, run_monitor


TODAY = date(2026, 12, 30)
REVIEW = {
    "scope": "entry", "entry_high": 12, "as_of": "2026-12-01", "valid_until": "2026-12-30",
    "checks": [
        {"label": "毛利率", "op": ">=", "threshold": 30, "unit": "%", "actual": 30, "evidence": "上期"},
        {"label": "回款", "status": "pass", "evidence": "已到账"},
    ],
}


class EarningsVerifyTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.ledger = self.root / "data/triggers.json"
        self.state = self.root / STATE_PATH
        self.ledger.parent.mkdir()
        self.report = self.root / "reports/sample-20261201.md"
        self.report.parent.mkdir()
        self.report.write_text("# 样例")
        self.target = {
            "id": "AB", "codes": {"A": "sh600001", "H": "hk00001"},
            "links": ["reports/sample-20261201.md"],
            "zones": [
                {"market": m, "dir": "range", "label": "原价带", "low": 10, "high": 16,
                 "buy_review": deepcopy(REVIEW)} for m in ("A", "H")
            ],
        }
        self.write_target()
        self.job = template(self.target, TODAY)
        self.job.update(event_id="ex:001", title="三季报", period="2026Q3",
                        published_on="2026-12-28", source_url="https://example.org/report.pdf")
        for market, checks in self.job["markets"].items():
            checks["毛利率"].update(actual=31 if market == "A" else 29, evidence="同口径",
                                    locator="第 5 页", valid_until="2027-03-30")
            checks["回款"] = {"unchanged": "公告不涉及回款"}

    def write_target(self):
        self.ledger.write_text(json.dumps({"targets": [self.target]}))

    def apply(self, stage="completed", job=None):
        return sync_event(self.root, job or self.job, stage, TODAY, apply=True)

    def refresh(self, today=TODAY, price=11):
        run = run_monitor(
            MonitorOptions(self.root, self.ledger, self.root / "quotes.json", self.root / "daily", today),
            MonitorServices(lambda codes: {k: {"price": price} for k in codes}),
        )
        self.run_result = run
        self.markdown = run.report_paths.latest.read_text()
        rows = read_json(run.report_paths.latest_json)["items"]
        return {r["metadata"]["market"]: r["metadata"]["buy_review"] for r in rows if r["section"] == "price"}

    def test_stages_block_previous_pass_without_price_notification_or_ledger_edit(self):
        original = self.ledger.read_bytes()
        self.assertEqual(self.refresh()["A"]["result"], "pass")
        for stage, label in (("pending", "待核验"), ("running", "核验中"),
                             ("failed", "核验失败"), ("running", "核验中"),
                             ("awaiting_sync", "核验完成待同步")):
            with self.subTest(stage=stage):
                self.apply(stage)
                rows = self.refresh()
                self.assertEqual(rows["A"]["result"], "pending")
                self.assertEqual(rows["H"]["event"]["stage"], stage)
                self.assertEqual(rows["H"]["conditions_status"], "pending")
                self.assertIn(f"| {label} | 待核实 |", self.markdown)
                self.assertFalse(self.run_result.notification_items)
                self.assertNotIn("markets", read_json(self.state)["events"][0])
        self.apply()
        rows = self.refresh()
        self.assertEqual(rows["A"]["result"], "pass")
        self.assertEqual(rows["H"]["result"], "fail")
        self.assertIn("第 5 页", self.markdown)
        self.assertIn("[原文](https://example.org/report.pdf)", self.markdown)
        self.assertEqual(self.ledger.read_bytes(), original)
        self.assertFalse(self.run_result.notification_items)

    def test_only_new_evidence_refreshes_and_price_gates_are_not_bypassed(self):
        self.apply()
        rows = self.refresh(date(2026, 12, 31))
        self.assertEqual(rows["A"]["result"], "pending")
        self.assertEqual(rows["H"]["result"], "fail")
        first, second = rows["A"]["checks"]
        self.assertEqual(first["status"], "pass")
        self.assertEqual(first["as_of"], TODAY.isoformat())
        self.assertEqual(second["as_of"], "2026-12-01")
        self.assertEqual(second["valid_until"], "2026-12-30")
        self.assertTrue(second["expired"])
        self.assertIn("已过期", self.markdown)
        for price, outcome in [(13, "review"), (9, "below_range"), (18, "above_limit"), (None, "no_price")]:
            self.assertEqual(self.refresh(price=price)["A"]["result"], outcome)

    def test_full_fresh_evidence_can_replace_expired_items_without_changing_scope(self):
        for market, scope in zip(self.target["zones"], ("entry", "add")):
            market["buy_review"]["scope"] = scope
            del market["buy_review"]["entry_high"]
        self.write_target()
        job = template(self.target, TODAY)
        self.job["basis"] = job["basis"]
        for rows in self.job["markets"].values():
            rows["毛利率"]["actual"] = 30
            rows["回款"] = {"status": "pass", "evidence": "回款入账", "locator": "附注三",
                          "source_url": "https://example.org/notes", "valid_until": "2027-01-01"}
        self.apply()
        rows = self.refresh(date(2027, 1, 1))
        self.assertEqual(rows["A"]["result"], "pass")
        self.assertEqual(rows["H"]["result"], "add")
        self.assertIn("https://example.org/notes", self.markdown)
        self.assertEqual(self.refresh(date(2027, 1, 2))["A"]["result"], "pending")

    def test_duplicate_and_conflicting_replay_are_safe(self):
        sync_event(self.root, self.job, "completed", TODAY)
        self.assertFalse(self.state.exists())
        self.apply("running")
        with self.assertRaises(ValueError):
            self.apply("pending")
        self.apply()
        original = self.state.read_bytes()
        self.assertIn("无变化", self.apply())
        self.job["markets"]["A"]["毛利率"]["actual"] = 20
        with self.assertRaises(ValueError):
            self.apply()
        self.assertEqual(self.state.read_bytes(), original)

    def test_cli_can_import_a_standalone_job_into_a_fresh_checkout(self):
        path = self.root / "event.json"
        with redirect_stdout(StringIO()) as output:
            self.assertEqual(main(["template", "--target", "AB"], root=self.root), 0)
        self.assertEqual(json.loads(output.getvalue())["basis"], self.job["basis"])
        path.write_text(json.dumps(self.job))
        with redirect_stdout(StringIO()), patch("tools.earnings_verify.datetime") as now:
            now.now.return_value.date.return_value = TODAY
            self.assertEqual(main(["check", str(path)], root=self.root), 0)
            self.assertFalse(self.state.exists())
            self.assertEqual(main(["apply", str(path), "--stage", "running"], root=self.root), 0)
            self.assertEqual(self.refresh()["A"]["event"]["stage"], "running")
            self.assertEqual(main(["apply", str(path)], root=self.root), 0)
            self.assertEqual(self.refresh()["A"]["result"], "pass")

    def test_reused_evidence_keeps_specific_expiry_across_further_announcements(self):
        self.apply()
        newer = deepcopy(self.job)
        newer.update(event_id="ex:002", published_on="2026-12-29")
        newer["markets"]["A"]["毛利率"]["valid_until"] = "2027-06-30"
        with self.assertRaisesRegex(ValueError, "不能用相同证据延长"):
            self.apply(job=newer)
        newer["markets"]["A"]["毛利率"] = {"unchanged": "本次仅涉及担保"}
        self.apply(job=newer)
        metric = self.refresh()["A"]["checks"][0]
        self.assertEqual(metric["valid_until"], "2027-03-30")
        self.assertEqual(metric["event_id"], "ex:001")
        self.assertIn("本次仅涉及担保", self.markdown)

    def test_older_completion_never_clears_another_event_or_overrides_newer_result(self):
        newer = deepcopy(self.job)
        newer.update(event_id="ex:002", title="更正", published_on="2026-12-29")
        newer["markets"]["A"]["毛利率"]["actual"] = 22
        self.apply("running", newer)
        self.apply("pending")
        self.assertEqual(self.refresh()["A"]["outstanding"], 2)
        self.apply(job=newer)
        self.assertEqual(self.refresh()["A"]["result"], "pending")
        self.apply()
        row = self.refresh()["A"]
        self.assertEqual(row["event"]["event_id"], "ex:002")
        self.assertEqual(row["result"], "fail")
        self.assertEqual(row["checks"][0]["actual"], 22)

    def test_stale_version_missing_report_and_historical_replay(self):
        self.apply()
        self.assertNotIn("event", self.refresh(date(2026, 12, 27))["A"])
        self.assertEqual(self.refresh(date(2026, 12, 29))["A"]["result"], "pending")
        self.report.write_text("研究日期：2026-12-04")
        self.assertEqual(self.refresh()["A"]["result"], "pending")
        with self.assertRaises(ValueError):
            self.apply()
        self.report.write_text("# 样例")
        self.target["zones"][0]["buy_review"]["checks"][0]["threshold"] = 29
        self.write_target()
        with self.assertRaises(ValueError):
            self.apply()
        self.assertEqual(self.refresh()["A"]["event"]["stage"], "stale")
        self.assertIn("需重新核验", self.markdown)

    def test_updates_cannot_change_rules_omit_markets_or_forge_numeric_passes(self):
        for mutation in [
            lambda j: j.update(scope="entry"),
            lambda j: j.update(event_id=""),
            lambda j: j.update(source_url="javascript:bad"),
            lambda j: j.update(published_on="2027-01-01"),
            lambda j: j.update(verified_on="2026-12-27"),
            lambda j: j["markets"].pop("H"),
            lambda j: j["markets"]["A"].pop("毛利率"),
            lambda j: j["markets"]["A"]["毛利率"].update(threshold=20),
            lambda j: j["markets"]["A"]["毛利率"].update(status="pass"),
            lambda j: j["markets"]["A"]["毛利率"].update(actual=True),
            lambda j: j["markets"]["A"]["毛利率"].update(actual=float("nan")),
            lambda j: j["markets"]["A"]["毛利率"].update(locator=""),
            lambda j: j["markets"]["A"]["毛利率"].update(valid_until="2026-11-01"),
            lambda j: j["markets"]["A"]["回款"].update(valid_until="2099-01-01"),
        ]:
            job = deepcopy(self.job)
            mutation(job)
            with self.subTest(job=job), self.assertRaises(ValueError):
                self.apply(job=job)
            self.assertFalse(self.state.exists())

    def test_duplicate_keys_and_corrupt_persisted_evidence_are_rejected(self):
        self.state.write_text('{"schema":1,"events":[],"events":[]}')
        with self.assertRaises(ValueError):
            load_events(self.root, [self.target])
        self.state.write_text('{"schema":1,"events":[]}')
        self.apply()
        data = read_json(self.state)
        data["events"][0]["markets"]["A"]["毛利率"]["op"] = "<"
        self.state.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            self.refresh()

    def test_concurrent_writer_does_not_lose_another_update(self):
        from tools.earnings_verify import _write
        def concurrent_write(*args):
            self.state.write_text('{"schema":1,"events":[]}')
            _write(*args)
        with patch("tools.earnings_verify._write", side_effect=concurrent_write):
            with self.assertRaises(ValueError):
                self.apply()
        self.assertEqual(read_json(self.state)["events"], [])

    def test_text_is_literal_and_unverified_metric_remains_pending(self):
        self.job["title"] = "季度 | <script> **公告**"
        self.job["markets"]["A"]["毛利率"].update(actual=None, evidence="缺少拆分口径")
        self.apply()
        self.assertEqual(self.refresh()["A"]["result"], "pending")
        self.assertNotIn("<script>", self.markdown)
        self.assertIn("缺少拆分口径", self.markdown)

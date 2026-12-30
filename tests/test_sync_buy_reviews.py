import copy
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date
from pathlib import Path
from unittest.mock import patch

from tools import sync_buy_reviews
from tools.daily_monitoring.runner import MonitorOptions, MonitorServices, run_monitor

TODAY = date(2026, 12, 30)
PRICE = "reports/price-20261201.md"
EARNINGS = "reports/earnings-2026Q3.md"


class SyncBuyReviewsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / "data/triggers.json"
        self.path.parent.mkdir()
        (self.root / "reports").mkdir()
        (self.root / PRICE).write_text("# 甲公司价格研究")
        (self.root / EARNINGS).write_text("# 甲公司三季报\n研究日期：2026-12-20\n毛利率 31%")
        self.target = {
            "id": "sample", "name": "甲公司", "codes": {"A": "sz000001", "H": "hk00001"},
            "links": [PRICE], "source": "12 月 1 日定价",
            "events": [{"label": "复检", "date": "2027-01-05"}],
            "zones": [
                {"dir": "range", "market": "A", "low": 10, "high": 15, "note": "留意毛利率"},
                {"dir": "below", "market": "H", "high": 12, "action": "条件满足后评估"},
                {"dir": "above", "market": "H", "low": 20},
            ],
        }
        self.data = {"updated": "2026-12-01", "targets": [
            self.target, {"id": "other", "codes": {"H": "hk00002"}, "zones": []},
        ]}
        self.save()
        self.updates = {
            "A": {"scope": "entry", "entry_high": 13, "valid_until": "2027-01-05", "checks": [
                {"label": "毛利率", "op": ">=", "threshold": 30, "actual": 31,
                 "unit": "%", "evidence": "三季报 31%"},
            ]},
            "H": {"scope": "entry", "valid_until": "2027-01-05", "checks": [
                {"label": "回款", "status": "pending", "evidence": "仍缺回款明细"},
            ]},
        }

    def save(self):
        self.path.write_text(json.dumps(self.data, ensure_ascii=False))

    def sync(self, report=EARNINGS, **kwargs):
        return sync_buy_reviews.sync_reviews(self.root, "sample", report, TODAY, **kwargs)

    def monitor(self):
        options = MonitorOptions(self.root, self.path, self.root / "state.json",
                                 self.root / "reports/daily-monitor", TODAY, ("sample",))
        return run_monitor(options, MonitorServices(lambda codes: {c: {"price": 11} for c in codes}))

    def reject(self, pattern, report=EARNINGS, **kwargs):
        before = self.path.read_bytes()
        with self.assertRaisesRegex(ValueError, pattern):
            self.sync(report, **kwargs)
        self.assertEqual(self.path.read_bytes(), before)

    def test_supplemental_report_updates_only_reviews_and_is_visible_in_daily_monitor(self):
        self.reject("缺少 buy_review")
        summary = self.sync(updates=self.updates)
        self.assertIn("通过 1/1", summary[0])
        self.assertIn("待核实 1", summary[1])
        after = self.path.read_bytes()
        self.assertEqual(self.sync(), summary)
        self.assertEqual(self.path.read_bytes(), after)
        saved = json.loads(after)
        for zone in saved["targets"][0]["zones"][:2]:
            self.assertEqual(zone.pop("buy_review"), {
                **self.updates[zone["market"]], "as_of": "2026-12-20", "evidence_report": EARNINGS,
            })
        self.assertEqual(saved, {**self.data, "updated": TODAY.isoformat()})

        run = self.monitor()
        rows = json.loads(run.report_paths.latest_json.read_text())["items"]
        results = {row["metadata"]["market"]: row["metadata"]["buy_review"]["result"]
                   for row in rows}
        self.assertEqual(results, {"A": "pass", "H": "pending"})
        md = run.report_paths.latest.read_text()
        self.assertIn("](../price-20261201.md)", md)
        self.assertIn("[2026-12-20 经营核验报告](../earnings-2026Q3.md)", md)
        self.updates["A"]["checks"][0].update(actual=29, evidence="三季报更正为 29%")
        (self.root / EARNINGS).write_text("甲公司\n研究日期：2026-12-21\n更正为 29%")
        self.sync(updates=self.updates)
        second = self.monitor()
        self.assertEqual(second.items[0].metadata["buy_review"]["result"], "fail")
        self.assertFalse(second.notification_items)
        self.assertEqual(second.next_state["price_states"], run.next_state["price_states"])

    def test_requires_all_markets_and_valid_evidence_before_writing(self):
        self.reject("全部下行价带", updates={"A": self.updates["A"]})
        self.reject("全部下行价带", updates={**self.updates, "US": self.updates["H"]})
        for change in ({"as_of": "2026-12-01"}, {"evidence_report": PRICE},
                       {"checks": []}, {"valid_until": "2026-12-21"},
                       {"checks": self.updates["H"]["checks"] * 2}):
            with self.subTest(change=change):
                updates = {**self.updates, "H": {**self.updates["H"], **change}}
                self.reject("sample / H", updates=updates)
        self.target["zones"] = self.target["zones"][2:]
        self.save()
        self.reject("无下行价带", updates={})

    def test_does_not_accept_wrong_company_private_undated_old_or_future_reports(self):
        for path, text in (
            ("reports/other-20261220.md", "其他公司"),
            ("reports/portfolio-latest.md", "甲公司 研究日期：2026-12-20"),
            ("reports/daily-monitor/latest-20261220.md", "甲公司"),
            ("private-20261220.md", "甲公司"),
            ("reports/undated.md", "甲公司"),
            ("reports/old-20261101.md", "甲公司"),
            ("reports/future-20270101.md", "甲公司"),
        ):
            with self.subTest(path=path):
                (self.root / path).parent.mkdir(exist_ok=True)
                (self.root / path).write_text(text)
                self.reject("报告|定价|日期", path, updates=self.updates)
        self.reject("报告", "reports/../private-20261220.md", updates=self.updates)
        self.reject("报告", str(self.root / EARNINGS), updates=self.updates)
        self.reject("报告", "reports/missing.md", updates=self.updates)
        (self.root / PRICE).unlink()
        self.reject("定价", updates=self.updates)

    def test_preserves_rules_and_prevents_renewal_without_evidence_or_backdating(self):
        self.sync(updates=self.updates)
        self.reject("更早", PRICE, updates=self.updates, replace_rules=True)
        self.reject("尚未同步", PRICE)
        revised = copy.deepcopy(self.updates)
        revised["H"]["valid_until"] = "2027-03-01"
        self.reject("延长", updates=revised)
        revised = copy.deepcopy(self.updates)
        revised["A"]["entry_low"] = 11
        self.reject("replace-rules", updates=revised)
        revised = copy.deepcopy(self.updates)
        revised["A"]["checks"][0]["threshold"] = 28
        self.reject("replace-rules", updates=revised)
        self.sync(updates=revised, replace_rules=True)
        self.assertEqual(self.sync(), self.sync(updates=revised))

    def test_changed_or_disappearing_evidence_and_newer_valuation_suspend_pass(self):
        self.sync(updates=self.updates)
        report = self.root / EARNINGS
        original = report.read_text()
        report.write_text("甲公司\n最新追踪更新：2026-12-28")
        self.reject("日期不符")
        self.assertEqual(self.monitor().items[0].metadata["buy_review"]["result"], "pending")
        report.unlink()
        self.assertEqual(self.monitor().items[0].metadata["buy_review"]["result"], "pending")
        report.write_text(original)
        (self.root / PRICE).write_text("甲公司\n研究日期：2026-12-29")
        self.reject("已有更新")
        self.assertEqual(self.monitor().items[0].metadata["buy_review"]["result"], "pending")

    def test_cli_applies_and_reads_the_exact_report_and_rejects_duplicate_markets(self):
        reviews = self.root / "reviews.json"
        args = ["--target", "sample", "--report", EARNINGS]
        output = io.StringIO()
        with patch.object(sync_buy_reviews, "ROOT", self.root), \
                patch.object(sync_buy_reviews, "datetime") as clock, \
                redirect_stdout(output), redirect_stderr(output):
            clock.now.return_value.date.return_value = TODAY
            reviews.write_text('{"A": {}, "A": {}}')
            self.assertEqual(sync_buy_reviews.main([*args, "--apply", str(reviews)]), 1)
            self.assertIn("重复", output.getvalue())
            reviews.write_text(json.dumps(self.updates))
            self.assertEqual(sync_buy_reviews.main([*args, "--apply", str(reviews)]), 0)
            self.assertEqual(sync_buy_reviews.main(args), 0)
            self.assertIn("只读核对通过", output.getvalue())


if __name__ == "__main__":
    unittest.main()

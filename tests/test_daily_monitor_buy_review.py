import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from tools.daily_monitoring.buy_review import evaluate_buy_review
from tools.daily_monitoring.config import validate_price_zones
from tools.daily_monitoring.runner import MonitorOptions, MonitorServices, run_monitor
from tools.daily_monitoring.transitions import price_item


TODAY = date(2026, 12, 30)
METRIC = {"label": "毛利率", "op": ">=", "threshold": 30, "unit": "%",
          "actual": 30, "evidence": "三季报"}
QUALITATIVE = {"label": "交付并回款", "status": "pass", "evidence": "已披露回款"}
REVIEW = {"scope": "entry", "as_of": "2026-12-01", "valid_until": "2026-12-30",
          "checks": [METRIC, QUALITATIVE]}
ZONE = {"dir": "range", "market": "H", "low": 10, "high": 16, "label": "评估带"}


def evaluate(review=REVIEW, *, price=12, zone=ZONE, today=TODAY, research_date="2026-12-01"):
    item = price_item(
        {"id": "样例"}, zone, previous=None, price=price,
        current="NO_DATA" if price is None else "TRIGGERED" if price <= zone["high"] else "NEAR",
    )
    item.metadata["research_date"] = research_date
    return evaluate_buy_review(item, review, today)


class BuyReviewTest(unittest.TestCase):
    def test_price_is_an_independent_gate_including_both_range_edges(self):
        for price, expected in [(9.99, "below_range"), (10, "pass"), (16, "pass"),
                                (16.001, "above_limit"), (None, "no_price")]:
            with self.subTest(price=price):
                review = evaluate(price=price)
                self.assertEqual(review["conditions_status"], "pass")
                self.assertEqual(review["result"], expected)
        ceiling = {"dir": "below", "high": 10}
        self.assertEqual(evaluate(price=10, zone=ceiling)["result"], "pass")
        self.assertEqual(evaluate(price=10.01, zone=ceiling)["result"], "above_limit")

    def test_research_and_add_rules_cannot_authorize_an_entry(self):
        for scope in ("review", "add"):
            self.assertEqual(evaluate({**REVIEW, "scope": scope})["result"], scope)
        narrow = {**REVIEW, "entry_high": 12}
        self.assertEqual(evaluate(narrow)["result"], "pass")
        self.assertEqual(evaluate(narrow, price=13)["result"], "review")
        self.assertEqual(evaluate(None)["result"], "pending")

    def test_review_ceiling_can_have_a_narrower_entry_band(self):
        zone = {"dir": "below", "high": 54}
        narrowed = {**REVIEW, "entry_low": 42, "entry_high": 46}
        for price, result in [(41.99, "review"), (42, "pass"), (46, "pass"), (47, "review"),
                              (54, "review"), (54.01, "above_limit")]:
            with self.subTest(price=price):
                actual = evaluate(narrowed, price=price, zone=zone)
                self.assertEqual(actual["result"], result)
                self.assertEqual(actual["entry_low"], 42)
                self.assertEqual(actual["conditions_status"], "pass")
        self.assertEqual(evaluate({**REVIEW, "entry_low": 12}, price=11)["result"], "review")

    def test_metric_comparisons_and_unknowns_never_override_failure(self):
        for op, expected in [(">=", "pass"), (">", "fail"), ("<=", "pass"), ("<", "fail")]:
            with self.subTest(op=op):
                checks = [{**METRIC, "op": op}, QUALITATIVE]
                self.assertEqual(evaluate({**REVIEW, "checks": checks})["result"], expected)
        missing = {**METRIC, "actual": None}
        for status, expected in [("pass", "pending"), ("pending", "pending"), ("fail", "fail")]:
            checks = [missing, {**QUALITATIVE, "status": status}]
            review = evaluate({**REVIEW, "checks": checks})
            self.assertEqual(review["result"], expected)
            self.assertEqual(review["checks"][0]["status"], "pending")
        self.assertNotIn("status", METRIC)

    def test_report_and_validity_dates_must_match(self):
        for args in ({"today": date(2026, 11, 30)}, {"today": date(2026, 12, 31)},
                     {"research_date": "2026-12-12"}, {"research_date": None}):
            with self.subTest(args=args):
                review = evaluate(**args)
                self.assertEqual(review["result"], "pending")
                self.assertTrue(review["reason"])
                self.assertTrue(all(row["status"] == "pending" for row in review["checks"]))

    def test_both_config_checks_reject_ambiguous_or_incomplete_rules(self):
        def errors(review):
            return validate_price_zones({"id": "样例", "codes": {"H": "hk00001"},
                                         "zones": [{**ZONE, "buy_review": review}]})

        self.assertEqual(errors(REVIEW), [])
        invalid = [
            {"entry_low": 9}, {"entry_low": 17}, {"entry_low": 13, "entry_high": 12},
            {"entry_low": True}, {"scope": "review", "entry_low": 12},
            {"checks": []}, {"scope": "buy"}, {"entry_high": 17}, {"entry_high": 9},
            {"valid_until": "2026-11-30"}, {"as_of": "2026-02-30"}, {"result": "pass"},
        ]
        for change in ({"op": "="}, {"threshold": True}, {"actual": float("nan")},
                       {"status": "pass"}, {"evidence": ""}):
            invalid.append({"checks": [{**METRIC, **change}]})
        for change in invalid:
            with self.subTest(change=change):
                self.assertIn("buy_review", " ".join(errors({**REVIEW, **change})))

    def test_runner_keeps_markets_separate_and_does_not_change_price_notifications(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "reports" / "sample-20261201.md"
            report.parent.mkdir()
            report.write_text("# 样例")
            triggers = root / "triggers.json"
            target = {
                "id": "样例", "codes": {"H": "hk00001", "A": "sz000001"},
                "zones": [{**ZONE, "buy_review": {**REVIEW, "entry_low": 11, "entry_high": 13}},
                          {**ZONE, "market": "A", "note": "现金流 > 0 | 未核实 <script>"}],
                "links": ["reports/sample-20261201.md"],
            }
            options = MonitorOptions(root, triggers, root / "state.json", root / "daily", TODAY)
            services = MonitorServices(lambda codes: {code: {"price": 11} for code in codes})

            def refresh():
                triggers.write_text(json.dumps({"targets": [target]}))
                return run_monitor(options, services)

            run = refresh()
            payload = json.loads(run.report_paths.latest_json.read_text())
            results = {i["metadata"]["market"]: i["metadata"]["buy_review"]["result"]
                       for i in payload["items"]}
            self.assertEqual(results, {"H": "pass", "A": "pending"})
            markdown = run.report_paths.latest.read_text()
            self.assertIn("首笔买入（11.00–13.00）", markdown)
            self.assertIn("已满足 · 通过 2/2", markdown)
            self.assertIn("毛利率 ≥ 30%（实绩 30%）", markdown)
            self.assertIn(r"现金流 &gt; 0 \| 未核实 &lt;script&gt;", markdown)
            self.assertIn("核验有效至 2026-12-30", markdown)
            target["zones"][0]["buy_review"] = {**REVIEW, "checks": [{**METRIC, "actual": 29}]}
            second = refresh()
            self.assertEqual(second.items[0].metadata["buy_review"]["result"], "fail")
            self.assertEqual(second.notification_items, ())
            self.assertEqual(run.next_state["price_states"], second.next_state["price_states"])

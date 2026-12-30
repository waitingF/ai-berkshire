import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "skills" / "investment-research.md"
CHECKLIST = ROOT / "skills" / "investment-checklist.md"
DECISION = ROOT / "skills" / "investment-decision.md"
TRIGGER_MONITOR = ROOT / "skills" / "trigger-monitor.md"


class InvestmentSkillTrackingHooksTest(unittest.TestCase):
    def test_research_skills_do_not_reference_retired_tracking_tables(self):
        for skill in (RESEARCH, CHECKLIST, DECISION, TRIGGER_MONITOR):
            with self.subTest(skill=skill.name):
                text = skill.read_text(encoding="utf-8")
                self.assertNotIn("重点标的看板", text)
                self.assertNotIn("标的跟踪表", text)

    def test_investment_research_still_requires_trigger_registration(self):
        text = RESEARCH.read_text(encoding="utf-8")

        self.assertIn("报告完成后的触发点登记（必须执行）", text)
        self.assertIn("登记到 `data/triggers.json`", text)
        self.assertIn("python3 tools/trigger_scanner.py --check", text)

    def test_final_research_requires_market_review_in_every_skill_distribution(self):
        skills = (
            "investment-research", "investment-research-lite", "investment-decision",
            "investment-team", "investment-checklist", "earnings-review", "earnings-team",
            "thesis-tracker", "thesis-drift", "industry-research", "industry-funnel",
            "income-investment", "management-deep-dive", "portfolio-review", "news-pulse",
            "deep-company-series", "era-alpha", "bottleneck-hunter",
        )
        for skill in skills:
            paths = [ROOT / "skills" / f"{skill}.md"]
            paths.extend(ROOT / folder / skill / "SKILL.md"
                         for folder in ("codex-skills", "cursor-skills", "dsh-skills"))
            for path in paths:
                with self.subTest(path=path):
                    text = path.read_text(encoding="utf-8")
                    for term in ("trigger-monitor", "zones[].buy_review", "data/triggers.json",
                                 "tools/sync_buy_reviews.py", "每日监控同步"):
                        self.assertIn(term, text, f"{path} lacks {term}")

    def test_trigger_registration_routes_validation_to_daily_monitor(self):
        text = TRIGGER_MONITOR.read_text(encoding="utf-8")

        self.assertIn("python3 tools/daily_monitor.py --check", text)
        self.assertIn("python3 tools/sync_buy_reviews.py", text)
        self.assertIn("--apply", text)
        self.assertIn("evidence_report", text)
        self.assertIn("--state-file", text)
        self.assertIn("--report-dir", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)

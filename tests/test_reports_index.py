#!/usr/bin/env python3
"""用真实临时 Git 仓库回归验证：索引不能先于报告原文发布。"""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReportsIndexTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        (self.repo / "tools").mkdir()
        (self.repo / "reports/_index").mkdir(parents=True)
        shutil.copy(ROOT / "tools/reports_index.py", self.repo / "tools/reports_index.py")
        shutil.copy(ROOT / "reports/_index/config.json", self.repo / "reports/_index/config.json")
        self.write("README.md", "# 测试索引\n")
        self.write("reports/茅台/中文 历史报告.md", "# 历史报告\n")
        self.git("init", "-q")
        self.git("config", "core.quotePath", "true")
        self.git("add", ".")
        self.git("-c", "user.name=Index Test", "-c", "user.email=index@example.invalid",
                 "commit", "-qm", "baseline")

    def git(self, *args):
        env = dict(os.environ, GIT_AUTHOR_DATE="2026-09-30T12:00:00+08:00",
                   GIT_COMMITTER_DATE="2026-09-30T12:00:00+08:00")
        return subprocess.run(["git", *args], cwd=self.repo, env=env,
                              capture_output=True, text=True, check=True)

    def write(self, name, content):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def run_index(self, *args, expected=0):
        result = subprocess.run([sys.executable, "tools/reports_index.py", *args],
                                cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def items(self):
        return json.loads((self.repo / "reports/index.json").read_text(encoding="utf-8"))["reports"]

    def config(self):
        return json.loads((self.repo / "reports/_index/config.json").read_text(encoding="utf-8"))

    def test_topic_post_action_registers_and_indexes_only_selected_reports(self):
        path = "reports/新产业方向/主题 研究-20261002.md"
        self.write(path, "# 独立专题\n")
        self.write("reports/新产业方向/同目录私稿.md", "# 不纳入索引\n")
        self.write("reports/茅台/中文 历史报告.md", "# 未暂存的标题\n")
        self.run_index("--index-topic-report", path)
        self.run_index("--index-topic-report", path)
        self.run_index("--check")

        self.assertEqual(self.config()["themes"].count("新产业方向"), 1)
        self.assertEqual(self.git("diff", "--cached", "--name-only", "-z").stdout, path + "\0")
        by_path = {item["path"]: item for item in self.items()}
        self.assertEqual(by_path[path]["bucket"], "专题")
        self.assertEqual(by_path[path]["group"], "新产业方向")
        self.assertEqual(by_path["reports/茅台/中文 历史报告.md"]["title"], "历史报告")
        self.assertNotIn("reports/新产业方向/同目录私稿.md", by_path)

    def test_parallel_post_actions_preserve_both_registrations(self):
        company = "reports/新公司/公司研究-20261002.md"
        topic = "reports/新专题/行业研究-20261002.md"
        self.write(company, "# 公司报告\n")
        self.write(topic, "# 专题报告\n")
        commands = [("--index-company-report", company), ("--index-topic-report", topic)]
        processes = [
            subprocess.Popen([sys.executable, "tools/reports_index.py", *args], cwd=self.repo,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            for args in commands
        ]
        for process in processes:
            out, err = process.communicate(timeout=15)
            self.assertEqual(process.returncode, 0, out + err)
        self.assertIn("新公司", self.config()["companies"])
        self.assertIn("新专题", self.config()["themes"])
        self.assertEqual({item["path"]: item["bucket"] for item in self.items()}[company], "公司")
        self.assertEqual({item["path"]: item["bucket"] for item in self.items()}[topic], "专题")
        self.run_index("--check")

    def test_topic_post_action_respects_existing_categories_and_ignored_files(self):
        self.write(".gitignore", "reports/私有/\n")
        self.write("reports/私有/专题研究.md", "# 私有定稿\n")
        self.write("reports/茅台/新研究.md", "# 茅台新报告\n")
        self.write("reports/bottleneck-map/行业扫描.md", "# 扫描\n")
        before = self.config()
        for path in ("reports/私有/专题研究.md", "reports/茅台/新研究.md",
                     "reports/bottleneck-map/行业扫描.md"):
            self.run_index("--index-topic-report", path, expected=1)
        self.assertEqual(self.config(), before)
        self.assertEqual(self.git("diff", "--cached", "--name-only").stdout, "")

        path = "reports/跨公司比较-20261002.md"
        self.write(path, "# 跨公司比较\n")
        self.run_index("--index-topic-report", path)
        indexed = {item["path"]: item for item in self.items()}
        self.assertEqual(indexed[path]["group"], "综合与横评")
        self.assertEqual(self.config(), before)

    def test_local_drafts_ignored_files_and_intent_to_add_are_not_published(self):
        self.write(".gitignore", "reports/私有/\n")
        for path in ("reports/七公司投资研究-20261002/茅台/报告-20261002.md",
                     "reports/私有/报告.md", "reports/仅占位/报告.md"):
            self.write(path, "# 本地未发布标题\n")
        self.git("add", "-N", "reports/仅占位/报告.md")
        output = self.run_index().stdout
        self.assertEqual([i["path"] for i in self.items()], ["reports/茅台/中文 历史报告.md"])
        self.assertNotIn("本地未发布标题", (self.repo / "reports/README.md").read_text(encoding="utf-8"))
        self.assertNotIn("七公司投资研究", output)
        self.run_index("--check")

    def test_staged_report_is_included_and_unstaging_invalidates_index(self):
        path = "reports/七公司投资研究-20261002/茅台/报告-20261002.md"
        self.write(path, "# 新报告\n")
        self.git("add", "--", path)
        self.run_index()
        self.assertIn(path, [i["path"] for i in self.items()])
        self.run_index("--check")
        self.git("reset", "-q", "HEAD", "--", path)
        before = (self.repo / "reports/index.json").read_bytes()
        self.run_index("--check", expected=1)
        self.assertEqual(before, (self.repo / "reports/index.json").read_bytes())
        self.run_index()
        self.assertNotIn(path, [i["path"] for i in self.items()])

    def test_removing_report_from_git_excludes_remaining_working_copy(self):
        self.run_index()
        path = "reports/茅台/中文 历史报告.md"
        self.git("rm", "--cached", "--", path)
        self.assertTrue((self.repo / path).is_file())
        self.run_index("--check", expected=1)
        self.run_index()
        self.assertEqual(self.items(), [])

    def test_git_failure_does_not_overwrite_published_index(self):
        self.run_index()
        before = (self.repo / "reports/index.json").read_bytes()
        shutil.rmtree(self.repo / ".git")
        result = self.run_index(expected=1)
        self.assertIn("无法读取 Git 暂存区", result.stderr)
        self.assertEqual(before, (self.repo / "reports/index.json").read_bytes())

    def test_same_day_order_uses_first_commit_without_losing_staged_content(self):
        self.write("reports/茅台/新报告-20260930.md", "# 新报告\n")
        self.git("add", "reports/茅台/新报告-20260930.md")
        self.write("reports/茅台/新报告-20260930.md", "# 未暂存\n")
        self.run_index()
        self.assertEqual([item["title"] for item in self.items()], ["新报告", "历史报告"])
        readme = (self.repo / "reports/README.md").read_text().split("## 按公司")[-1]
        self.assertLess(readme.index("新报告"), readme.index("历史报告"))

    def test_chinese_git_date_is_independent_of_quote_path_config(self):
        self.run_index()
        self.assertEqual(self.items()[0]["date"], "2026-09-30")
        self.assertEqual(self.items()[0]["date_source"], "git")


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "tools" / "reports_index.py"


def load_reports_index_module():
    spec = importlib.util.spec_from_file_location("reports_index", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ReportsIndexRenderingTest(unittest.TestCase):
    def test_collapsible_groups_enable_markdown_rendering(self):
        reports_index = load_reports_index_module()
        items = [{
            "title": "腾讯最终报告",
            "path": "reports/腾讯/最终报告.md",
            "bucket": "公司",
            "group": "腾讯",
            "series": "",
            "type": "研究",
            "date": "2026-09-19",
        }]

        index = reports_index.render(items, {})

        self.assertIn('<details markdown="1">', index)
        self.assertIn('[腾讯最终报告](腾讯/最终报告.md)', index)


if __name__ == "__main__":
    unittest.main()

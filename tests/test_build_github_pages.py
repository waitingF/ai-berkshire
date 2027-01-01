import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "build-github-pages.py"


def load_builder_module():
    spec = importlib.util.spec_from_file_location("build_github_pages", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BuildGitHubPagesTest(unittest.TestCase):
    def test_monitor_names_use_market_code_and_preserve_research_links_and_aliases(self):
        builder = load_builder_module()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reports = root / "reports"
            daily = reports / "daily-monitor"
            daily.mkdir(parents=True)
            data = root / "data"
            data.mkdir()
            targets = [
                {"id": "京东", "name": "京东集团", "codes": {"H": "hk09618", "US": "usJD"}},
                {"id": "中国核电", "name": "中国核能电力股份有限公司（中国核电）", "codes": {"A": "sh601985"}},
            ]
            (data / "triggers.json").write_text(json.dumps({"targets": targets}))
            (data / "monitor-display-names.json").write_text(json.dumps({
                "京东": {"en": "JD.com"}, "中国核电": {"zh": "中国核电"},
            }))
            source = (
                "# 每日监控\n\n"
                "| 优先级 | 标的 | 市场 | 监控区间 |\n"
                "| --- | --- | --- | --- |\n"
                "| P2 | [京东集团](../京东/研究.md) | H | 复核带 |\n"
                "| P2 | [京东集团](../京东/研究.md) | US | 复核带 |\n"
                "| P2 | 中国核能电力股份有限公司（中国核电） | A | 复核带 |\n"
                "| P2 | 未登记公司 | US | 复核带 |\n"
            )
            (daily / "daily-monitor-latest.md").write_text(source)
            (daily / "daily-monitor-20261126.md").write_text(source)
            builder.build_site(reports, root / "site")

            rendered = (root / "site/reports/daily-monitor/daily-monitor-latest.html").read_text()
            table_html = rendered.split('<table data-monitor-table="">', 1)[1].split("</table>", 1)[0]
            table = ElementTree.fromstring("<table>" + table_html + "</table>")
            rows = table.findall("tbody/tr")
            labels = ["".join(row[2].itertext()) for row in rows]
            self.assertEqual(labels, ["京东集团 · 09618.HK", "JD.com · JD", "中国核电 · 601985.SH", "未登记公司"])
            for row in rows[:2]:
                self.assertEqual(row[2].find("a").get("href"), "../京东/研究.html")
                self.assertIn("京东集团", row.get("data-monitor-aliases"))
            self.assertIn("hk09618", rows[0].get("data-monitor-aliases"))
            self.assertNotIn("hk09618", rows[1].get("data-monitor-aliases"))
            self.assertEqual([row[0].text for row in rows], ["1", "2", "3", "4"])
            self.assertEqual((daily / "daily-monitor-latest.md").read_text(), source)
            archive = (root / "site/reports/daily-monitor/daily-monitor-20261126.html").read_text()
            self.assertNotIn("JD.com · JD", archive)

    def test_monitor_stock_codes_keep_leading_zeros_and_share_classes(self):
        builder = load_builder_module()
        for raw, expected in [
            ("hk00700", "00700.HK"), ("sh600519", "600519.SH"),
            ("sz000021", "000021.SZ"), ("bj920001", "920001.BJ"),
            ("usBRK.B", "BRK.B"), ("kr000660", "000660"), ("jp6861", "6861"),
            ("yahoo:CHG.L", "CHG.L"), ("yahoo:EKTA-B.ST", "EKTA-B.ST"),
            ("yahoo:2344.TW", "2344.TW"),
        ]:
            with self.subTest(raw=raw):
                self.assertEqual(builder.monitor_stock_code(raw), expected)

    def test_latest_dashboard_preserves_price_records_and_research_links(self):
        builder = load_builder_module()
        source = (
            "# 每日监控 · 价格监控\n\n"
            "**数据截止时间**：2026-12-04 23:25:06（Asia/Shanghai）\n"
            "**运行状态**：DEGRADED\n"
            "**摘要**：P0 0 · P1 1 · 新增价格 1 · 异常 1\n"
            "**数据源状态**：quotes=FAILED\n\n"
            "## 价格监控\n\n> 排序：P0 → P1 → P2\n\n"
            "| 优先级 | 标的 | 最新研究报告日期 | 市场 | 监控区间 | 条件 | 现价 | 距边界 | 状态 | 币种 |\n"
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
            "| P0 | [公司](../公司/研究.md) | 2026-12-04 | H | 复核带 | [8.00, 10.00] | 9.00 | 10.0% | TRIGGERED | HKD |\n"
            "| P1 | [公司](../公司/研究.md) | 2026-12-04 | H | 另一复核带 | ≤ 8.60 | 9.00 | 4.7% | NEAR | HKD |\n"
            "| P1 | [公司](../公司/研究.md) | 2026-12-04 | US | 复核带 | ≤ 2.00 | - | - | NO_DATA（待人工确认） | USD |\n"
            "| - | [公司](../公司/研究.md) | - | - | 研究入口 | - | - | - | 暂无可用行情（仅保留研究入口） | - |\n"
        )
        rendered = builder.render_markdown(
            source, monitor_tables=True, monitor_dashboard=True,
            monitor_labels={("公司", "H"): ("公司 · 00700.HK", "公司 hk00700")},
        )
        dashboard = ElementTree.fromstring(rendered)
        self.assertIn("data-monitor-dashboard", dashboard.attrib)
        self.assertEqual(dashboard.find(".//h1").text, "每日监控")
        self.assertIn("北京时间", dashboard.find(".//*[@class='monitor-updated']").text)
        self.assertEqual(dashboard.find(".//*[@data-health='DEGRADED']").text, "部分行情待核验")
        self.assertEqual(dashboard.find(".//details/summary").text, "本次新增")
        self.assertEqual([cell.text for cell in dashboard.findall(".//thead/tr/th")], [
            "标的 / 代码", "现价", "触发条件", "距边界", "复核状态", "最新研究日期", "区间",
        ])
        self.assertEqual(dashboard.find(".//th[@data-monitor-research-sort]").text, "最新研究日期")
        rows = dashboard.findall(".//tbody/tr")
        self.assertEqual([row.get("data-market") for row in rows], ["H", "H", "US", "-"])
        self.assertEqual([row.get("data-priority") for row in rows], ["P0", "P1", "P1", "-"])
        self.assertEqual(rows[0].find(".//th//a").get("href"), "../公司/研究.html")
        self.assertEqual(rows[0].find(".//*[@class='monitor-code']").text, "00700.HK")
        self.assertIn("hk00700", rows[0].get("data-monitor-aliases"))
        self.assertEqual(rows[0].find(".//*[@class='monitor-currency']").text, "HKD")
        self.assertFalse(dashboard.findall(".//tbody//details"))
        self.assertEqual(rows[1][-2].get("class"), "monitor-research-date")
        self.assertEqual(rows[1][-2][-1].text, "2026-12-04")
        self.assertEqual(rows[1][-1].get("class"), "monitor-zone")
        self.assertEqual(rows[1][-1][-1].text, "另一复核带")
        self.assertEqual(rows[2].find(".//*[@class='monitor-state-label']").text, "行情待核验")
        self.assertIsNone(rows[2].find(".//*[@class='monitor-currency']"))
        self.assertEqual(rows[3].find(".//*[@class='monitor-state-label']").text, "暂无可用行情")
        self.assertEqual(rows[3][-2][-1].text, "—")
        self.assertIn('data-monitor-table=""', builder.render_markdown(source, monitor_tables=True))

    def test_dashboard_shows_review_evidence_and_distinguishes_broken_floor(self):
        builder = load_builder_module()
        source = (
            "# 每日监控\n\n"
            "| 优先级 | 标的 | 最新研究报告日期 | 市场 | 监控区间 | 条件 | 现价 | 距边界 | 状态 | 币种 | 价格位置 | 经营等条件 | 买入条件 | 核验明细 |\n"
            + "|" + "---|" * 14 + "\n"
            "| P0 | 甲 | 2026-12-01 | A | 研究带 | [8, 10] | 9 | 10% | TRIGGERED | CNY | 区间内 | 已满足 · 通过 1/1 | 已满足 | **已满足** 回款达标 [经营核验报告](../earnings.md) |\n"
            "| P0 | 乙 | 2026-12-01 | A | 研究带 | [8, 10] | 7 | 30% | TRIGGERED | CNY | 跌破下沿 | 待核实 | 跌破下沿 | **研究备注** 需重估 |\n"
        )
        rendered = builder.render_markdown(source, monitor_tables=True, monitor_dashboard=True)
        dashboard = ElementTree.fromstring(rendered)
        self.assertIsNotNone(dashboard.find(".//table[@data-monitor-reviews]"))
        first, second = dashboard.findall(".//tbody/tr")
        self.assertEqual(first.get("data-price-match"), "true")
        self.assertEqual(first.get("data-buy-result"), "已满足")
        self.assertIn("通过 1/1", "".join(first.find(".//summary").itertext()))
        self.assertIn("回款达标", "".join(first.find(".//details").itertext()))
        self.assertEqual(first.find(".//details//a").get("href"), "../earnings.html")
        self.assertEqual(second.get("data-price-match"), "false")
        self.assertEqual(second.find(".//*[@class='monitor-state-label']").text, "跌破下沿")
        self.assertIn("需重估", "".join(second.find(".//details").itertext()))

    def test_latest_dashboard_renders_a_snapshot_without_records(self):
        builder = load_builder_module()
        source = "# 每日监控\n\n## 价格监控\n\n无已登记标的的价格监控记录。\n"
        rendered = builder.render_markdown(source, monitor_tables=True, monitor_dashboard=True)
        self.assertIn('data-monitor-dashboard=""', rendered)
        self.assertIn('data-monitor-no-records=""', rendered)

    def test_verification_queue_marks_all_open_stages_but_not_missing_evidence(self):
        builder = load_builder_module()
        stages = ["待核验", "核验中", "核验完成待同步", "核验失败", "需重新核验", "待核实 · 通过 1/2"]
        source = (
            "# 每日监控\n\n"
            "| 优先级 | 标的 | 最新研究报告日期 | 市场 | 监控区间 | 条件 | 现价 | 距边界 | 状态 | 币种 | 价格位置 | 经营等条件 | 买入条件 | 核验明细 |\n"
            + "|" + "---|" * 14 + "\n"
            + "".join(f"| P0 | 甲 | 2026-12-01 | A | 首笔 | ≤10 | 9 | 10% | TRIGGERED | CNY | 符合上限 | {s} | 待核实 | [公告](https://example.org/filing) |\n" for s in stages)
        )
        html = builder.render_markdown(source, monitor_tables=True, monitor_dashboard=True)
        rows = ElementTree.fromstring(html).findall(".//tbody/tr")
        self.assertEqual(len(rows), len(stages))
        for row in rows[:-1]:
            self.assertEqual(row.get("data-verification-open"), "true")
            self.assertEqual(row.get("data-price-match"), "true")
            self.assertEqual(row.find(".//details//a").get("href"), "https://example.org/filing")
        self.assertIsNone(rows[-1].get("data-verification-open"))

    def test_registered_monitor_names_use_chinese_for_ah_and_english_elsewhere(self):
        builder = load_builder_module()
        root = SCRIPT_PATH.parents[1]
        labels = builder.load_monitor_labels(root / "reports")
        targets = json.loads((root / "data/triggers.json").read_text())["targets"]
        self.assertEqual(len(labels), sum(len(target["codes"]) for target in targets))
        for (full_name, market), (label, _) in labels.items():
            with self.subTest(name=full_name, market=market):
                short_name, code = label.split(" · ")
                has_chinese = any("\u4e00" <= char <= "\u9fff" for char in short_name)
                self.assertEqual(has_chinese, market in {"A", "H"})
                self.assertTrue(code)
                self.assertNotIn("（", short_name)

    def test_upstream_formula_and_tracked_screen_work_on_fork_pages(self):
        builder = load_builder_module()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / "reports").mkdir()
            screen = root / builder.SCREEN
            screen.parent.mkdir(parents=True)
            screen.write_text("<html>筛选</html>")
            screen.with_name("shortlist.csv").write_text("code")
            screen.with_name("other.html").write_text("unreviewed")
            subprocess.run(["git", "add", "assets"], cwd=root, check=True)
            screen.with_name("private.png").write_bytes(b"private")
            (root / "reports/example.md").write_text(
                "# 筛选\n\n[查询](" + builder.SCREEN_URL + ")\n\n"
                r"$x^2$ 和 $100。代码 `$x^2$`")
            builder.build_site(root / "reports", root / "site")
            result = (root / "site/reports/example.html").read_text()
            self.assertIn('href="../' + builder.SCREEN.as_posix() + '"', result)
            self.assertIn("x<sup>2</sup> 和 $100", result)
            self.assertIn("<code>$x^2$</code>", result)
            self.assertEqual({f.name for f in (root / "site" / builder.SCREEN).parent.iterdir()},
                             {"screen.html", "shortlist.csv"})

    def test_build_site_renders_markdown_index_and_static_assets(self):
        builder = load_builder_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reports_dir = root / "reports"
            output_dir = root / "site"
            report_dir = reports_dir / "腾讯"
            report_dir.mkdir(parents=True)
            nested_dir = report_dir / "《看懂腾讯》"
            nested_dir.mkdir()
            (report_dir / "最终报告.md").write_text(
                "# 腾讯最终报告\n\n"
                "## 投资结论\n\n"
                "| 指标 | 判断 |\n"
                "| --- | --- |\n"
                "| 护城河 | 强 |\n\n"
                "详见 [thesis](腾讯-thesis.md#假设) 与 [标的跟踪](../标的跟踪表.md)。\n\n"
                "外链保持 [示例](https://example.com/note.md)。\n\n"
                "![图表](chart.png)\n",
                encoding="utf-8",
            )
            (report_dir / "腾讯-thesis.md").write_text("# thesis\n\n## 假设\n\n正文。\n", encoding="utf-8")
            (report_dir / "chart.png").write_bytes(b"fake image")
            (nested_dir / "01-开篇.md").write_text("# 开篇\n", encoding="utf-8")
            evidence_dir = nested_dir / "证据"
            asset_dir = evidence_dir / "附件"
            asset_dir.mkdir(parents=True)
            (evidence_dir / "复算底稿.md").write_text("# 复算底稿\n", encoding="utf-8")
            (asset_dir / "复算.json").write_text("{}", encoding="utf-8")
            (asset_dir / "核验.txt").write_text("可查阅的核验资料\n", encoding="utf-8")
            (asset_dir / "来源.html").write_text("<script>document.title = 'snapshot'</script>", encoding="utf-8")
            (asset_dir / "占位.txt").write_text("尚未暂存的内容\n", encoding="utf-8")
            (asset_dir / "本地日志.log").write_text("仅供本地使用\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "add", "--", str(asset_dir / "核验.txt"), str(asset_dir / "来源.html")],
                           cwd=root, check=True)
            subprocess.run(["git", "add", "-N", "--", str(asset_dir / "占位.txt")], cwd=root, check=True)
            topic_draft_dir = reports_dir / "专题历史目录" / "底稿"
            topic_draft_dir.mkdir(parents=True)
            (topic_draft_dir / "初版.md").write_text("# 专题初版底稿\n", encoding="utf-8")
            draft_only_dir = reports_dir / "独立核查" / "审计"
            draft_only_dir.mkdir(parents=True)
            (draft_only_dir / "核验.md").write_text("# 独立核查底稿\n", encoding="utf-8")
            (reports_dir / "重点标的看板.md").write_text(
                "# 重点标的看板\n\n"
                "跳转 [标的跟踪表.md](标的跟踪表.md) 与 [thesis](腾讯/腾讯-thesis.md)。\n",
                encoding="utf-8",
            )
            (reports_dir / "README.md").write_text(
                "# 研究报告索引\n\n"
                "[按公司](#按公司) · [专题研究](#专题研究)\n\n"
                "## 按公司\n\n"
                "<details markdown=\"1\">\n"
                "<summary><b>腾讯</b> · 1 份 · 最近 2026-09-19</summary>\n\n"
                "- `2026-09-19` [腾讯最终报告](腾讯/最终报告.md) — 研究\n\n"
                "</details>\n\n"
                "## 专题研究\n\n"
                "<details markdown=\"1\">\n"
                "<summary><b>综合与横评</b> · 1 份 · 最近 2026-09-19</summary>\n\n"
                "- `2026-09-19` [专题报告](专题报告.md) — 研究\n\n"
                "</details>\n",
                encoding="utf-8",
            )
            (reports_dir / "专题报告.md").write_text("# 专题报告\n", encoding="utf-8")
            (reports_dir / "标的跟踪表.md").write_text(
                "# 标的跟踪表\n\n"
                "| ID | 标的 | 建议日 | 来源 | 动作 | 锚定价 |\n"
                "| --- | --- | --- | --- | --- | --- |\n"
                "| 20260516-ADP | ADP | 2026-05-16 | [ADP/最终报告.md](ADP/最终报告.md) | 买入 | $209 |\n"
                "| 20260516-Uber | Uber | 2026-05-16 | [Uber/最终报告.md](Uber/最终报告.md) | 观望 | $75 |\n",
                encoding="utf-8",
            )
            (reports_dir / "portfolio-latest.md").write_text("# 组合最新报告\n\n组合。\n", encoding="utf-8")
            scan_dir = reports_dir / "trigger-scan"
            scan_dir.mkdir()
            (scan_dir / "trigger-scan-latest.md").write_text(
                "# 标的触发监控日报\n\n"
                "## 一、已触发价位区间\n\n"
                "| 标的 | 现价 |\n"
                "| --- | --- |\n"
                "| 腾讯 | 457.00 |\n",
                encoding="utf-8",
            )
            daily_dir = reports_dir / "daily-monitor"
            daily_dir.mkdir()
            (daily_dir / "daily-monitor-latest.md").write_text(
                "# 每日监控\n\n"
                "## 一、价格监控\n\n无。\n\n"
                "腾讯行情快照。\n",
                encoding="utf-8",
            )
            def index_entry(path, title, bucket, group, report_type="研究", date="2026-09-19"):
                return {
                    "path": f"reports/{path}", "title": title, "bucket": bucket,
                    "group": group, "type": report_type, "date": date,
                }

            indexed_reports = [
                index_entry("腾讯/最终报告.md", "腾讯最终报告", "公司", "腾讯"),
                index_entry("腾讯/腾讯-thesis.md", "腾讯内部底稿", "公司", "腾讯", "底稿"),
                index_entry("腾讯/已移除.md", "已移除报告", "公司", "腾讯"),
                index_entry("专题报告.md", "专题报告", "专题", "综合与横评"),
                index_entry("专题历史目录/底稿/初版.md", "专题初版底稿", "专题", "测试专题1", "底稿"),
                index_entry("独立核查/审计/核验.md", "独立核查底稿", "专题", "独立核查", "底稿"),
                index_entry("重点标的看板.md", "重点标的看板", "专题", "综合与横评", date="2026-09-25"),
                index_entry("daily-monitor/daily-monitor-latest.md", "监控数据", "公司", "daily-monitor"),
                index_entry("腾讯/旧公司报告.md", "旧公司报告", "公司", "腾讯", date="2026-09-10"),
                index_entry("腾讯/公众号文章.md", "公众号文章", "公司", "腾讯", "公众号", date="2026-09-24"),
                index_entry("旧专题报告.md", "旧专题报告", "专题", "综合与横评", date="2026-09-10"),
            ]
            for path in ("腾讯/旧公司报告.md", "腾讯/公众号文章.md", "旧专题报告.md"):
                (reports_dir / path).write_text(f"# {Path(path).stem}\n", encoding="utf-8")
            for bucket in ("公司", "专题"):
                for number in range(1, 5):
                    group = f"测试{bucket}{number}"
                    path = Path(group) / "研究.md"
                    (reports_dir / path.parent).mkdir()
                    (reports_dir / path).write_text(f"# {group}研究\n", encoding="utf-8")
                    date = "2026-09-20" if number == 1 else "2026-09-19"
                    indexed_reports.append(index_entry(path.as_posix(), f"{group}研究", bucket, group, date=date))
            (reports_dir / "index.json").write_text(json.dumps({"reports": indexed_reports}), encoding="utf-8")

            builder.build_site(reports_dir, output_dir)

            index_html = (output_dir / "index.html").read_text(encoding="utf-8")
            archive_html = (output_dir / "archive.html").read_text(encoding="utf-8")
            directory_html = (output_dir / "reports" / "腾讯" / "index.html").read_text(encoding="utf-8")
            nested_directory_html = (
                output_dir / "reports" / "腾讯" / "《看懂腾讯》" / "index.html"
            ).read_text(encoding="utf-8")
            report_html_path = output_dir / "reports" / "腾讯" / "最终报告.html"
            report_html = report_html_path.read_text(encoding="utf-8")
            report_index_html = (output_dir / "reports" / "README.html").read_text(encoding="utf-8")
            board_html = (output_dir / "reports" / "重点标的看板.html").read_text(encoding="utf-8")
            ledger_html = (output_dir / "reports" / "标的跟踪表.html").read_text(encoding="utf-8")
            daily_monitor_html = (
                output_dir / "reports" / "daily-monitor" / "daily-monitor-latest.html"
            ).read_text(encoding="utf-8")
            site_js = (output_dir / "assets" / "site.js").read_text(encoding="utf-8")
            site_css = (output_dir / "assets" / "site.css").read_text(encoding="utf-8")

            self.assertIn('type="module" src="../../assets/monitor-table.mjs"', daily_monitor_html)
            self.assertTrue((output_dir / "assets" / "monitor-table.mjs").is_file())
            self.assertIn(".monitor-column-menu[popover]", site_css)

            self.assertEqual(builder.rewrite_markdown_href("腾讯/腾讯-thesis.md"), "腾讯/腾讯-thesis.html")
            self.assertEqual(
                builder.rewrite_markdown_href("../标的跟踪表.md#命中率"),
                "../标的跟踪表.html#命中率",
            )
            self.assertEqual(
                builder.rewrite_markdown_href("https://example.com/note.md"),
                "https://example.com/note.md",
            )
            self.assertEqual(builder.rewrite_markdown_href("#假设"), "#假设")
            self.assertIn('href="腾讯-thesis.html#假设"', report_html)
            self.assertIn('href="../标的跟踪表.html"', report_html)
            self.assertIn('href="https://example.com/note.md"', report_html)
            self.assertNotIn('href="腾讯-thesis.md', report_html)
            self.assertIn('href="#按公司"', report_index_html)
            self.assertIn('<h2 id="按公司">按公司</h2>', report_index_html)
            self.assertIn('href="#专题研究"', report_index_html)
            self.assertIn('<h2 id="专题研究">专题研究</h2>', report_index_html)
            self.assertIn("<details>", report_index_html)
            self.assertIn('href="腾讯/最终报告.html"', report_index_html)
            self.assertIn('href="专题报告.html"', report_index_html)
            self.assertNotIn('href="腾讯/最终报告.md"', report_index_html)
            self.assertIn('href="标的跟踪表.html"', board_html)
            self.assertIn('href="腾讯/腾讯-thesis.html"', board_html)
            self.assertNotIn('href="标的跟踪表.md"', board_html)
            self.assertIn("<th>动作</th>", ledger_html)
            self.assertIn(">买入</td>", ledger_html)
            self.assertIn(">观望</td>", ledger_html)
            self.assertIn("initActionColumnFilter", site_js)
            self.assertIn(".action-filter", site_css)

            self.assertIn("AI Berkshire Reports", index_html)
            self.assertIn('href="reports/README.html"', index_html)
            self.assertNotIn('href="reports/README.md"', index_html)
            self.assertIn('href="archive.html"', index_html)
            self.assertIn("按公司", index_html)
            self.assertIn("按专题", index_html)
            self.assertIn('name="library-company"', index_html)
            self.assertIn('name="library-topic"', index_html)
            self.assertIn('href="#library-topic"', index_html)
            group_tags = [line for line in index_html.splitlines() if '<details class="library-group"' in line]
            self.assertEqual(len(group_tags), 11)
            self.assertTrue(all(" hidden" not in line for line in group_tags))
            self.assertNotIn("查看全部公司", index_html)
            self.assertNotIn("查看全部专题", index_html)
            for column, bucket, excluded in (
                ("company", "公司", ("旧公司报告", "公众号文章", "腾讯内部底稿", "监控数据", "测试专题1研究")),
                ("topic", "专题", ("旧专题报告", "重点标的看板", "专题初版底稿", "测试公司1研究")),
            ):
                recent = index_html.split(f'<h3 id="library-{column}-recent-title">最近研究</h3>', 1)[1]
                recent = recent.split("</section>", 1)[0]
                self.assertEqual(recent.count("<li>"), 5)
                expected_href = builder.encoded_href(Path(f"reports/测试{bucket}1/研究.html"))
                self.assertIn(f'href="{expected_href}">测试{bucket}1研究</a>', recent)
                self.assertLess(recent.index('datetime="2026-09-20"'), recent.index('datetime="2026-09-19"'))
                for label in excluded:
                    self.assertNotIn(label, recent)
            self.assertNotIn("原有目录", index_html)
            self.assertNotIn("打开本级目录", index_html)
            self.assertNotIn("更多报告", index_html)
            self.assertIn('href="assets/research-library.css"', index_html)
            self.assertIn('src="assets/research-library.js"', index_html)
            self.assertTrue((output_dir / "assets" / "research-library.css").is_file())
            self.assertTrue((output_dir / "assets" / "research-library.js").is_file())
            self.assertIn(">腾讯-thesis.md</a>", index_html)
            self.assertIn(">初版.md</a>", index_html)
            self.assertIn(">核验.md</a>", index_html)
            self.assertIn('<span data-library-name>独立核查</span><span class="library-count" data-library-report-count>目录</span>', index_html)
            self.assertNotIn("已移除报告", index_html)
            self.assertNotIn("监控数据", index_html)
            self.assertNotIn("重点标的看板", index_html)
            self.assertNotIn("标的跟踪表", index_html)
            self.assertIn(">每日监控</a>", index_html)
            self.assertIn(">组合</a>", index_html)
            self.assertNotIn(">看板</a>", index_html)
            self.assertNotIn(">标的跟踪</a>", index_html)
            self.assertIn('aria-current="page"', index_html)
            self.assertNotIn(builder.encoded_href(Path("reports/重点标的看板.html")), index_html)
            self.assertNotIn(builder.encoded_href(Path("reports/标的跟踪表.html")), index_html)
            self.assertIn("reports/daily-monitor/daily-monitor-latest.html", index_html)
            self.assertIn("reports/portfolio-latest.html", index_html)
            self.assertNotIn('assets/research-library.js', directory_html)
            self.assertNotIn(">看板</a>", report_html)
            self.assertNotIn(builder.encoded_href(Path("reports/标的跟踪表.html")), report_html)
            self.assertIn("每日监控", report_html)
            self.assertIn("组合", report_html)
            self.assertIn("价格监控", daily_monitor_html)
            self.assertNotIn("财报与正式披露监控", daily_monitor_html)
            self.assertNotIn("其他监控", daily_monitor_html)
            self.assertIn("reports/portfolio-latest.html", daily_monitor_html)
            self.assertIn("腾讯", index_html)
            self.assertIn("reports/%E8%85%BE%E8%AE%AF/index.html", archive_html)
            self.assertIn("reports/trigger-scan/index.html", archive_html)
            self.assertNotIn("腾讯/最终报告.md", index_html)
            self.assertIn("reports/%E8%85%BE%E8%AE%AF/%E6%9C%80%E7%BB%88%E6%8A%A5%E5%91%8A.html", index_html)
            self.assertIn("腾讯", directory_html)
            self.assertIn("最终报告.md", directory_html)
            self.assertIn("%E6%9C%80%E7%BB%88%E6%8A%A5%E5%91%8A.html", directory_html)
            self.assertIn("《看懂腾讯》/", directory_html)
            self.assertIn("%E3%80%8A%E7%9C%8B%E6%87%82%E8%85%BE%E8%AE%AF%E3%80%8B/index.html", directory_html)
            for folder in (
                Path("腾讯/《看懂腾讯》/证据/附件"),
                Path("专题历史目录/底稿"),
                Path("独立核查/审计"),
            ):
                directory_page = Path("reports") / folder / "index.html"
                self.assertNotIn(f'href="{builder.encoded_href(directory_page)}"', index_html)
                self.assertTrue((output_dir / directory_page).is_file())
            topic_group = index_html.split("<span data-library-name>测试专题1</span>", 1)[1]
            topic_group = topic_group.split('<details class="library-group"', 1)[0]
            self.assertIn("专题历史目录/", topic_group)
            self.assertIn("测试专题1/", topic_group)
            self.assertIn("<summary>底稿/</summary>", topic_group)
            self.assertIn(">初版.md</a>", topic_group)
            asset_html = (output_dir / "reports/腾讯/《看懂腾讯》/证据/附件/index.html").read_text(encoding="utf-8")
            self.assertIn('id="assets-title">附件', asset_html)
            self.assertIn(f'href="{builder.encoded_href(Path("复算.json"))}"', asset_html)
            self.assertIn(">复算.json</a>", index_html)
            self.assertIn('download="核验.txt">核验.txt</a>', index_html)
            self.assertIn('download="来源.html">来源.html</a>', index_html)
            self.assertNotIn("占位.txt", index_html)
            self.assertNotIn("本地日志.log", index_html)
            built_asset_dir = output_dir / asset_dir.relative_to(root)
            self.assertTrue((built_asset_dir / "来源.html.download").is_file())
            self.assertFalse((built_asset_dir / "来源.html").exists())
            self.assertNotIn("《看懂腾讯》/01-开篇.md", directory_html)
            self.assertIn("01-开篇.md", nested_directory_html)
            self.assertIn("<h1", report_html)
            self.assertIn("腾讯最终报告", report_html)
            self.assertIn("<table>", report_html)
            self.assertIn('src="chart.png"', report_html)
            self.assertIn('data-back-to-top', index_html)
            self.assertIn('data-back-to-top', report_html)
            self.assertIn('.back-to-top', site_css)
            self.assertIn('initBackToTop', site_js)
            self.assertEqual((output_dir / "reports" / "腾讯" / "chart.png").read_bytes(), b"fake image")

    def test_nav_hides_missing_pinned_files(self):
        """置顶入口文件缺失时，首页与普通报告导航都隐藏对应链接。"""
        builder = load_builder_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reports_dir = root / "reports"
            output_dir = root / "site"
            reports_dir.mkdir()
            scan_dir = reports_dir / "trigger-scan"
            scan_dir.mkdir()
            (scan_dir / "trigger-scan-latest.md").write_text(
                "# 标的触发监控日报\n\n无。\n",
                encoding="utf-8",
            )
            # 刻意不创建每日监控和组合报告，验证导航过滤

            builder.build_site(reports_dir, output_dir)

            home_html = (output_dir / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("reports/portfolio-latest.html", home_html)
            self.assertNotIn("reports/daily-monitor/daily-monitor-latest.html", home_html)
            self.assertIn('href="archive.html"', home_html)
            self.assertIn("暂无匹配的公司、目录或文件", home_html)
            self.assertNotIn("最近研究", home_html)


if __name__ == "__main__":
    unittest.main()

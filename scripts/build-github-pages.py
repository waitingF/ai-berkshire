#!/usr/bin/env python3
"""Build a static GitHub Pages site from reports/*.md files."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote, urlsplit, urlunsplit
from xml.etree.ElementTree import Element, SubElement

import markdown
from markdown.extensions import Extension
from markdown.extensions.toc import slugify_unicode
from markdown.treeprocessors import Treeprocessor


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.report_math import render_math

# Only this reviewed interactive HTML entry is published as executable content.
SCREEN = Path("assets/buffett-screen-20261230/screen.html")
SCREEN_URL = "https://xbtlin.github.io/ai-berkshire/files/" + SCREEN.as_posix()

MARKDOWN_EXTENSIONS = [
    "extra",
    "toc",
    "footnotes",
    "sane_lists",
]

STATIC_SUFFIX_ALLOWLIST = {
    ".bbl",
    ".bib",
    ".css",
    ".gif",
    ".jpeg",
    ".jpg",
    ".js",
    ".json",
    ".pdf",
    ".png",
    ".svg",
    ".tex",
    ".webp",
}

# Keep old report links working while leaving retired pages out of site indexes.
UNLISTED_REPORTS = {"重点标的看板.md", "标的跟踪表.md"}

# Living docs pinned in the site navigation when their files exist.
DAILY_MONITOR_LATEST = "daily-monitor/daily-monitor-latest.md"
PINNED_NAV = (
    (DAILY_MONITOR_LATEST, "每日监控"),
    ("portfolio-latest.md", "组合"),
)
HOME_GROUP_ORDER = {
    "公司": ("英伟达", "茅台", "阿里巴巴", "腾讯"),
    "专题": ("存储半导体", "AI产业研究", "美股七姐妹", "白酒周期"),
}
HOME_TOPIC_NAMES = {
    "存储": "存储半导体",
    "存储行业": "存储半导体",
    "美股七姐妹-investment-team": "美股七姐妹",
    "中国八家公司-investment-research": "八家中国公司研究",
    "腾讯与快手-看懂公司": "腾讯与快手对比",
    "RSI-survey": "人工智能递归自我改进",
}
HOME_COMPANY_ALIASES = {
    "英伟达": "NVIDIA NVDA",
    "茅台": "贵州茅台 600519",
    "腾讯": "腾讯控股 Tencent 0700",
    "阿里巴巴": "Alibaba BABA 09988",
}


def title_from_markdown(markdown_text: str, fallback: str) -> str:
    for line in markdown_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip() or fallback
    return fallback


def encoded_href(path: Path) -> str:
    return quote(path.as_posix(), safe="/-._~")


def rewrite_markdown_href(href: str) -> str:
    """Rewrite relative *.md links to *.html; leave absolute URLs and anchors alone."""
    scheme, netloc, path, query, fragment = urlsplit(href)
    if scheme or netloc or not path:
        return href
    if path.lower().endswith(".md"):
        path = f"{path[:-3]}.html"
    return urlunsplit((scheme, netloc, path, query, fragment))


class MarkdownLinkRewriter(Treeprocessor):
    def run(self, root):
        for element in root.iter("a"):
            href = element.get("href")
            if href:
                rewritten = rewrite_markdown_href(href)
                if rewritten != href:
                    element.set("href", rewritten)
        return root


class MarkdownLinkRewriteExtension(Extension):
    def extendMarkdown(self, md):
        md.treeprocessors.register(MarkdownLinkRewriter(md), "md_link_rewrite", 0)


def monitor_stock_code(quote_code: str) -> str:
    """Use familiar stock codes while preserving leading zeros and share classes."""
    if quote_code.startswith("yahoo:"):
        return quote_code.removeprefix("yahoo:")
    prefix = quote_code[:2].lower()
    if prefix not in {"sh", "sz", "bj", "hk", "us", "kr", "jp"}:
        return quote_code.upper()
    code = quote_code[2:].upper()
    suffix = {"sh": ".SH", "sz": ".SZ", "bj": ".BJ", "hk": ".HK"}.get(prefix, "")
    return code + suffix


def load_monitor_labels(reports_dir: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """Keep presentation names separate from human-authored price monitoring rules."""
    data_dir = reports_dir.parent / "data"
    triggers = data_dir / "triggers.json"
    if not triggers.exists():
        return {}
    names_path = data_dir / "monitor-display-names.json"
    names = json.loads(names_path.read_text(encoding="utf-8")) if names_path.exists() else {}
    labels = {}
    for target in json.loads(triggers.read_text(encoding="utf-8")).get("targets", []):
        target_id = target["id"]
        full_name = target.get("name") or target_id
        short_names = names.get(target_id, {})
        for market, quote_code in (target.get("codes") or {}).items():
            language = "zh" if market in {"A", "H"} else "en"
            short_name = short_names.get(language) or full_name.split("（", 1)[0].split("(", 1)[0].strip()
            label = f"{short_name} · {monitor_stock_code(quote_code)}"
            aliases = " ".join([target_id, full_name, *short_names.values(), quote_code])
            labels[(full_name, market)] = (label, aliases)
    return labels


class MonitorTableEnhancer(Treeprocessor):
    dashboard_columns = {
        "优先级", "标的", "最新研究报告日期", "市场", "监控区间", "条件", "现价", "距边界", "状态", "币种",
    }

    def __init__(self, md, labels, dashboard):
        super().__init__(md)
        self.labels = labels
        self.dashboard = dashboard

    def run(self, root):
        for table in list(root.iter("table")):
            header = table.find("thead/tr")
            if header is None:
                continue
            columns = ["".join(cell.itertext()).strip() for cell in header]
            if not {"优先级", "标的", "监控区间"}.issubset(columns):
                continue
            table.set("data-monitor-table", "")
            if "市场" in columns:
                for row in table.findall("tbody/tr"):
                    cells = list(row)
                    if len(cells) != len(columns):
                        continue
                    cell = cells[columns.index("标的")]
                    name = "".join(cell.itertext()).strip()
                    market = "".join(cells[columns.index("市场")].itertext()).strip()
                    display = self.labels.get((name, market))
                    if display is None:
                        continue
                    label, aliases = display
                    link = cell.find("a")
                    href = link.get("href") if link is not None else None
                    cell.clear()
                    if href:
                        link = Element("a", {"href": href})
                        link.text = label
                        cell.append(link)
                    else:
                        cell.text = label
                    row.set("data-monitor-aliases", aliases)
                    row.set("data-monitor-code", label.rsplit(" · ", 1)[-1])
            if self.dashboard and table in root and self.dashboard_columns.issubset(columns):
                render_monitor_dashboard(root, table, columns)
                continue
            if "序号" in columns:
                continue
            number_header = Element("th", {"scope": "col"})
            number_header.text = "序号"
            header.insert(0, number_header)
            for number, row in enumerate(table.findall("tbody/tr"), start=1):
                cell = Element("td", {"class": "monitor-row-number"})
                cell.text = str(number)
                row.insert(0, cell)
        if self.dashboard:
            for node in root.findall("p"):
                if element_text(node) == "无已登记标的的价格监控记录。":
                    render_monitor_dashboard(root, node, [])
                    break
        return root


def element_text(element: Element) -> str:
    return "".join(element.itertext()).strip()


def render_monitor_row(row: Element, columns: list[str]) -> Element:
    cells = dict(zip(columns, row))
    values = {column: element_text(cell) for column, cell in cells.items()}
    market = values["市场"] or "-"
    priority = values["优先级"]
    status, _, qualifier = values["状态"].partition("（")
    qualifier = qualifier.rstrip("）")
    status_labels = {
        "TRIGGERED": "达到条件", "NEAR": "接近边界", "FAR": "未接近",
        "NO_DATA": "行情待核验", "NO_QUOTE": "暂无可用行情", "NO_ZONE": "未登记价格区间",
    }
    status_label = status_labels.get(status, status)
    display_status = qualifier if qualifier == "已解除" else status_label
    has_review = "买入条件" in values
    position = values.get("价格位置", "-")
    if has_review and status == "TRIGGERED" and position != "-":
        display_status = position
    result = Element("tr", {
        "role": "row", "data-market": market, "data-priority": priority,
        "data-research-date": values["最新研究报告日期"], "data-monitor-status": values["状态"],
        "data-monitor-aliases": row.get("data-monitor-aliases", ""),
    })

    if has_review:
        result.set("data-price-match", "true" if position in {"区间内", "符合上限"} else "false")
        result.set("data-buy-result", values["买入条件"])

    target = SubElement(result, "th", {"scope": "row", "role": "rowheader", "class": "monitor-target"})
    link = cells["标的"].find("a")
    href = link.get("href") if link is not None else None
    code = row.get("data-monitor-code", "")
    name = values["标的"].removesuffix(f" · {code}") if code else values["标的"]
    name_element = SubElement(target, "a" if href else "span", {"class": "monitor-name", "title": values["标的"]})
    if href:
        name_element.set("href", href)
    name_element.text = name
    if code:
        badge = SubElement(name_element, "span", {"class": "monitor-code"})
        badge.text = code

    for css_name, label in (("price", "现价"), ("condition", "条件"), ("distance", "距边界")):
        cell = SubElement(result, "td", {"class": f"monitor-{css_name}", "role": "cell"})
        SubElement(cell, "span", {"class": "monitor-mobile-label", "aria-hidden": "true"}).text = label
        value = values[label]
        if has_review and css_name == "condition":
            cell.set("title", values["监控区间"])
        SubElement(cell, "span").text = "—" if value == "-" else value
        if css_name == "price" and value != "-" and values["币种"] not in {"", "-"}:
            SubElement(cell, "span", {"class": "monitor-currency"}).text = values["币种"]

    state = SubElement(result, "td", {"class": "monitor-state", "role": "cell"})
    if priority in {"P0", "P1", "P2"}:
        SubElement(state, "span", {"class": "monitor-priority"}).text = priority
    state_label = SubElement(state, "span", {"class": "monitor-state-label"})
    state_label.text = display_status
    if qualifier and qualifier != display_status:
        state_label.set("title", qualifier)

    if has_review:
        review = SubElement(result, "td", {"class": "monitor-review", "role": "cell"})
        summary = values["经营等条件"]
        if summary != "-":
            label = summary.split()[0]
            if label in {"待核验", "核验中", "核验完成待同步", "核验失败", "需重新核验"}:
                result.set("data-verification-open", "true")
            details = SubElement(review, "details")
            toggle = SubElement(details, "summary", {"data-check-status": label})
            SubElement(toggle, "span", {"class": "monitor-mobile-label"}).text = "经营等条件"
            SubElement(toggle, "span").text = summary
            panel = SubElement(details, "div", {"class": "monitor-review-panel"})
            SubElement(panel, "div", {"class": "monitor-review-zone"}).text = values["监控区间"]
            content = SubElement(panel, "div", {"class": "monitor-checks"})
            # Preserve Markdown emphasis and line breaks from the report.
            content.text = cells["核验明细"].text
            content.extend(cells["核验明细"])
            for key in content.findall("strong"):
                if key.text in {"已满足", "未满足", "待核实"}:
                    key.set("data-check-status", key.text)
        else:
            review.text = "—"
        buy = SubElement(result, "td", {"class": "monitor-buy", "role": "cell"})
        SubElement(buy, "span", {"class": "monitor-mobile-label"}).text = "买入条件"
        SubElement(buy, "span", {"class": "monitor-buy-label"}).text = "—" if values["买入条件"] == "-" else values["买入条件"]

    trailing = [("research-date", "最新研究报告日期", "研究日期")]
    if not has_review:
        trailing.append(("zone", "监控区间", "区间"))
    for css_name, column, label in trailing:
        cell = SubElement(result, "td", {"class": f"monitor-{css_name}", "role": "cell"})
        SubElement(cell, "span", {"class": "monitor-mobile-label", "aria-hidden": "true"}).text = label
        value = values[column]
        SubElement(cell, "span").text = value if value not in {"", "-"} else "—"
    return result


def render_monitor_dashboard(root: Element, source: Element, columns: list[str]) -> None:
    preceding = list(root)[:list(root).index(source)]
    heading = root.find("h1")
    previous_section = next((node for node in preceding if node.tag == "h2"), None)
    metadata = next((node for node in preceding if node.find("strong") is not None), None)
    fields = {
        field.text: (field.tail or "").strip().lstrip("：:").strip()
        for field in metadata.findall("strong")
    } if metadata is not None else {}

    dashboard = Element("div", {"class": "monitor-dashboard", "data-monitor-dashboard": ""})
    intro = SubElement(dashboard, "header", {"class": "monitor-heading"})
    title = SubElement(intro, "h1", heading.attrib if heading is not None else {})
    title.text = "每日监控"
    snapshot = SubElement(intro, "div", {"class": "monitor-snapshot"})
    if cutoff := fields.get("数据截止时间"):
        SubElement(snapshot, "span", {"class": "monitor-updated"}).text = f"更新于 {cutoff.replace('（Asia/Shanghai）', ' 北京时间')}"
    if run_status := fields.get("运行状态"):
        label = {"OK": "行情正常", "DEGRADED": "部分行情待核验"}.get(run_status, run_status)
        SubElement(snapshot, "span", {"class": "monitor-health", "data-health": run_status}).text = label

    context = SubElement(intro, "div", {"class": "monitor-context"})
    if fields.get("摘要") or fields.get("数据源状态"):
        changes = SubElement(context, "details", {"name": "monitor-context"})
        SubElement(changes, "summary").text = "本次新增"
        panel = SubElement(changes, "div", {"class": "monitor-context-panel"})
        for field in ("摘要", "数据源状态"):
            if value := fields.get(field):
                SubElement(panel, "p").text = (
                    value.replace("新增价格", "价格事项").replace(" · 异常", " · 数据源异常")
                    if field == "摘要" else f"数据源 {value}"
                )
    notes = [node for node in preceding if node.tag == "blockquote"]
    if notes:
        rules = SubElement(context, "details", {"name": "monitor-context"})
        SubElement(rules, "summary").text = "监控口径"
        panel = SubElement(rules, "div", {"class": "monitor-context-panel"})
        for note in notes:
            for line in element_text(note).splitlines():
                if line.strip():
                    SubElement(panel, "p").text = line.strip()
    SubElement(context, "a", {"href": "index.html"}).text = "历史记录"

    table_attrib = {"data-monitor-dashboard-table": "", "role": "table", "aria-label": "价格监控记录"}
    has_review = "买入条件" in columns
    if has_review:
        table_attrib["aria-label"] = "价格及买入条件监控记录"
        table_attrib["data-monitor-reviews"] = ""
        SubElement(dashboard, "p", {"class": "monitor-guide"}).text = (
            "点击「经营等条件」查看逐项依据。「全部满足」只含首笔价格和经营等条件均通过的标的。"
            "新公告核验期间显示上次已发布的结果。"
        )
    if previous_section is not None and previous_section.get("id"):
        table_attrib["id"] = previous_section.get("id")
    table = SubElement(dashboard, "table", table_attrib)
    header = SubElement(SubElement(table, "thead", {"role": "rowgroup"}), "tr", {"role": "row"})
    headers = (
        ("标的 / 代码", "现价", "价格条件", "距边界", "价格状态", "经营等条件", "买入条件", "最新研究日期")
        if has_review else ("标的 / 代码", "现价", "触发条件", "距边界", "复核状态", "最新研究日期", "区间")
    )
    for label in headers:
        cell = SubElement(header, "th", {"scope": "col", "role": "columnheader"})
        cell.text = label
        if label == "最新研究日期":
            cell.set("data-monitor-research-sort", "")
    body = SubElement(table, "tbody", {"role": "rowgroup"})
    for row in source.findall("tbody/tr"):
        if len(row) == len(columns):
            body.append(render_monitor_row(row, columns))
    if not len(body):
        SubElement(dashboard, "p", {"class": "monitor-empty", "data-monitor-no-records": ""}).text = "暂无已登记的价格监控记录。"

    replaced = [node for node in (heading, metadata, previous_section, source, *notes) if node is not None]
    root[:] = [dashboard, *(node for node in root if node not in replaced)]


class MonitorTableExtension(Extension):
    def __init__(self, labels, dashboard):
        super().__init__()
        self.labels = labels
        self.dashboard = dashboard

    def extendMarkdown(self, md):
        md.treeprocessors.register(MonitorTableEnhancer(md, self.labels, self.dashboard), "monitor_table", 1)


def render_markdown(markdown_text: str, *, monitor_tables: bool = False, monitor_labels=None, monitor_dashboard=False) -> str:
    extensions = [*MARKDOWN_EXTENSIONS, MarkdownLinkRewriteExtension()]
    if monitor_tables:
        extensions.append(MonitorTableExtension(monitor_labels or {}, monitor_dashboard))
    renderer = markdown.Markdown(
        extensions=extensions,
        extension_configs={"toc": {"slugify": slugify_unicode}},
        output_format="html5",
    )
    return renderer.convert(markdown_text)


def render_site_nav(
    root_prefix: str,
    available_pinned: set[str] | None = None,
    current_nav: str | None = None,
) -> str:
    links: list[tuple[str, Path, str]] = []
    for filename, label in PINNED_NAV:
        if available_pinned is not None and filename not in available_pinned:
            continue
        links.append((label, Path("reports") / Path(filename).with_suffix(".html"), filename))
    links.append(("研究库", Path("index.html"), "index"))
    items = []
    for label, href, nav_key in links:
        current_attr = ' aria-current="page"' if current_nav == nav_key else ""
        items.append(
            f'<a href="{root_prefix}{encoded_href(href)}"{current_attr}>{html.escape(label)}</a>'
        )
    return "\n        ".join(items)


def available_pinned_filenames(report_links: list[tuple[Path, Path]]) -> set[str]:
    pinned_names = {filename for filename, _ in PINNED_NAV}
    return {
        source_relative.as_posix()
        for source_relative, _ in report_links
        if source_relative.as_posix() in pinned_names
    }


def render_page(
    title: str,
    body_html: str,
    root_prefix: str,
    page_class: str = "",
    available_pinned: set[str] | None = None,
    current_nav: str | None = None,
) -> str:
    escaped_title = html.escape(title)
    content_class = "content"
    if page_class:
        content_class = f"{content_class} {page_class}"
    library_assets = ""
    body_class = ""
    if page_class == "library-page":
        library_assets = (
            f'  <link rel="stylesheet" href="{root_prefix}assets/research-library.css">\n'
            f'  <script defer src="{root_prefix}assets/research-library.js"></script>\n'
        )
        body_class = ' class="library-shell"'
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="AI Berkshire 投资研究报告静态索引。">
  <title>{escaped_title}</title>
  <link rel="icon" href="{root_prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{root_prefix}assets/site.css">
  <script defer src="{root_prefix}assets/site.js"></script>
  <script type="module" src="{root_prefix}assets/monitor-table.mjs"></script>
{library_assets}</head>
<body{body_class}>
  <a class="skip-link" href="#main-content">跳到正文</a>
  <header class="site-header">
    <div class="site-header-inner">
      <a class="site-title" href="{root_prefix}index.html" aria-label="AI Berkshire Reports 首页">
        <span class="site-mark" aria-hidden="true">AI</span>
        <span class="site-title-text">AI Berkshire Reports</span>
      </a>
      <nav class="site-nav" aria-label="站点导航">
        {render_site_nav(root_prefix, available_pinned, current_nav)}
      </nav>
    </div>
  </header>
  <main id="main-content" class="{content_class}">
{body_html}
  </main>
  <footer class="site-footer">
    <p>仅用于学习和研究，不构成投资建议。</p>
  </footer>
  <button type="button" class="back-to-top" data-back-to-top aria-label="返回顶部" title="返回顶部" hidden>
    <span aria-hidden="true">↑</span>
  </button>
</body>
</html>
"""


def render_report(
    markdown_path: Path,
    output_path: Path,
    reports_dir: Path,
    output_dir: Path,
    available_pinned: set[str] | None = None,
    monitor_labels=None,
) -> None:
    markdown_text = markdown_path.read_text(encoding="utf-8")
    title = title_from_markdown(markdown_text, markdown_path.stem)
    source_relative = markdown_path.relative_to(reports_dir)
    root_prefix = "../" * (len(output_path.relative_to(output_dir).parents) - 1)
    current_nav = source_relative.as_posix()
    is_latest_monitor = current_nav == DAILY_MONITOR_LATEST
    if SCREEN_URL in markdown_text and (output_dir / SCREEN).is_file():
        markdown_text = markdown_text.replace(SCREEN_URL, root_prefix + SCREEN.as_posix())
    if "$" in markdown_text and source_relative.parent != Path("daily-monitor"):
        markdown_text = render_math(markdown_text)
    content_html = render_markdown(
        markdown_text,
        monitor_tables=source_relative.parent == Path("daily-monitor"),
        monitor_labels=monitor_labels if is_latest_monitor else None,
        monitor_dashboard=is_latest_monitor,
    )
    dashboard = 'data-monitor-dashboard=""' in content_html and is_latest_monitor
    breadcrumb_html = "" if dashboard else render_breadcrumb(source_relative.parent, root_prefix, title)
    body_html = f"""    {breadcrumb_html}
    <article class="report-article">
{content_html}
    </article>"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        render_page(
            title,
            body_html,
            root_prefix,
            "report-page monitor-page" if dashboard else "report-page",
            available_pinned,
            current_nav,
        ),
        encoding="utf-8",
    )


def tracked_report_files(reports_dir: Path) -> set[Path]:
    try:
        tracked = subprocess.check_output(
            ["git", "ls-files", "-z", "--", "."], cwd=reports_dir, stderr=subprocess.DEVNULL)
        intent_to_add = subprocess.check_output(
            ["git", "diff", "--relative", "--name-only", "--diff-filter=A", "-z", "--", "."],
            cwd=reports_dir, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.CalledProcessError):
        return set()
    return {Path(path.decode("utf-8", errors="surrogateescape"))
            for path in set(tracked.split(b"\0")) - set(intent_to_add.split(b"\0")) if path}


def copy_research_assets(root: Path, output: Path) -> None:
    """Keep repository-relative chart and shortlist links working on Pages."""
    assets = root / "assets"
    if not assets.is_dir() or assets.is_symlink():
        return
    for rel in tracked_report_files(assets):
        path = Path("assets") / rel
        if path != SCREEN and rel.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".csv"}:
            continue
        source = root / path
        if not source.is_file() or source.resolve() != source:
            continue
        dest = output / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)


def copy_static_assets(reports_dir: Path, output_reports_dir: Path) -> list[tuple[Path, Path]]:
    assets = []
    tracked = tracked_report_files(reports_dir)
    for source_path in sorted(reports_dir.rglob("*")):
        if not source_path.is_file() or source_path.suffix.lower() == ".md":
            continue
        relative_path = source_path.relative_to(reports_dir)
        output_path = relative_path
        if source_path.suffix.lower() not in STATIC_SUFFIX_ALLOWLIST:
            if (relative_path not in tracked or source_path.is_symlink()
                    or any(part.startswith(".") for part in relative_path.parts)):
                continue
            # Serve sources such as saved HTML and scripts as files, outside their active content types.
            output_path = relative_path.with_name(relative_path.name + ".download")
        target_path = output_reports_dir / output_path
        target_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, target_path)
        assets.append((relative_path, Path("reports") / output_path))
    return assets


def build_directory_tree(file_links: list[tuple[Path, Path]]) -> dict[Path, list[Path]]:
    children: dict[Path, set[Path]] = {Path("."): set()}
    for source, _ in file_links:
        for directory in source.parents:
            children.setdefault(directory, set())
            if directory != Path("."):
                children.setdefault(directory.parent, set()).add(directory)
    return {directory: sorted(subdirs) for directory, subdirs in children.items()}


def directory_members(
    report_links: list[tuple[Path, Path]], asset_links: list[tuple[Path, Path]]
) -> dict[Path, list[tuple[str, Path, str]]]:
    members = defaultdict(list)
    for kind, links in (("report", report_links), ("asset", asset_links)):
        for source, target in links:
            members[source.parent].append((source.name, target, kind))
    return members


def download_attribute(label: str, href: Path) -> str:
    return f' download="{html.escape(label)}"' if href.suffix == ".download" else ""


def render_navigation_list(items: list[tuple[str, Path, str]]) -> str:
    if not items:
        return '        <li class="empty">暂无内容</li>'
    rows = []
    for label, href, item_type in items:
        rows.append(
            f'        <li class="{item_type}" data-search-item>'
            f'<a href="{encoded_href(href)}"{download_attribute(label, href)}>'
            f'<span class="item-label">{html.escape(label)}</span>'
            f"</a></li>"
        )
    return "\n".join(rows)


def output_root_prefix(output_path: Path, output_dir: Path) -> str:
    return "../" * (len(output_path.relative_to(output_dir).parents) - 1)


def render_breadcrumb(source_relative_dir: Path, root_prefix: str, current_label: str | None = None) -> str:
    if source_relative_dir == Path(".") and current_label is None:
        return ""

    parts = [f'<a href="{root_prefix}index.html">研究库</a>']
    accumulated = Path()
    for directory_name in source_relative_dir.parts:
        accumulated = accumulated / directory_name
        href = f'{root_prefix}{encoded_href(Path("reports") / accumulated / "index.html")}'
        parts.append(f'<a href="{href}">{html.escape(directory_name)}</a>')

    if current_label is not None:
        parts.append(f'<span aria-current="page">{html.escape(current_label)}</span>')
    elif source_relative_dir != Path("."):
        current = parts.pop()
        label = html.escape(source_relative_dir.parts[-1])
        parts.append(current.replace(f">{label}</a>", f' aria-current="page">{label}</a>'))

    return f'<nav class="breadcrumb" aria-label="面包屑">{"<span>/</span>".join(parts)}</nav>'


def render_library_columns(
    reports_dir: Path, report_links: list[tuple[Path, Path]], directory_tree: dict[Path, list[Path]],
    members: dict[Path, list[tuple[str, Path, str]]],
) -> str:
    index_path = reports_dir / "index.json"
    entries = json.loads(index_path.read_text(encoding="utf-8"))["reports"] if index_path.is_file() else []
    href_by_path = {Path("reports") / source: target for source, target in report_links}
    groups: dict[str, dict[str, list[str]]] = {bucket: {} for bucket in HOME_GROUP_ORDER}
    recent_reports: dict[str, list[tuple[str, Path, str]]] = defaultdict(list)
    keywords: dict[tuple[str, str], set[str]] = {}
    directory_roots: dict[tuple[str, str], set[Path]] = defaultdict(set)
    loose_files: dict[tuple[str, str], list[tuple[str, Path, str]]] = defaultdict(list)
    titles = {Path(entry["path"]).with_suffix(".html"): entry["title"] for entry in entries}

    for entry in entries:
        bucket = entry["bucket"]
        path = Path(entry["path"])
        href = href_by_path.get(path)
        if bucket not in groups or not href:
            continue
        original_name = entry["group"]
        if path.parts[1] in {"daily-monitor", "trigger-scan"} or path.name == "portfolio-latest.md":
            continue

        name = original_name
        if bucket == "专题":
            base_name = re.sub(r"-20\d{6}$", "", name)
            name = HOME_TOPIC_NAMES.get(base_name, base_name)
        terms = keywords.setdefault((bucket, name), set())
        terms.update((original_name, entry.get("ticker", ""), HOME_COMPANY_ALIASES.get(name, "")))
        if len(path.parts) > 2:
            root = Path(path.parts[1])
            directory_roots[bucket, name].add(root)
            terms.add(root.name)
        else:
            loose_files[bucket, name].append((path.name, href, "report"))
        dates = groups[bucket].setdefault(name, [])
        if entry["type"] != "底稿":
            dates.append(entry["date"])
            if entry["date"] and entry["type"] not in {"公众号", "导读"}:
                recent_reports[bucket].append((entry["date"], href, entry["title"]))

    columns = []
    for bucket, column_id, unit in (("公司", "company", "家"), ("专题", "topic", "个")):
        first_groups = HOME_GROUP_ORDER[bucket]
        by_recent = sorted(
            groups[bucket], key=lambda name: max(groups[bucket][name], default=""), reverse=True
        )
        ordered_names = [name for name in first_groups if name in groups[bucket]]
        ordered_names.extend(name for name in by_recent if name not in first_groups)
        group_html = [
            render_library_group(
                column_id, name, len(groups[bucket][name]), keywords[bucket, name],
                render_library_files(
                    directory_roots[bucket, name], loose_files[bucket, name], directory_tree, members, titles
                ),
                position == 0,
            )
            for position, name in enumerate(ordered_names)
        ]
        recent_html = render_library_recent(column_id, recent_reports[bucket])
        empty = " hidden" if group_html else ""
        columns.append(f"""      <section class="library-column" id="library-{column_id}" data-library-column data-unit="{unit}" aria-labelledby="library-{column_id}-title">
        <div class="library-column-heading">
          <h2 id="library-{column_id}-title">按{bucket}</h2>
          <span class="library-count" data-library-count>{len(group_html)} {unit}</span>
        </div>
{recent_html}
{chr(10).join(group_html)}
        <p class="library-empty" data-library-empty{empty}>暂无匹配的{bucket}、目录或文件。</p>
      </section>""")
    return "\n".join(columns)


def render_library_recent(column_id: str, reports: list[tuple[str, Path, str]]) -> str:
    if not reports:
        return ""
    rows = []
    for date, href, title in sorted(reports, reverse=True)[:5]:
        date_label = html.escape(date)
        rows.append(
            f'            <li><a href="{encoded_href(href)}">{html.escape(title)}</a>'
            f'<time datetime="{date_label}">{date_label}</time></li>'
        )
    return f"""        <section class="library-recent" aria-labelledby="library-{column_id}-recent-title">
          <h3 id="library-{column_id}-recent-title">最近研究</h3>
          <ul>
{chr(10).join(rows)}
          </ul>
        </section>"""


def render_library_files(
    roots: set[Path], loose_files: list[tuple[str, Path, str]],
    directory_tree: dict[Path, list[Path]], members: dict[Path, list[tuple[str, Path, str]]],
    titles: dict[Path, str],
) -> str:
    def render_files(files: list[tuple[str, Path, str]]) -> str:
        rows = []
        for name, href, _ in sorted(files):
            title = titles.get(href)
            title_attr = f' title="{html.escape(title)}"' if title else ""
            rows.append(
                f'<li><a href="{encoded_href(href)}"{title_attr}{download_attribute(name, href)}>'
                f'{html.escape(name)}</a></li>'
            )
        return "".join(rows)

    def render_contents(directory: Path) -> str:
        return (
            "".join(render_folder(child) for child in directory_tree[directory])
            + render_files(members[directory])
        )

    def render_folder(path: Path, show_children: bool = False) -> str:
        name = html.escape(path.name)
        open_attr = " open" if show_children else ""
        return (
            f'<li><details{open_attr}><summary>{name}/</summary>'
            f'<ul>{render_contents(path)}</ul></details></li>'
        )

    if len(roots) == 1:
        folders = render_contents(next(iter(roots)))
    else:
        folders = "".join(render_folder(root, show_children=True) for root in sorted(roots))
    return f'<ul class="library-file-tree">{folders}{render_files(loose_files)}</ul>'


def render_library_group(
    column_id: str, name: str, report_count: int, keywords: set[str],
    files: str, initially_open: bool,
) -> str:
    open_attr = " open" if initially_open else ""
    label = html.escape(name)
    aliases = html.escape(" ".join(sorted(keywords)))
    count_label = f"{report_count} 篇" if report_count else "目录"
    return f"""        <details class="library-group" name="library-{column_id}" data-library-keywords="{aliases}"{open_attr}>
          <summary><span data-library-name>{label}</span><span class="library-count" data-library-report-count>{count_label}</span></summary>
          <div class="library-group-body">
            {files}
          </div>
        </details>"""


def render_library_home(
    reports_dir: Path, output_dir: Path, report_links: list[tuple[Path, Path]],
    directory_tree: dict[Path, list[Path]], members: dict[Path, list[tuple[str, Path, str]]],
    available_pinned: set[str],
) -> None:
    report_index_link = (
        '<a href="reports/README.html">研究报告索引</a>'
        if any(source == Path("README.md") for source, _ in report_links)
        else ""
    )
    body = f"""    <div class="library-intro">
      <h1>研究库</h1>
      <div class="library-search">
        <label class="library-visually-hidden" for="library-search">搜索公司、专题、目录或文件</label>
        <input id="library-search" type="search" placeholder="搜索公司、专题、目录或文件" autocomplete="off" disabled>
      </div>
    </div>
    <nav class="library-links" aria-label="研究库快捷入口">
      <a href="archive.html">全部归档 →</a>
      {report_index_link}
      <a class="library-topic-jump" href="#library-topic">跳到专题 ↓</a>
    </nav>
    <p class="library-visually-hidden" id="library-status" role="status"></p>
    <div class="library-columns">
{render_library_columns(reports_dir, report_links, directory_tree, members)}
    </div>"""
    (output_dir / "index.html").write_text(
        render_page("AI Berkshire Reports · 研究库", body, "", "library-page", available_pinned, "index"),
        encoding="utf-8",
    )


def render_directory_index(
    source_relative_dir: Path,
    output_path: Path,
    output_dir: Path,
    directories: list[Path],
    files: list[tuple[str, Path, str]],
    total_reports: int,
    available_pinned: set[str],
) -> None:
    directory_items = []
    for directory in directories:
        if source_relative_dir == Path("."):
            directory_href = Path("reports") / directory / "index.html"
        else:
            directory_href = Path(directory.name) / "index.html"
        directory_items.append((f"{directory.name}/", directory_href, "directory"))
    report_items = sorted(item for item in files if item[2] == "report")
    asset_items = sorted(item for item in files if item[2] == "asset")

    if source_relative_dir == Path("."):
        title = "全部归档"
        subtitle = "浏览原有报告与目录。"
        eyebrow = "归档"
    else:
        title = source_relative_dir.as_posix()
        subtitle = "当前目录下的报告、附件与子目录。"
        eyebrow = "目录"
    breadcrumb_html = render_breadcrumb(source_relative_dir, output_root_prefix(output_path, output_dir))
    visible_items = len(directory_items) + len(files)
    file_sections = []
    for label, section_id, items in (("报告", "reports", report_items), ("附件", "assets", asset_items)):
        if items or (section_id == "reports" and not asset_items):
            file_sections.append(f"""        <section class="report-list" aria-labelledby="{section_id}-title">
          <h2 id="{section_id}-title">{label} <span>{len(items)}</span></h2>
          <ul data-filter-list>
{render_navigation_list(items)}
          </ul>
        </section>""")
    body_html = f"""    <section class="index-hero">
      {breadcrumb_html}
      <p class="hero-eyebrow">{eyebrow}</p>
      <h1>{html.escape(title)}</h1>
      <p>{subtitle}</p>
      <dl class="hero-stats" aria-label="索引统计">
        <div>
          <dt>全部报告</dt>
          <dd>{total_reports}</dd>
        </div>
        <div>
          <dt>当前目录报告</dt>
          <dd>{len(report_items)}</dd>
        </div>
        <div>
          <dt>子目录</dt>
          <dd>{len(directory_items)}</dd>
        </div>
      </dl>
    </section>
    <section class="index-tools" aria-labelledby="filter-title">
      <div>
        <h2 id="filter-title">筛选当前页</h2>
        <p id="filter-status" class="filter-status" data-filter-status aria-live="polite">共 {visible_items} 个条目</p>
      </div>
      <div class="filter-field">
        <label class="filter-label" for="report-filter">关键词</label>
        <input id="report-filter" data-report-filter type="search" autocomplete="off" aria-describedby="filter-status">
      </div>
    </section>
    <p class="filter-empty" data-filter-empty hidden>没有匹配的条目。</p>
    <div class="index-sections">
      <section class="report-list" aria-labelledby="folders-title">
        <h2 id="folders-title">目录 <span>{len(directory_items)}</span></h2>
        <ul data-filter-list>
{render_navigation_list(directory_items)}
        </ul>
      </section>
      <div>
{chr(10).join(file_sections)}
      </div>
    </div>"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        render_page(
            title,
            body_html,
            output_root_prefix(output_path, output_dir),
            "index-page",
            available_pinned,
        ),
        encoding="utf-8",
    )


def render_indexes(
    report_links: list[tuple[Path, Path]],
    directory_tree: dict[Path, list[Path]],
    members: dict[Path, list[tuple[str, Path, str]]],
    output_dir: Path,
    available_pinned: set[str],
) -> None:
    for source_relative_dir, subdirs in sorted(directory_tree.items()):
        if source_relative_dir == Path("."):
            output_path = output_dir / "archive.html"
            local_files = [item for item in members[source_relative_dir] if item[2] == "report"]
        else:
            output_path = output_dir / "reports" / source_relative_dir / "index.html"
            local_files = [(label, Path(target.name), kind)
                           for label, target, kind in members[source_relative_dir]]
        render_directory_index(
            source_relative_dir,
            output_path,
            output_dir,
            subdirs,
            local_files,
            len(report_links),
            available_pinned,
        )


def write_styles(output_dir: Path) -> None:
    assets_dir = output_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "site.css").write_text(
        ".report-article .math{overflow-x:auto;text-align:center;padding:.6rem}\n"
        """* {
  box-sizing: border-box;
}

:root {
  color-scheme: light;
  --bg: #f6f7f3;
  --surface: #fffefa;
  --surface-subtle: #eef2ea;
  --text: #1d221d;
  --muted: #5d665f;
  --line: #d9dfd4;
  --line-strong: #b9c2b4;
  --accent: #315f52;
  --accent-strong: #21483e;
  --accent-warm: #815c2d;
  --accent-soft: rgba(49, 95, 82, 0.08);
  --code-bg: #e9ede4;
  --shadow: 0 16px 36px rgba(31, 42, 31, 0.08);
  --page-gutter: clamp(16px, 3vw, 48px);
}

html {
  scroll-padding-top: 76px;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  font-size: 17px;
  line-height: 1.74;
  text-rendering: optimizeLegibility;
}

a {
  color: var(--accent);
  text-decoration-thickness: 0.08em;
  text-underline-offset: 0.18em;
}

a:hover {
  color: var(--accent-strong);
}

a:focus-visible,
button:focus-visible,
input:focus-visible {
  outline: 3px solid rgba(49, 95, 82, 0.32);
  outline-offset: 3px;
}

.skip-link {
  position: fixed;
  left: 16px;
  top: 12px;
  z-index: 100;
  transform: translateY(-150%);
  border-radius: 6px;
  background: var(--text);
  padding: 8px 12px;
  color: var(--surface);
  font-size: 14px;
  font-weight: 700;
  text-decoration: none;
}

.skip-link:focus {
  transform: translateY(0);
}

.site-header {
  position: sticky;
  top: 0;
  z-index: 10;
  border-bottom: 1px solid var(--line);
  background: rgba(246, 247, 243, 0.94);
  backdrop-filter: blur(12px);
}

.site-header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  margin: 0 auto;
  padding: 12px var(--page-gutter);
  gap: 12px 16px;
}

.site-title {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
  color: var(--text);
  font-size: 15px;
  font-weight: 700;
  text-decoration: none;
}

.site-title-text {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.site-mark {
  display: inline-grid;
  place-items: center;
  width: 30px;
  height: 30px;
  border: 1px solid var(--line-strong);
  border-radius: 6px;
  background: var(--surface);
  color: var(--accent-strong);
  font-size: 12px;
  letter-spacing: 0;
}

.site-nav {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: flex-end;
  gap: 8px 12px;
  font-size: 14px;
  font-weight: 650;
}

.site-nav a {
  color: var(--muted);
  text-decoration: none;
  padding: 6px 2px;
}

.site-nav a:hover {
  color: var(--accent-strong);
}

.site-nav a[aria-current="page"] {
  color: var(--text);
}

.content {
  width: 100%;
  max-width: none;
  margin: 0 auto;
  padding: 40px var(--page-gutter) 76px;
}

.index-hero {
  margin-bottom: 24px;
  border-bottom: 1px solid var(--line);
  padding-bottom: 28px;
}

.hero-eyebrow {
  margin: 0 0 12px;
  color: var(--accent-warm);
  font-size: 13px;
  font-weight: 760;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.index-hero h1,
.content h1 {
  margin: 0 0 14px;
  font-size: 40px;
  line-height: 1.16;
  letter-spacing: 0;
}

.index-hero > p {
  max-width: 72ch;
  margin: 0;
  color: var(--muted);
}

.hero-stats {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1px;
  margin: 28px 0 0;
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--line);
}

.hero-stats div {
  background: var(--surface);
  padding: 16px;
}

.hero-stats dt {
  color: var(--muted);
  font-size: 13px;
  font-weight: 700;
}

.hero-stats dd {
  margin: 4px 0 0;
  color: var(--text);
  font-size: 28px;
  font-weight: 780;
  line-height: 1.15;
}

.content h2 {
  margin-top: 44px;
  border-bottom: 1px solid var(--line);
  padding-bottom: 10px;
  font-size: 24px;
  line-height: 1.3;
}

.content h3 {
  margin-top: 32px;
  font-size: 21px;
}

.content p,
.content ul,
.content ol,
.content table,
.content blockquote,
.content pre {
  margin-top: 0;
  margin-bottom: 18px;
}

.index-tools {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(220px, 420px);
  align-items: end;
  gap: 16px;
  margin: 28px 0;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--surface);
  padding: 18px;
  box-shadow: var(--shadow);
}

.index-tools h2 {
  margin: 0 0 4px;
  border: 0;
  padding: 0;
  font-size: 18px;
}

.filter-status {
  margin: 0;
  color: var(--muted);
  font-size: 14px;
}

.filter-field {
  min-width: 0;
}

.filter-label {
  display: block;
  margin-bottom: 6px;
  color: var(--muted);
  font-size: 13px;
  font-weight: 720;
}

[data-report-filter],
[data-monitor-search] {
  width: 100%;
  min-height: 44px;
  border: 1px solid var(--line-strong);
  border-radius: 6px;
  background: var(--surface);
  padding: 10px 12px;
  color: var(--text);
  font: inherit;
}

.monitor-filter {
  margin-bottom: 14px;
}

.monitor-filter .filter-status {
  margin-top: 8px;
}

.monitor-row-number {
  color: var(--muted);
  text-align: right;
  font-variant-numeric: tabular-nums;
}

[data-monitor-table] th,
[data-monitor-table] td {
  white-space: nowrap;
}

.filter-empty {
  border: 1px dashed var(--line-strong);
  border-radius: 8px;
  background: var(--surface);
  padding: 18px;
  color: var(--muted);
}

.action-filter {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 10px;
  margin: 0 0 14px;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--surface);
  padding: 12px 14px;
}

.action-filter-label {
  color: var(--muted);
  font-size: 13px;
  font-weight: 720;
}

.action-filter-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.action-filter-button {
  min-height: 36px;
  border: 1px solid var(--line-strong);
  border-radius: 6px;
  background: var(--surface);
  padding: 6px 12px;
  color: var(--text);
  cursor: pointer;
  font: inherit;
  font-size: 14px;
  font-weight: 650;
}

.action-filter-button:hover {
  border-color: var(--accent);
  background: var(--accent-soft);
}

.action-filter-button[aria-pressed="true"] {
  border-color: var(--accent);
  background: var(--accent);
  color: var(--surface);
}

.action-filter-status {
  margin-left: auto;
  color: var(--muted);
  font-size: 13px;
}

.action-filter-empty {
  margin: 0 0 14px;
  border: 1px dashed var(--line-strong);
  border-radius: 8px;
  background: var(--surface);
  padding: 14px 16px;
  color: var(--muted);
  font-size: 14px;
}

.index-sections {
  display: grid;
  grid-template-columns: minmax(280px, 0.8fr) minmax(0, 1.2fr);
  gap: 28px;
  align-items: start;
}

.report-list {
  min-width: 0;
}

.report-list h2 {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  margin-top: 10px;
}

.report-list h2 span {
  color: var(--muted);
  font-size: 14px;
  font-weight: 650;
}

.report-list ul {
  margin: 0;
  padding: 0;
  list-style: none;
}

.report-list li {
  border-bottom: 1px solid var(--line);
}

.report-list a {
  display: block;
  padding: 14px 0;
  color: var(--text);
  text-decoration: none;
  overflow-wrap: anywhere;
}

.report-list a:hover .item-label {
  color: var(--accent-strong);
  text-decoration: underline;
  text-decoration-thickness: 0.08em;
  text-underline-offset: 0.2em;
}

.item-label {
  min-width: 0;
}

.report-list li.directory .item-label {
  font-weight: 720;
}

.report-list li.empty {
  padding: 12px 0;
  color: var(--muted);
}

.breadcrumb {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 16px;
  color: var(--muted);
  font-size: 14px;
}

.breadcrumb a {
  color: var(--muted);
  text-decoration: none;
}

.breadcrumb a:hover {
  color: var(--accent-strong);
  text-decoration: underline;
  text-underline-offset: 0.18em;
}

.breadcrumb [aria-current="page"] {
  color: var(--text);
  font-weight: 650;
}

.report-page {
  max-width: none;
}

.report-article {
  border-top: 1px solid var(--line);
  padding-top: 28px;
}

.report-article > h1:first-child {
  margin-top: 0;
}

.report-article > p,
.report-article > ul,
.report-article > ol,
.report-article > blockquote {
  max-width: 80ch;
}

.content hr {
  border: 0;
  border-top: 1px solid var(--line);
  margin: 32px 0;
}

code {
  border-radius: 4px;
  background: var(--code-bg);
  padding: 0.12em 0.32em;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.92em;
}

pre {
  overflow-x: auto;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: #1f2724;
  padding: 16px;
  color: #f5f5f5;
}

pre code {
  background: transparent;
  padding: 0;
  color: inherit;
}

.mermaid-figure {
  min-width: 0;
  margin: 24px 0;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--surface);
}

.mermaid-viewport {
  overflow-x: auto;
  padding: 20px;
}

.mermaid-viewport > svg {
  display: block;
  height: auto;
  margin: 0 auto;
}

.mermaid-viewport p {
  margin: 0;
  max-width: none;
}

.mermaid-figure figcaption,
.mermaid-figure details {
  padding: 8px 16px;
  color: var(--muted);
  font-size: 14px;
}

.mermaid-figure summary {
  cursor: pointer;
}

.mermaid-figure pre {
  margin: 12px 0;
}

.mermaid-fallback {
  color: var(--muted);
  font-size: 14px;
}

blockquote {
  margin-left: 0;
  border-left: 4px solid var(--accent);
  background: rgba(49, 95, 82, 0.08);
  padding: 14px 18px;
  color: #2c332d;
}

table {
  display: block;
  width: 100%;
  max-width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  border-collapse: collapse;
}

th,
td {
  border: 1px solid var(--line);
  padding: 9px 11px;
  vertical-align: top;
}

th {
  background: var(--surface-subtle);
  font-weight: 750;
}

img {
  max-width: 100%;
  height: auto;
  border-radius: 6px;
}

.site-footer {
  border-top: 1px solid var(--line);
  color: var(--muted);
  font-size: 14px;
}

.site-footer p {
  width: 100%;
  max-width: none;
  margin: 0 auto;
  padding: 18px var(--page-gutter) 28px;
}

.back-to-top {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 20;
  display: grid;
  place-items: center;
  width: 44px;
  height: 44px;
  border: 1px solid var(--line-strong);
  border-radius: 999px;
  background: var(--surface);
  color: var(--accent-strong);
  box-shadow: var(--shadow);
  cursor: pointer;
  font-size: 20px;
  line-height: 1;
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.back-to-top:hover {
  border-color: var(--accent);
  background: var(--accent);
  color: var(--surface);
}

.back-to-top:active {
  transform: translateY(1px);
}

@media (max-width: 900px) {
  .index-tools,
  .index-sections {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  body {
    font-size: 16px;
  }

  .site-header-inner {
    flex-wrap: wrap;
    align-items: flex-start;
  }

  .site-title {
    flex: 1 1 auto;
    max-width: 100%;
  }

  .site-nav {
    flex: 1 1 100%;
    justify-content: flex-start;
  }

  .content {
    padding-top: 26px;
    padding-bottom: 64px;
  }

  .index-hero h1,
  .content h1 {
    font-size: clamp(26px, 8vw, 30px);
  }

  .hero-stats {
    grid-template-columns: 1fr;
    margin-top: 22px;
  }

  .hero-stats dd {
    font-size: 24px;
  }

  .action-filter-status {
    margin-left: 0;
    width: 100%;
  }

  .back-to-top {
    right: 16px;
    bottom: 16px;
  }
}

@media (max-width: 380px) {
  .site-title-text {
    display: none;
  }
}

@media (prefers-reduced-motion: reduce) {
  .back-to-top {
    transition: none;
  }
}
""",
        encoding="utf-8",
    )
    with (assets_dir / "site.css").open("a", encoding="utf-8") as stylesheet:
        stylesheet.write("\n" + (Path(__file__).parent / "pages/monitor-table.css").read_text(encoding="utf-8"))
    (assets_dir / "favicon.svg").write_text(
        """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="12" fill="#fffefa"/>
  <path d="M14 48 28 16h8l14 32h-8l-3-8H25l-3 8h-8Zm14-15h8l-4-11-4 11Z" fill="#315f52"/>
</svg>
""",
        encoding="utf-8",
    )


def write_scripts(output_dir: Path) -> None:
    assets_dir = output_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "site.js").write_text(
        """(() => {
  const initMermaid = async () => {
    const blocks = Array.from(document.querySelectorAll("pre > code.language-mermaid"));
    if (!blocks.length) {
      return;
    }

    const showFallback = (pre, message) => {
      const note = document.createElement("p");
      note.className = "mermaid-fallback";
      note.setAttribute("role", "status");
      note.textContent = message;
      pre.before(note);
    };

    let mermaid;
    try {
      // Pinned version; render API: https://mermaid.js.org/config/usage.html#api-usage
      ({ default: mermaid } = await import("https://cdn.jsdelivr.net/npm/mermaid@12.3.0/dist/mermaid.esm.min.mjs"));
      await document.fonts.ready;
      const colors = getComputedStyle(document.documentElement);
      mermaid.initialize({
        startOnLoad: false,
        securityLevel: "strict",
        suppressErrorRendering: true,
        theme: "base",
        fontFamily: getComputedStyle(document.body).fontFamily,
        themeVariables: {
          fontSize: "16px",
          primaryColor: colors.getPropertyValue("--surface-subtle").trim(),
          primaryTextColor: colors.getPropertyValue("--text").trim(),
          primaryBorderColor: colors.getPropertyValue("--accent").trim(),
          lineColor: colors.getPropertyValue("--muted").trim(),
        },
      });
    } catch {
      blocks.forEach((code) => showFallback(code.parentElement, "图表加载失败，已保留源码。"));
      return;
    }

    for (const [index, code] of blocks.entries()) {
      const pre = code.parentElement;
      const figure = document.createElement("figure");
      figure.className = "mermaid-figure";
      const viewport = document.createElement("div");
      viewport.className = "mermaid-viewport";
      viewport.tabIndex = 0;
      viewport.setAttribute("role", "region");
      viewport.setAttribute("aria-label", "报告图表，可横向滚动");
      figure.appendChild(viewport);
      pre.before(figure);

      try {
        const { svg } = await mermaid.render(`report-diagram-${index + 1}`, code.textContent || "", viewport);
        viewport.innerHTML = svg;
        const diagram = viewport.querySelector("svg");
        const width = diagram.viewBox.baseVal.width;
        if (width > 0) {
          diagram.style.width = `${width}px`;
          diagram.style.maxWidth = "none";
        }
        const caption = document.createElement("figcaption");
        caption.textContent = "图表超出宽度时可横向滚动。";
        const details = document.createElement("details");
        const summary = document.createElement("summary");
        summary.textContent = "查看图表源码";
        details.appendChild(summary);
        details.appendChild(pre);
        figure.append(caption, details);
      } catch {
        figure.remove();
        showFallback(pre, "此图表暂时无法渲染，已保留源码。");
      }
    }
  };

  const initReportFilter = () => {
    const input = document.querySelector("[data-report-filter]");
    if (!input) {
      return;
    }

    const items = Array.from(document.querySelectorAll("[data-search-item]"));
    const status = document.querySelector("[data-filter-status]");
    const empty = document.querySelector("[data-filter-empty]");
    const total = items.length;

    const normalize = (value) => value.trim().toLocaleLowerCase("zh-CN");

    const update = () => {
      const query = normalize(input.value);
      let visible = 0;

      for (const item of items) {
        const text = normalize(item.textContent || "");
        const matched = query === "" || text.includes(query);
        item.hidden = !matched;
        if (matched) {
          visible += 1;
        }
      }

      if (status) {
        status.textContent = query === "" ? `共 ${total} 个条目` : `显示 ${visible} / ${total} 个结果`;
      }

      if (empty) {
        empty.hidden = visible !== 0;
      }
    };

    input.addEventListener("input", update);
    update();
  };

  const ACTION_ORDER = ["买入", "分批", "观望", "回避"];

  const initActionColumnFilter = () => {
    const tables = Array.from(document.querySelectorAll(".report-article table"));

    for (const table of tables) {
      const headerCells = Array.from(table.querySelectorAll("thead th"));
      if (!headerCells.length) {
        continue;
      }

      const actionIndex = headerCells.findIndex((cell) => (cell.textContent || "").trim() === "动作");
      if (actionIndex < 0) {
        continue;
      }

      const rows = Array.from(table.querySelectorAll("tbody tr"));
      if (!rows.length) {
        continue;
      }

      const actionCounts = new Map();
      for (const row of rows) {
        const cell = row.children[actionIndex];
        const action = (cell?.textContent || "").trim();
        row.dataset.action = action;
        if (!action) {
          continue;
        }
        actionCounts.set(action, (actionCounts.get(action) || 0) + 1);
      }

      const actions = Array.from(actionCounts.keys()).sort((left, right) => {
        const leftRank = ACTION_ORDER.indexOf(left);
        const rightRank = ACTION_ORDER.indexOf(right);
        const leftScore = leftRank === -1 ? ACTION_ORDER.length : leftRank;
        const rightScore = rightRank === -1 ? ACTION_ORDER.length : rightRank;
        if (leftScore !== rightScore) {
          return leftScore - rightScore;
        }
        return left.localeCompare(right, "zh-CN");
      });

      if (!actions.length) {
        continue;
      }

      const bar = document.createElement("div");
      bar.className = "action-filter";
      bar.setAttribute("role", "group");
      bar.setAttribute("aria-label", "按动作筛选");

      const label = document.createElement("span");
      label.className = "action-filter-label";
      label.textContent = "动作筛选";
      bar.appendChild(label);

      const buttons = document.createElement("div");
      buttons.className = "action-filter-buttons";

      const makeButton = (value, text) => {
        const button = document.createElement("button");
        button.type = "button";
        button.className = "action-filter-button";
        button.dataset.actionFilter = value;
        button.setAttribute("aria-pressed", "false");
        button.textContent = text;
        buttons.appendChild(button);
        return button;
      };

      makeButton("", `全部 (${rows.length})`);
      for (const action of actions) {
        makeButton(action, `${action} (${actionCounts.get(action)})`);
      }
      bar.appendChild(buttons);

      const status = document.createElement("span");
      status.className = "action-filter-status";
      status.setAttribute("aria-live", "polite");
      bar.appendChild(status);

      const empty = document.createElement("p");
      empty.className = "action-filter-empty";
      empty.hidden = true;
      empty.textContent = "没有匹配该动作的标的。";

      table.parentNode?.insertBefore(bar, table);
      table.parentNode?.insertBefore(empty, table);

      const syncUrl = (action) => {
        const url = new URL(window.location.href);
        if (action) {
          url.searchParams.set("action", action);
        } else {
          url.searchParams.delete("action");
        }
        window.history.replaceState(null, "", url);
      };

      const applyFilter = (action, updateUrl = true) => {
        let visible = 0;
        for (const row of rows) {
          const matched = action === "" || row.dataset.action === action;
          row.hidden = !matched;
          if (matched) {
            visible += 1;
          }
        }

        for (const button of buttons.querySelectorAll("[data-action-filter]")) {
          button.setAttribute("aria-pressed", button.dataset.actionFilter === action ? "true" : "false");
        }

        status.textContent =
          action === "" ? `共 ${rows.length} 条` : `显示 ${visible} / ${rows.length} 条 · ${action}`;
        empty.hidden = visible !== 0;

        if (updateUrl) {
          syncUrl(action);
        }
      };

      buttons.addEventListener("click", (event) => {
        const target = event.target;
        if (!(target instanceof HTMLElement)) {
          return;
        }
        const button = target.closest("[data-action-filter]");
        if (!(button instanceof HTMLElement)) {
          return;
        }
        applyFilter(button.dataset.actionFilter || "");
      });

      const initial = new URLSearchParams(window.location.search).get("action") || "";
      const initialAction = actions.includes(initial) ? initial : "";
      applyFilter(initialAction, false);
    }
  };

  const initBackToTop = () => {
    const button = document.querySelector("[data-back-to-top]");
    if (!button) {
      return;
    }

    const threshold = 320;
    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    const toggleVisibility = () => {
      button.hidden = window.scrollY < threshold;
    };

    button.addEventListener("click", () => {
      window.scrollTo({
        top: 0,
        behavior: prefersReducedMotion ? "auto" : "smooth",
      });
    });

    toggleVisibility();
    window.addEventListener("scroll", toggleVisibility, { passive: true });
  };

  initReportFilter();
  initActionColumnFilter();
  initBackToTop();
  initMermaid();
})();
""",
        encoding="utf-8",
    )
    shutil.copyfile(Path(__file__).parent / "pages/monitor-table.mjs", assets_dir / "monitor-table.mjs")


def build_site(reports_dir: Path | str, output_dir: Path | str) -> None:
    reports_dir = Path(reports_dir).resolve()
    output_dir = Path(output_dir).resolve()
    output_reports_dir = output_dir / "reports"

    if not reports_dir.is_dir():
        raise FileNotFoundError(f"reports directory not found: {reports_dir}")

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")

    copy_research_assets(reports_dir.parent, output_dir)
    report_links: list[tuple[Path, Path]] = []
    markdown_paths = sorted(reports_dir.rglob("*.md"))
    for markdown_path in markdown_paths:
        source_relative = markdown_path.relative_to(reports_dir)
        output_relative = Path("reports") / source_relative.with_suffix(".html")
        report_links.append((source_relative, output_relative))

    available_pinned = available_pinned_filenames(report_links)
    monitor_labels = load_monitor_labels(reports_dir)
    for markdown_path, (_, output_relative) in zip(markdown_paths, report_links):
        render_report(
            markdown_path,
            output_dir / output_relative,
            reports_dir,
            output_dir,
            available_pinned,
            monitor_labels,
        )

    asset_links = copy_static_assets(reports_dir, output_reports_dir)
    write_styles(output_dir)
    write_scripts(output_dir)
    for asset in ("research-library.css", "research-library.js"):
        shutil.copyfile(Path(__file__).parent / "pages" / asset, output_dir / "assets" / asset)
    listed_links = [link for link in report_links if link[0].as_posix() not in UNLISTED_REPORTS]
    directory_tree = build_directory_tree(listed_links + asset_links)
    members = directory_members(listed_links, asset_links)
    render_library_home(reports_dir, output_dir, listed_links, directory_tree, members, available_pinned)
    render_indexes(listed_links, directory_tree, members, output_dir, available_pinned)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build GitHub Pages site from reports directory.")
    parser.add_argument("--reports-dir", default="reports", help="Markdown report source directory.")
    parser.add_argument("--output-dir", default="site", help="Generated static site directory.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    build_site(Path(args.reports_dir), Path(args.output_dir))


if __name__ == "__main__":
    main()

export function compareResearchDates(left, right, sort) {
  if (sort === "default") return left.index - right.index;
  if (!left.date || !right.date) return (left.date ? -1 : right.date ? 1 : 0) || left.index - right.index;
  const comparison = left.date.localeCompare(right.date);
  return (sort === "newest" ? -comparison : comparison) || left.index - right.index;
}

export function matchesMonitorFilters(row, selectedMarkets, terms) {
  return selectedMarkets.has(row.market) && terms.every((term) => row.text.includes(term));
}

const marketNames = {
  A: "A股", H: "港股", US: "美股", KR: "韩国", JP: "日本", FR: "法国",
  UK: "英国", SE: "瑞典", NL: "荷兰", DE: "德国", AU: "澳大利亚", TW: "台湾",
};
const mainMarkets = ["US", "A", "H"];

export function dashboardMarket(market) {
  return mainMarkets.includes(market) ? market : "other";
}

export function matchesDashboardMarket(row, market, otherMarket = "") {
  if (market === "all") return true;
  return dashboardMarket(row.market) === market && (market !== "other" || !otherMarket || row.market === otherMarket);
}

export function matchesDashboardFilters(row, priority, terms) {
  if (!terms.every((term) => row.text.includes(term))) return false;
  if (priority === "price") return row.priceMatch;
  if (priority === "ready") return !row.verificationOpen && row.priceMatch && row.buyResult === "已满足";
  if (priority === "verifying") return Boolean(row.verificationOpen);
  return priority === "all" || row.priority === priority;
}

function initDashboard(dashboard) {
  const table = dashboard.querySelector("[data-monitor-dashboard-table]");
  const tbody = table.tBodies[0];
  const normalize = (text) => text.normalize("NFKC").trim().toLocaleLowerCase("zh-CN");
  const rows = Array.from(tbody.rows, (row, index) => {
    const { market, priority, researchDate, monitorAliases, monitorStatus, priceMatch, buyResult } = row.dataset;
    const text = normalize(`${row.textContent} ${monitorAliases} ${market} ${marketNames[market] || ""} ${monitorStatus}`);
    return { row, index, market, priority, text, priceMatch: priceMatch === "true", buyResult,
      verificationOpen: row.dataset.verificationOpen === "true",
      date: /^\d{4}-\d{2}-\d{2}$/.test(researchDate) ? researchDate : "" };
  });
  const markets = ["all", ...mainMarkets, "other"];
  const storageKey = "ai-berkshire.monitor.market";
  let market = "all";
  try {
    const savedMarket = localStorage.getItem(storageKey);
    if (markets.includes(savedMarket)) market = savedMarket;
  } catch {
    // Market switching also works in browsers that block persistent storage.
  }
  let priority = "all";

  const marketBar = document.createElement("div");
  marketBar.className = "monitor-market-bar";
  marketBar.innerHTML = `
    <div class="monitor-market-tabs" role="group" aria-label="切换市场">
      <button type="button" data-market-tab="all">全部 <span></span></button>
      <button type="button" data-market-tab="US">美股 <span></span></button>
      <button type="button" data-market-tab="A">A股 <span></span></button>
      <button type="button" data-market-tab="H">港股 <span></span></button>
      <button type="button" data-market-tab="other">其他市场 <span></span></button>
    </div>
    <label class="monitor-other-market" hidden>
      <span class="monitor-sr-only">其他市场细分</span>
      <select><option value="">全部其他市场</option></select>
    </label>`;
  const marketButtons = Array.from(marketBar.querySelectorAll("[data-market-tab]"));
  const otherPicker = marketBar.querySelector(".monitor-other-market");
  const otherSelect = otherPicker.querySelector("select");
  const otherMarkets = new Set(rows.filter((entry) => dashboardMarket(entry.market) === "other").map((entry) => entry.market));
  for (const key of [...otherMarkets].sort()) {
    otherSelect.add(new Option(marketNames[key] || (key === "-" ? "未标注市场" : key), key));
  }
  for (const button of marketButtons) {
    button.querySelector("span").textContent = rows.filter((entry) => matchesDashboardMarket(entry, button.dataset.marketTab)).length;
  }

  const tools = document.createElement("div");
  tools.className = "monitor-dashboard-tools";
  tools.innerHTML = `
    <div class="monitor-tool-row">
      <label class="monitor-dashboard-search">
        <span class="monitor-sr-only">搜索监控记录</span>
        <input type="search" autocomplete="off" placeholder="搜索名称、代码或条件" aria-describedby="monitor-dashboard-status">
      </label>
      <div class="monitor-priority-filters" role="group" aria-label="筛选价格或买入条件">
        <button type="button" data-priority-filter="all">全部</button>
        ${table.hasAttribute("data-monitor-reviews") ? `
          <button type="button" data-priority-filter="price">价格符合 <span data-count></span></button>
          <button type="button" data-priority-filter="ready">全部满足 <span data-count></span></button>` : ""}
        ${rows.some((entry) => entry.verificationOpen) ? `
          <button type="button" data-priority-filter="verifying">核验未完成 <span data-count></span></button>` : ""}
        <button type="button" data-priority-filter="P0">P0 <span class="monitor-filter-label">价格复核</span> <span data-count></span></button>
        <button type="button" data-priority-filter="P1">P1 <span class="monitor-filter-label">需关注</span> <span data-count></span></button>
      </div>
    </div>
    <div class="monitor-results-bar">
      <p id="monitor-dashboard-status" role="status" aria-live="polite"></p>
      <div class="monitor-results-actions">
        <button type="button" class="monitor-clear" hidden>清除筛选</button>
        <label class="monitor-sort">
          <span class="monitor-sr-only">排序</span>
          <select>
            <option value="default">复核优先级</option>
            <option value="newest">报告日期从新到旧</option>
            <option value="oldest">报告日期从旧到新</option>
          </select>
        </label>
      </div>
    </div>`;
  const input = tools.querySelector("input");
  const sort = tools.querySelector("select");
  const dateSortStates = {
    default: { direction: "none", indicator: "↕", next: "newest", action: "从新到旧排序" },
    newest: { direction: "descending", indicator: "↓", next: "oldest", action: "从旧到新排序" },
    oldest: { direction: "ascending", indicator: "↑", next: "default", action: "恢复默认复核优先级" },
  };
  const dateHeader = table.querySelector("[data-monitor-research-sort]");
  const dateButton = document.createElement("button");
  const dateIndicator = document.createElement("span");
  if (dateHeader) {
    const label = document.createElement("span");
    label.className = "monitor-date-heading-label";
    label.textContent = dateHeader.textContent.trim();
    dateButton.type = "button";
    dateButton.className = "monitor-date-sort-button";
    dateButton.setAttribute("aria-label", `按${label.textContent}排序`);
    dateIndicator.className = "monitor-date-sort-indicator";
    dateIndicator.setAttribute("aria-hidden", "true");
    dateButton.append(label.textContent, dateIndicator);
    dateHeader.replaceChildren(label, dateButton);
  }
  const status = tools.querySelector("[role='status']");
  const clear = tools.querySelector(".monitor-clear");
  const priorityButtons = Array.from(tools.querySelectorAll("[data-priority-filter]"));
  const empty = dashboard.querySelector("[data-monitor-no-records]") || document.createElement("p");
  empty.className = "monitor-empty";
  table.before(marketBar, tools, empty);

  const update = () => {
    const terms = normalize(input.value).split(/\s+/).filter(Boolean);
    const scoped = rows.filter((entry) => matchesDashboardMarket(entry, market, otherSelect.value));
    const inScope = new Set(scoped);
    let visible = 0;
    for (const entry of rows) {
      const show = inScope.has(entry) && matchesDashboardFilters(entry, priority, terms);
      entry.row.hidden = !show;
      if (show) visible += 1;
    }
    status.textContent = visible === scoped.length ? `共 ${visible} 条记录` : `显示 ${visible} / ${scoped.length} 条记录`;
    table.hidden = visible === 0;
    empty.hidden = visible > 0;
    empty.textContent = rows.length ? "没有匹配的监控记录。请试试其他筛选条件。" : "暂无已登记的价格监控记录。";
    if (priority === "ready" && rows.length) empty.textContent = "当前筛选范围内，没有同时满足价格和全部首笔买入条件的记录。";
    if (dateHeader) {
      const state = dateSortStates[sort.value];
      dateHeader.setAttribute("aria-sort", state.direction);
      dateIndicator.textContent = state.indicator;
      dateButton.title = state.action;
    }
    clear.hidden = input.value === "" && priority === "all" && sort.value === "default" && (market !== "other" || !otherSelect.value);
    otherPicker.hidden = market !== "other" || otherMarkets.size === 0;
    for (const button of marketButtons) button.setAttribute("aria-pressed", String(button.dataset.marketTab === market));
    for (const button of priorityButtons) {
      const value = button.dataset.priorityFilter;
      button.setAttribute("aria-pressed", String(value === priority));
      const count = button.querySelector("[data-count]");
      if (count) count.textContent = scoped.filter((entry) => matchesDashboardFilters(entry, value, terms)).length;
    }
  };

  const keepFiltersInView = () => {
    const difference = tools.getBoundingClientRect().top - marketBar.getBoundingClientRect().bottom;
    if (difference < 0) window.scrollBy(0, difference);
  };
  const applySort = () => {
    const ordered = [...rows].sort((left, right) => compareResearchDates(left, right, sort.value));
    tbody.append(...ordered.map(({ row }) => row));
    update();
  };

  for (const button of marketButtons) {
    button.addEventListener("click", () => {
      market = button.dataset.marketTab;
      try {
        localStorage.setItem(storageKey, market);
      } catch {
        // The current market remains usable without storage.
      }
      update();
      keepFiltersInView();
    });
  }
  for (const button of priorityButtons) {
    button.addEventListener("click", () => {
      priority = button.dataset.priorityFilter;
      update();
    });
  }
  otherSelect.addEventListener("change", () => {
    update();
    keepFiltersInView();
  });
  input.addEventListener("input", update);
  sort.addEventListener("change", applySort);
  dateButton.addEventListener("click", () => {
    sort.value = dateSortStates[sort.value].next;
    applySort();
  });
  clear.addEventListener("click", () => {
    input.value = "";
    priority = "all";
    sort.value = "default";
    otherSelect.value = "";
    applySort();
    input.focus();
  });
  new ResizeObserver(() => {
    dashboard.style.setProperty("--monitor-market-height", `${marketBar.offsetHeight}px`);
  }).observe(marketBar);
  update();
}

if (typeof document !== "undefined") {
  document.querySelectorAll("[data-monitor-dashboard]").forEach(initDashboard);

  const columnMenu = (header, id, accessibleName) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "monitor-column-button";
    button.setAttribute("aria-label", accessibleName);
    button.setAttribute("aria-expanded", "false");
    button.setAttribute("popovertarget", id);
    const marker = document.createElement("span");
    marker.className = "monitor-column-marker";
    marker.setAttribute("aria-hidden", "true");
    button.append(header.textContent.trim(), marker);
    header.replaceChildren(button);
    header.setAttribute("scope", "col");

    const menu = document.createElement("div");
    menu.id = id;
    menu.className = "monitor-column-menu";
    menu.setAttribute("popover", "auto");
    menu.setAttribute("aria-label", accessibleName);
    document.body.append(menu);
    menu.addEventListener("toggle", () => {
      const open = menu.matches(":popover-open");
      button.setAttribute("aria-expanded", String(open));
      if (!open) return;
      menu.scrollTop = 0;
      const rect = button.getBoundingClientRect();
      menu.style.left = `${Math.max(16, Math.min(rect.left, innerWidth - menu.offsetWidth - 16))}px`;
      const below = innerHeight - rect.bottom - 24;
      const above = rect.top - 24;
      const opensBelow = menu.scrollHeight <= below || below >= above;
      menu.style.maxHeight = `${Math.max(80, Math.min(innerHeight * 0.65, opensBelow ? below : above))}px`;
      menu.style.top = `${opensBelow ? rect.bottom + 8 : Math.max(16, rect.top - menu.offsetHeight - 8)}px`;
    });
    document.addEventListener("scroll", (event) => {
      if (menu.matches(":popover-open") && !menu.contains(event.target)) menu.hidePopover();
    }, true);
    window.addEventListener("resize", () => {
      if (menu.matches(":popover-open")) menu.hidePopover();
    });
    return { button, menu, marker };
  };

  document.querySelectorAll("[data-monitor-table]").forEach((table, tableIndex) => {
    const headers = Array.from(table.querySelectorAll("thead th"));
    const columns = headers.map((cell) => cell.textContent.trim());
    const dateIndex = columns.indexOf("最新研究报告日期");
    const marketIndex = columns.indexOf("市场");
    const normalize = (value) => value.trim().toLocaleLowerCase("zh-CN");
    const rows = Array.from(table.querySelectorAll("tbody tr"), (row, index) => {
      const date = row.cells[dateIndex]?.textContent.trim() || "";
      return {
        row, index, date: /^\d{4}-\d{2}-\d{2}$/.test(date) ? date : "",
        market: row.cells[marketIndex]?.textContent.trim() || "-",
        text: normalize(`${row.textContent} ${row.dataset.monitorAliases || ""}`),
      };
    });
    if (!rows.length) return;

    const markets = Array.from(new Set(rows.map((row) => row.market))).sort();
    let selected = new Set(markets);
    let sort = "default";
    const prefix = `monitor-${tableIndex + 1}`;
    const bar = document.createElement("div");
    bar.className = "monitor-filter";
    bar.innerHTML = `
      <label class="filter-label" for="${prefix}-search">搜索价格监控</label>
      <div class="monitor-search-row">
        <input id="${prefix}-search" data-monitor-search type="search" autocomplete="off"
          placeholder="输入简称、股票代码、市场或优先级，空格分隔多个条件"
          aria-describedby="${prefix}-status">
        <button type="button" class="monitor-reset">重置</button>
      </div>
      <p id="${prefix}-status" class="filter-status" role="status" aria-live="polite"></p>`;
    const input = bar.querySelector("input");
    const reset = bar.querySelector("button");
    const status = bar.querySelector("[role='status']");
    const empty = document.createElement("p");
    empty.className = "filter-empty";
    empty.hidden = true;
    empty.textContent = "没有匹配的监控记录，请调整搜索或市场筛选。";
    table.before(bar, empty);

    const dateMenu = dateIndex < 0 ? null : columnMenu(
      headers[dateIndex], `${prefix}-dates`, "按最新研究报告日期排序");
    const marketMenu = marketIndex < 0 ? null : columnMenu(
      headers[marketIndex], `${prefix}-markets`, "筛选市场");

    const update = () => {
      const terms = normalize(input.value).split(/\s+/).filter(Boolean);
      const ordered = [...rows];
      ordered.sort((left, right) => compareResearchDates(left, right, sort));
      let visible = 0;
      for (const entry of ordered) {
        const { row } = entry;
        row.hidden = !matchesMonitorFilters(entry, selected, terms);
        if (!row.hidden) {
          visible += 1;
          const number = row.querySelector(".monitor-row-number");
          if (number) number.textContent = String(visible);
        }
      }
      table.tBodies[0].append(...ordered.map(({ row }) => row));
      const filtered = terms.length > 0 || selected.size !== markets.length;
      status.textContent = filtered ? `显示 ${visible} / ${rows.length} 条` : `共 ${rows.length} 条`;
      if (sort !== "default") status.textContent += sort === "newest" ? " · 报告日期从新到旧" : " · 报告日期从旧到新";
      empty.hidden = visible !== 0;
      reset.disabled = !filtered && sort === "default" && input.value === "";
      if (dateMenu) {
        headers[dateIndex].setAttribute("aria-sort", {default: "none", newest: "descending", oldest: "ascending"}[sort]);
        dateMenu.marker.textContent = {default: "▾", newest: "↓", oldest: "↑"}[sort];
        for (const button of dateMenu.menu.querySelectorAll("button")) {
          button.setAttribute("aria-pressed", String(button.dataset.sort === sort));
        }
      }
      if (marketMenu) {
        marketMenu.marker.textContent = selected.size === markets.length ? "▾" : `${selected.size}/${markets.length} ▾`;
        marketMenu.button.dataset.active = String(selected.size !== markets.length);
        for (const checkbox of marketMenu.menu.querySelectorAll("input")) checkbox.checked = selected.has(checkbox.value);
      }
    };

    if (dateMenu) {
      for (const [value, label] of [["newest", "从新到旧"], ["oldest", "从旧到新"], ["default", "恢复默认顺序"]]) {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = label;
        button.dataset.sort = value;
        button.addEventListener("click", () => {
          sort = value;
          update();
          dateMenu.menu.hidePopover();
          dateMenu.button.focus();
        });
        dateMenu.menu.append(button);
      }
    }
    if (marketMenu) {
      const actions = document.createElement("div");
      actions.className = "monitor-market-actions";
      for (const [label, values] of [["全选", markets], ["清空", []]]) {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = label;
        button.addEventListener("click", () => { selected = new Set(values); update(); });
        actions.append(button);
      }
      const choices = document.createElement("div");
      choices.className = "monitor-market-choices";
      for (const market of markets) {
        const label = document.createElement("label");
        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.value = market;
        checkbox.addEventListener("change", () => {
          if (checkbox.checked) selected.add(market);
          else selected.delete(market);
          update();
        });
        label.append(checkbox, marketNames[market] ? `${market} · ${marketNames[market]}` : market);
        choices.append(label);
      }
      marketMenu.menu.append(actions, choices);
    }
    input.addEventListener("input", update);
    reset.addEventListener("click", () => {
      input.value = "";
      sort = "default";
      selected = new Set(markets);
      update();
    });
    update();
  });
}

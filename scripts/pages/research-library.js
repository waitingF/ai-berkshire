(() => {
  const normalize = text => text.normalize("NFKC").toLocaleLowerCase("zh-CN").trim();
  const search = document.getElementById("library-search");
  const status = document.getElementById("library-status");

  function readEntries(list, parentKeywords, folders) {
    return Array.from(list.children, row => {
      const details = row.querySelector(":scope > details");
      const label = details ? details.querySelector("summary") : row.querySelector("a");
      const keywords = normalize(`${parentKeywords} ${label.textContent} ${label.title}`);
      if (details) folders.push(details);
      return {
        row,
        details,
        keywords,
        children: details ? readEntries(details.querySelector("ul"), keywords, folders) : [],
      };
    });
  }

  function filterEntries(entries, terms, reveal) {
    let anyVisible = false;
    for (const entry of entries) {
      const nameMatches = terms.every(term => entry.keywords.includes(term));
      const childMatches = filterEntries(entry.children, terms, reveal && !nameMatches);
      const visible = nameMatches || childMatches;
      entry.row.hidden = !visible;
      if (entry.details && reveal && visible) entry.details.open = true;
      anyVisible ||= visible;
    }
    return anyVisible;
  }

  function initColumn(section) {
    const folders = [];
    const groups = Array.from(section.querySelectorAll(".library-group"), node => {
      const name = node.querySelector("[data-library-name]").textContent;
      const keywords = normalize(`${name} ${node.dataset.libraryKeywords}`);
      return {
        node,
        keywords,
        files: readEntries(node.querySelector(".library-file-tree"), keywords, folders),
      };
    });
    const empty = section.querySelector("[data-library-empty]");
    const count = section.querySelector("[data-library-count]");
    const recent = section.querySelector(".library-recent");
    let openGroup;
    let folderStates;

    return terms => {
      const searching = terms.length > 0;
      if (recent) recent.hidden = searching;
      if (searching && !folderStates) {
        openGroup = groups.find(group => group.node.open);
        folderStates = folders.map(folder => folder.open);
      }
      if (folderStates) folders.forEach((folder, index) => { folder.open = folderStates[index]; });
      const matches = [];
      let firstGroupMatch;
      for (const group of groups) {
        const nameMatches = terms.every(term => group.keywords.includes(term));
        group.node.hidden = !filterEntries(group.files, terms, searching && !nameMatches);
        if (group.node.hidden) continue;
        matches.push(group);
        if (nameMatches && !firstGroupMatch) firstGroupMatch = group;
      }
      if (folderStates) {
        const open = searching ? firstGroupMatch || matches[0] : openGroup;
        for (const group of groups) group.node.open = group === open;
      }
      if (!searching) folderStates = undefined;
      count.textContent = `${searching ? "找到 " : ""}${matches.length} ${section.dataset.unit}`;
      empty.hidden = matches.length > 0;
      return matches.length;
    };
  }

  const [searchCompanies, searchTopics] = Array.from(document.querySelectorAll("[data-library-column]"), initColumn);
  search.disabled = false;
  search.addEventListener("input", () => {
    const query = normalize(search.value);
    const terms = query ? query.split(/\s+/) : [];
    const companies = searchCompanies(terms);
    const topics = searchTopics(terms);
    status.textContent = query ? `找到 ${companies} 家公司和 ${topics} 个专题。` : "已清除搜索。";
  });
})();

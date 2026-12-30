import test from "node:test";
import assert from "node:assert/strict";
import {
  compareResearchDates, matchesMonitorFilters, matchesDashboardMarket, matchesDashboardFilters,
} from "../scripts/pages/monitor-table.mjs";

const rows = [
  { index: 0, date: "2026-08-25", market: "H", text: "腾讯 hk00700 h" },
  { index: 1, date: "2026-11-27", market: "US", text: "alphabet googl us" },
  { index: 2, date: "2026-11-27", market: "TW", text: "winbond 2344.tw tw" },
  { index: 3, date: "", market: "H", text: "无日期港股 h" },
  { index: 4, date: "2026-09-01", market: "UK", text: "chemring chg.l uk" },
  { index: 5, date: "", market: "US", text: "无日期美股 us" },
];
const order = (sort, input = rows) => [...input].sort((a, b) => compareResearchDates(a, b, sort)).map((row) => row.index);

test("newest first keeps equal dates stable and missing dates last", () => {
  assert.deepEqual(order("newest"), [1, 2, 4, 0, 3, 5]);
});

test("oldest first also keeps missing dates last", () => {
  assert.deepEqual(order("oldest"), [0, 4, 1, 2, 3, 5]);
});

test("default restores original priority order after a date sort", () => {
  const sorted = [...rows].sort((a, b) => compareResearchDates(a, b, "newest"));
  assert.deepEqual(order("default", sorted), [0, 1, 2, 3, 4, 5]);
});

test("multiple markets intersect with every search term", () => {
  const selected = new Set(["H", "US"]);
  assert.deepEqual(rows.filter((row) => matchesMonitorFilters(row, selected, ["无日期"])).map((row) => row.index), [3, 5]);
  assert.deepEqual(rows.filter((row) => matchesMonitorFilters(row, selected, ["alphabet", "googl"])).map((row) => row.index), [1]);
  assert.equal(matchesMonitorFilters(rows[1], selected, ["alphabet", "missing"]), false);
});

test("market selection uses exact values and an empty selection shows no rows", () => {
  assert.equal(matchesMonitorFilters(rows[4], new Set(["H"]), []), false);
  assert.deepEqual(rows.filter((row) => matchesMonitorFilters(row, new Set(), [])), []);
});

test("selecting all markets and clearing search restores every row", () => {
  const selected = new Set(rows.map((row) => row.market));
  assert.deepEqual(rows.filter((row) => matchesMonitorFilters(row, selected, [])), rows);
});

test("dashboard switches main listings and retains unknown and missing markets in Other", () => {
  const entries = [...rows, { index: 6, market: "CA" }, { index: 7, market: "-" }];
  const matching = (market, other) => entries.filter((row) => matchesDashboardMarket(row, market, other)).map((row) => row.index);
  assert.deepEqual(matching("all", "TW"), [0, 1, 2, 3, 4, 5, 6, 7]);
  assert.deepEqual(matching("H"), [0, 3]);
  assert.deepEqual(matching("US", "TW"), [1, 5]);
  assert.deepEqual(matching("other"), [2, 4, 6, 7]);
  assert.deepEqual(matching("other", "TW"), [2]);
});

test("priority and each search term must match within the chosen market", () => {
  const entries = rows.map((row, index) => ({ ...row, priority: index < 2 ? "P0" : "P1" }));
  const matching = (priority, terms) => entries.filter((row) => (
    matchesDashboardMarket(row, "H") && matchesDashboardFilters(row, priority, terms)
  )).map((row) => row.index);
  assert.deepEqual(matching("P0", ["腾讯", "00700"]), [0]);
  assert.deepEqual(matching("P1", ["腾讯"]), []);
  assert.deepEqual(matching("P0", ["alphabet"]), []);
  assert.deepEqual(matching("all", []), [0, 3]);
});

test("price eligibility excludes a broken floor and readiness requires all entry checks", () => {
  const entries = [
    { priceMatch: false, buyResult: "跌破下沿" },
    { priceMatch: true, buyResult: "未满足" },
    { priceMatch: true, buyResult: "待核实" },
    { priceMatch: true, buyResult: "仅核加仓" },
    { priceMatch: true, buyResult: "已满足" },
  ].map((row, index) => ({ ...row, index, priority: "P0", text: "现金流" }));
  const matches = (filter, terms = []) => entries
    .filter((row) => matchesDashboardFilters(row, filter, terms)).map((row) => row.index);
  assert.deepEqual(matches("P0"), [0, 1, 2, 3, 4]);
  assert.deepEqual(matches("price"), [1, 2, 3, 4]);
  assert.deepEqual(matches("ready", ["现金流"]), [4]);
  assert.deepEqual(matches("ready", ["其他"]), []);
});

test("open verification is visible at any price and cannot appear as ready", () => {
  const row = { text: "季度业绩", priceMatch: true, buyResult: "已满足", verificationOpen: true };
  assert.equal(matchesDashboardFilters(row, "ready", []), false);
  assert.equal(matchesDashboardFilters(row, "price", []), true);
  assert.equal(matchesDashboardFilters({ ...row, priceMatch: false }, "verifying", ["业绩"]), true);
  assert.equal(matchesDashboardFilters({ ...row, verificationOpen: false }, "verifying", []), false);
});

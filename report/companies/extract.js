// SEC XBRL 데이터에서 회사별 최근 3개 회계연도 실적을 고르는 규칙
// 같은 항목도 회사마다 이름표(XBRL 태그)가 다릅니다. 앞에 있는 것을 먼저 씁니다.
const TAGS = {
  revenue: ['Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'RevenueFromContractWithCustomerIncludingAssessedTax', 'RevenuesNetOfInterestExpense', 'SalesRevenueNet',
    'ifrs:Revenue', 'ifrs:RevenueFromContractsWithCustomers'],
  operating: ['OperatingIncomeLoss', 'ifrs:ProfitLossFromOperatingActivities'],
  net: ['NetIncomeLoss', 'ProfitLoss', 'NetIncomeLossAvailableToCommonStockholdersBasic', 'ifrs:ProfitLossAttributableToOwnersOfParent', 'ifrs:ProfitLoss'],
  cashflow: ['NetCashProvidedByUsedInOperatingActivities', 'NetCashProvidedByUsedInOperatingActivitiesContinuingOperations', 'ifrs:CashFlowsFromUsedInOperatingActivities'],
  research: ['ResearchAndDevelopmentExpense', 'ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost', 'ifrs:ResearchAndDevelopmentExpense'],
  eps: ['EarningsPerShareDiluted', 'EarningsPerShareBasicAndDiluted', 'EarningsPerShareBasic', 'ifrs:DilutedEarningsLossPerShare', 'ifrs:BasicEarningsLossPerShare'],
};
const ANNUAL = /^(10-K|10-KT|20-F|40-F)(\/A)?$/;
const days = (a, b) => (Date.parse(b) - Date.parse(a)) / 864e5;
const node = (facts, tag) => tag.startsWith('ifrs:') ? (facts['ifrs-full'] || {})[tag.slice(5)] : (facts['us-gaap'] || {})[tag];

// 한 태그의 연간 값: 결산일 -> 가장 최근에 제출된 값(정정 반영)
function annual(facts, tag, unit) {
  const u = node(facts, tag) && node(facts, tag).units[unit]; const m = new Map(); if (!u) return m;
  for (const f of u) {
    if (!ANNUAL.test(f.form)) continue;
    if (!f.start) continue; const d = days(f.start, f.end); if (d < 340 || d > 380) continue;
    const o = m.get(f.end); if (!o || f.filed >= o.filed) m.set(f.end, f);
  }
  return m;
}
// 회사가 실제로 보고하는 통화: 가장 최근 연도까지, 가장 여러 해를 보고한 통화.
// 외국 기업이 참고용 달러 환산값을 함께 내면(동률이면) 원래 통화를 씁니다.
function currency(facts) {
  const best = {};
  for (const t of [...TAGS.revenue, ...TAGS.net]) {
    const n = node(facts, t); if (!n) continue;
    for (const u of Object.keys(n.units)) if (/^[A-Z]{3}$/.test(u)) for (const e of annual(facts, t, u).keys()) (best[u] = best[u] || new Set()).add(e);
  }
  const c = Object.entries(best).filter(([, s]) => s.size).map(([u, s]) => { const e = [...s].sort(); return { u, last: e[e.length - 1], n: e.slice(-3).length }; });
  c.sort((a, b) => (a.last < b.last ? 1 : a.last > b.last ? -1 : 0) || b.n - a.n || (a.u === 'USD') - (b.u === 'USD'));
  return c.length ? c[0].u : null;
}
// 항목마다 결산일이 며칠 다르게 적힌 경우까지 같은 해로 봅니다.
const at = (m, end) => { if (m.has(end)) return m.get(end); for (const [e, f] of m) if (Math.abs(days(e, end)) <= 7) return f; return null; };
function extract(facts, years = 3) {
  const cur = currency(facts); if (!cur) return null;
  const all = {};
  for (const k of Object.keys(TAGS)) all[k] = TAGS[k].map(t => ({ tag: t, map: annual(facts, t, k === 'eps' ? cur + '/shares' : cur) })).filter(x => x.map.size);
  const ends = new Set(); for (const k of ['revenue', 'net']) for (const x of all[k]) for (const e of x.map.keys()) ends.add(e);
  // 52/53주 결산 회사도 있어 결산일이 며칠씩 다릅니다. 300일 이상 떨어진 결산일만 다른 해로 봅니다.
  const pick = []; for (const e of [...ends].sort().reverse()) { const gap = pick.length ? days(e, pick[pick.length - 1]) : 365; if (gap > 430) break; if (gap > 300) pick.push(e); if (pick.length === years) break; }
  if (!pick.length) return null; pick.reverse();
  const metrics = {}, tags = {}, weak = [];
  for (const k of Object.keys(TAGS)) {
    const best = all[k].map((x, i) => ({ ...x, i, hit: pick.filter(e => at(x.map, e)).length, last: !!at(x.map, pick[pick.length - 1]) }))
      .filter(x => x.hit).sort((a, b) => b.last - a.last || b.hit - a.hit || a.i - b.i);
    const used = [];
    metrics[k] = pick.map(e => { const x = best.find(b => at(b.map, e)); if (!x) return null; const t = x.tag.replace('ifrs:', ''); if (!used.includes(t)) used.push(t); const f = at(x.map, e); if (f.weak) weak.push(k); return f.val; });
    tags[k] = used;
  }
  const src = pick.map(e => { for (const k of ['revenue', 'net']) for (const x of all[k]) if (x.map.has(e)) return x.map.get(e); });
  return { currency: cur, periods: src.map((f, i) => ({ end: pick[i], start: f.start, form: f.form, filed: f.filed, accn: f.accn })), metrics, tags, weak: weak.length > 0 };
}
module.exports = { extract, TAGS };

// SEC(미국 증권거래위원회) 공개 데이터 읽기. API 키가 필요 없습니다.
// SEC는 요청자를 밝히는 User-Agent를 요구합니다. 운영자가 바뀌면 환경 변수 SEC_USER_AGENT로 바꿉니다.
const UA = process.env.SEC_USER_AGENT || 'anthropic-ipo-app aiwhyclub@users.noreply.github.com';
const ALIASES = require('./_aliases.js');

async function getJSON(url) {
  let last;
  for (let i = 0; i < 2; i++) {
    const r = await fetch(url, { headers: { 'User-Agent': UA, Accept: 'application/json' }, signal: AbortSignal.timeout(20000) });
    if (r.ok) return r.json();
    last = r.status;
    if (r.status === 404) break;
    await new Promise(s => setTimeout(s, 400));
  }
  const e = new Error('SEC ' + last); e.status = last; throw e;
}

// ---------- 회사 찾기 ----------
const norm = s => String(s || '').toLowerCase().replace(/[\s.,'’"&\-_/()]/g, '');
const core = n => n.replace(/(inc|incorporated|corp|corporation|company|co|ltd|limited|plc|holdings?|group|pbc|nv|sa|new|de)+$/, ''); // 'appleinc' -> 'apple'
let cache = null, cachedAt = 0;
async function companies() {
  if (cache && Date.now() - cachedAt < 12 * 3600e3) return cache;
  const raw = await getJSON('https://www.sec.gov/files/company_tickers.json');
  const ko = {};
  for (const [name, ticker, ...rest] of ALIASES) ko[ticker] = { name, keys: [name, ...rest, ...name.split(/[()]/)].map(norm).filter(Boolean) };
  const list = [], seen = new Map();
  for (const c of Object.values(raw)) {
    const old = seen.get(c.cik_str);
    if (old) { old.tickers.push(c.ticker); if (ko[c.ticker] && !old.ko) { old.ko = ko[c.ticker].name; old.keys = ko[c.ticker].keys; old.ticker = c.ticker; } continue; }
    const o = { cik: c.cik_str, ticker: c.ticker, tickers: [c.ticker], name: c.title, n: norm(c.title), rank: list.length,
      ko: ko[c.ticker] && ko[c.ticker].name, keys: (ko[c.ticker] && ko[c.ticker].keys) || [] };
    seen.set(c.cik_str, o); list.push(o);
  }
  cache = list; cachedAt = Date.now(); return list;
}
function search(list, q, limit = 8) {
  const k = norm(q); if (!k) return [];
  const out = [];
  for (const c of list) {
    let s = 0;
    if (c.tickers.some(t => norm(t) === k)) s = 100;
    else if (c.keys.includes(k)) s = 98;
    else if (c.n === k || core(c.n) === k) s = 95;
    else if (c.keys.some(x => x.startsWith(k))) s = 80;
    else if (k.length > 1 && c.n.startsWith(k)) s = 70;
    else if (k.length > 1 && c.tickers.some(t => norm(t).startsWith(k))) s = 55;
    else if (k.length > 1 && c.keys.some(x => x.includes(k))) s = 50;
    else if (k.length > 2 && c.n.includes(k)) s = 40;
    if (s) out.push([s, c]);
  }
  out.sort((a, b) => b[0] - a[0] || a[1].rank - b[1].rank);
  return out.slice(0, limit).map(([s, c]) => ({ cik: c.cik, ticker: c.ticker, name: c.name, ko: c.ko || null, exact: s >= 95 }));
}

// ---------- 3개년 실적 뽑기 ----------
// 같은 항목도 회사마다 이름표(XBRL 태그)가 다릅니다. 앞에 있는 것을 먼저 씁니다.
const TAGS = {
  revenue: ['Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'RevenueFromContractWithCustomerIncludingAssessedTax', 'RevenuesNetOfInterestExpense', 'SalesRevenueNet',
    'ifrs:Revenue', 'ifrs:RevenueFromContractsWithCustomers'],
  operating: ['OperatingIncomeLoss', 'ifrs:ProfitLossFromOperatingActivities'],
  net: ['NetIncomeLoss', 'ProfitLoss', 'NetIncomeLossAvailableToCommonStockholdersBasic', 'ifrs:ProfitLossAttributableToOwnersOfParent', 'ifrs:ProfitLoss'],
  cashflow: ['NetCashProvidedByUsedInOperatingActivities', 'NetCashProvidedByUsedInOperatingActivitiesContinuingOperations', 'ifrs:CashFlowsFromUsedInOperatingActivities'],
  research: ['ResearchAndDevelopmentExpense', 'ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost', 'ifrs:ResearchAndDevelopmentExpense'],
  assets: ['Assets', 'ifrs:Assets'],
  liabilities: ['Liabilities', 'ifrs:Liabilities'],
  equity: ['StockholdersEquity', 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest', 'ifrs:EquityAttributableToOwnersOfParent', 'ifrs:Equity'],
  eps: ['EarningsPerShareDiluted', 'EarningsPerShareBasicAndDiluted', 'EarningsPerShareBasic', 'ifrs:DilutedEarningsLossPerShare', 'ifrs:BasicEarningsLossPerShare'],
};
const INSTANT = new Set(['assets', 'liabilities', 'equity']);
const ANNUAL = /^(10-K|10-KT|20-F|40-F)(\/A)?$/;
const days = (a, b) => (Date.parse(b) - Date.parse(a)) / 864e5;
const node = (facts, tag) => tag.startsWith('ifrs:') ? (facts['ifrs-full'] || {})[tag.slice(5)] : (facts['us-gaap'] || {})[tag];

// 한 태그의 연간 값: 결산일 -> 가장 최근에 제출된 값(정정 반영)
function annual(facts, tag, unit, instant) {
  const u = node(facts, tag) && node(facts, tag).units[unit]; const m = new Map(); if (!u) return m;
  for (const f of u) {
    if (!ANNUAL.test(f.form)) continue;
    if (!instant) { if (!f.start) continue; const d = days(f.start, f.end); if (d < 340 || d > 380) continue; }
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
// 재무상태표와 손익계산서의 결산일이 며칠 다른 경우까지 같은 해로 봅니다.
const at = (m, end) => { if (m.has(end)) return m.get(end); for (const [e, f] of m) if (Math.abs(days(e, end)) <= 7) return f; return null; };
function extract(facts, years = 3) {
  const cur = currency(facts); if (!cur) return null;
  const all = {};
  for (const k of Object.keys(TAGS)) all[k] = TAGS[k].map(t => ({ tag: t, map: annual(facts, t, k === 'eps' ? cur + '/shares' : cur, INSTANT.has(k)) })).filter(x => x.map.size);
  const ends = new Set(); for (const k of ['revenue', 'net']) for (const x of all[k]) for (const e of x.map.keys()) ends.add(e);
  // 52/53주 결산 회사도 있어 결산일이 며칠씩 다릅니다. 300일 이상 떨어진 결산일만 다른 해로 봅니다.
  const pick = []; for (const e of [...ends].sort().reverse()) { if (!pick.length || days(e, pick[pick.length - 1]) > 300) pick.push(e); if (pick.length === years) break; }
  if (!pick.length) return null; pick.reverse();
  const metrics = {}, tags = {};
  for (const k of Object.keys(TAGS)) {
    const best = all[k].map((x, i) => ({ ...x, i, hit: pick.filter(e => at(x.map, e)).length, last: !!at(x.map, pick[pick.length - 1]) }))
      .filter(x => x.hit).sort((a, b) => b.last - a.last || b.hit - a.hit || a.i - b.i);
    const used = [];
    metrics[k] = pick.map(e => { const x = best.find(b => at(b.map, e)); if (!x) return null; const t = x.tag.replace('ifrs:', ''); if (!used.includes(t)) used.push(t); return at(x.map, e).val; });
    tags[k] = used;
  }
  // 총부채를 보고하지 않는 회사는 추정하지 않고 비워 둡니다.
  const src = pick.map(e => { for (const k of ['revenue', 'net']) for (const x of all[k]) if (x.map.has(e)) return x.map.get(e); });
  return { currency: cur, periods: src.map((f, i) => ({ end: pick[i], start: f.start, form: f.form, filed: f.filed, accn: f.accn })), metrics, tags };
}
module.exports = { getJSON, companies, search, extract, norm };

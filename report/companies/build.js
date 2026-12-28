// 미국 상장사 3개년 실적 데이터 만들기: SEC 일괄 데이터 -> app/data/
//   SEC_USER_AGENT="회사이름 담당자@회사도메인" node report/companies/build.js [연도...]
// 받은 원본은 SEC_CACHE 폴더(기본: report/companies/.cache)에 저장하고, 있으면 다시 받지 않습니다.
// SEC는 연락처가 있는 User-Agent를 요구하고, 1초에 10번까지만 허용합니다.
const fs = require('fs'), path = require('path');
const { extract } = require('./extract.js');
const ALIASES = require('./aliases.js');
const CACHE = process.env.SEC_CACHE || path.join(__dirname, '.cache');
const OUT = process.env.OUT || path.join(__dirname, '../../app/data');
const AS_OF = process.env.AS_OF || new Date().toISOString().slice(0, 10);
const thisYear = +AS_OF.slice(0, 4);
const YEARS = process.argv.slice(2).length ? process.argv.slice(2).map(Number) : [thisYear - 3, thisYear - 2, thisYear - 1, thisYear];
const FRAMES = [['Revenues', 'USD'], ['RevenueFromContractWithCustomerExcludingAssessedTax', 'USD'], ['RevenueFromContractWithCustomerIncludingAssessedTax', 'USD'], ['RevenuesNetOfInterestExpense', 'USD'],
  ['OperatingIncomeLoss', 'USD'], ['NetIncomeLoss', 'USD'], ['ProfitLoss', 'USD'], ['NetCashProvidedByUsedInOperatingActivities', 'USD'], ['ResearchAndDevelopmentExpense', 'USD'], ['EarningsPerShareDiluted', 'USD-per-shares'],
  ['NetIncomeLossAttributableToNoncontrollingInterest', 'USD'], ['NetIncomeLossAvailableToCommonStockholdersBasic', 'USD'],
  ['ComprehensiveIncomeNetOfTax', 'USD'], ['OtherComprehensiveIncomeLossNetOfTax', 'USD']];
// 달러가 아닌 통화로 보고해서 회사별로 따로 받는 곳
const FOREIGN = ['TSM', 'ASML', 'ARM', 'SPOT', 'TM', 'SONY', 'BABA', 'SKHY', 'SKM', 'KT', 'PKX', 'KB', 'SHG', 'WF', 'KEP', 'LPL'];
// 일괄 데이터의 순이익이 반올림되어 있어 원본을 회사별로 받는 곳
const DIRECT = ['JPM', 'ORCL', 'RDDT', 'NKE', 'COIN', 'SCHW', 'FDX', 'WDAY', 'AAL', 'LCID'];
// 매출에 해당하는 항목을 총액으로 보고하지 않는 은행 지주회사(수수료 등 일부만 '매출'로 표시)
const NO_REVENUE = new Set(['KB', 'WF', 'SHG']);
// 지주회사 전환으로 SEC 번호(CIK)가 바뀐 회사: 새 번호 -> 예전 번호
const PREDECESSOR = { 2115436: 34088 };

async function get(rel, url) {
  const f = path.join(CACHE, rel);
  if (!fs.existsSync(f)) {
    const ua = process.env.SEC_USER_AGENT; if (!ua) throw new Error('SEC_USER_AGENT를 "회사이름 담당자@회사도메인" 형식으로 지정하세요.');
    await new Promise(r => setTimeout(r, 200));
    const r = await fetch(url, { headers: { 'User-Agent': ua, 'Accept-Encoding': 'gzip, deflate' } });
    if (r.status === 404) return null; if (!r.ok) throw new Error(`${r.status} ${url}`);
    fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, await r.text());
  }
  return JSON.parse(fs.readFileSync(f, 'utf8'));
}
// 일괄 데이터(frames)에는 제출 서류 종류가 없습니다. 주주총회 안내문(DEF 14A)에 적힌 순이익이나
// 분기 보고서의 '최근 12개월' 값이 섞일 수 있어서, 한 서류에 재무 항목이 3개 이상 있는 것만 재무제표로 봅니다.
function clean(tags) {
  const NI = 'NetIncomeLoss', PL = 'ProfitLoss', NCI = 'NetIncomeLossAttributableToNoncontrollingInterest', NIC = 'NetIncomeLossAvailableToCommonStockholdersBasic', CI = 'ComprehensiveIncomeNetOfTax', OCI = 'OtherComprehensiveIncomeLossNetOfTax';
  const seen = {}; for (const [t, n] of Object.entries(tags)) for (const u of Object.values(n.units)) for (const f of u) (seen[f.accn] = seen[f.accn] || new Set()).add(t);
  const strong = f => seen[f.accn].size >= 3;
  const facts = t => tags[t] ? Object.values(tags[t].units)[0] : [];
  const same = (a, b) => Math.abs(Date.parse(a.end) - Date.parse(b.end)) < 8 * 864e5;
  if (tags[NI]) tags[NI].units.USD = facts(NI).map(f => {
    if (strong(f)) return f;
    const pl = facts(PL).find(x => strong(x) && same(x, f)), nci = facts(NCI).find(x => strong(x) && same(x, f)), nic = facts(NIC).find(x => strong(x) && same(x, f));
    if (pl && nci) return { ...pl, val: pl.val - nci.val };                                   // 정의: 전체 순이익 - 소수주주 몫
    // 안내문 값이 전체 순이익을 반올림한 값이면 정확한 값(전체 순이익)을 씁니다.
    if (pl && Math.abs(pl.val - f.val) <= Math.max(unitOf(f.val) / 2, Math.abs(pl.val) * 0.0005)) return pl;
    // 그보다 다르면 소수주주 몫이 빠진 값일 수 있어 안내문 값을 쓰고 표시를 남깁니다. 0.5~1.5배를 벗어나면 단위나 연도가 잘못 적힌 값입니다.
    if (pl && !nic) { const r = f.val / pl.val; return r > 0.5 && r < 1.5 ? { ...f, accn: pl.accn, weak: 1 } : pl; }
    // 순이익 = 포괄손익 - 기타포괄손익. 안내문 값과 1% 안에서 맞을 때만 정확한 값으로 바꿉니다.
    const ci = facts(CI).find(x => strong(x) && same(x, f)), oci = facts(OCI).find(x => strong(x) && same(x, f));
    if (ci && oci && Math.abs(ci.val - oci.val - f.val) <= Math.abs(f.val) * 0.01) return { ...ci, val: ci.val - oci.val };
    if (nic && Math.abs(nic.val - f.val) <= Math.abs(f.val) * 0.0005) return nic;
    if (digits(f.val) > 3 && !(nic && Math.abs(f.val - nic.val) > Math.abs(nic.val) * 0.15)) return { ...f, accn: (nic || ci || f).accn }; // 반올림하지 않은 값
    if (nic) return Math.abs(f.val - nic.val) <= Math.abs(nic.val) * 0.15 ? { ...f, accn: nic.accn, weak: 1 } : { ...nic, weak: 1 }; // 단위 실수 등으로 크게 다르면 연간 보고서 값
    return { ...f, weak: 1 };
  });
  // 지배주주 순이익이 없는 연도는 전체 순이익에서 소수주주 몫을 빼서 채웁니다.
  if (tags[PL] && tags[NCI]) for (const pl of facts(PL)) {
    if (!strong(pl) || facts(NI).some(x => same(x, pl))) continue;
    const nci = facts(NCI).find(x => strong(x) && same(x, pl)); if (!nci) continue;
    (tags[NI] = tags[NI] || { units: { USD: [] } }).units.USD.push({ ...pl, val: pl.val - nci.val });
  }
  delete tags[NCI]; delete tags[CI]; delete tags[OCI];
  // 결산 월이 다른 '최근 12개월' 값 제거: 가장 많은 항목이 모이는 결산일(월·일)만 남깁니다.
  const n = {}; for (const [t, x] of Object.entries(tags)) for (const u of Object.values(x.units)) for (const f of u) { const k = doy(f.end); n[k] = (n[k] || 0) + 1; }
  let best = null, top = -1; for (const k of Object.keys(n)) { const v = Object.keys(n).reduce((a, j) => a + (near(+k, +j) ? n[j] : 0), 0); if (v > top) { top = v; best = +k; } }
  for (const x of Object.values(tags)) for (const u of Object.keys(x.units)) x.units[u] = x.units[u].filter(f => near(doy(f.end), best));
  // 같은 항목·결산일에서 재무제표 출처가 있는 다른 이름표가 있으면, 출처가 약한 값은 버립니다.
  const rev = ['Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'RevenueFromContractWithCustomerIncludingAssessedTax', 'RevenuesNetOfInterestExpense'];
  for (const t of rev) if (tags[t]) for (const u of Object.keys(tags[t].units)) tags[t].units[u] = tags[t].units[u].filter(f => strong(f) || !rev.some(o => o !== t && facts(o).some(g => strong(g) && same(g, f))));
  return tags;
}
const unitOf = v => { const t = String(Math.abs(Math.round(v))), z = t.length - t.replace(/0+$/, '').length; return 10 ** z; }; // 반올림 단위(예: 82,300,000 -> 100,000)
const digits = v => String(Math.abs(v)).replace(/0+$/, '').length; // 유효숫자 개수
const doy = d => { const t = new Date(d); return Math.round((t - Date.UTC(t.getUTCFullYear(), 0, 1)) / 864e5); };
const near = (a, b) => { const d = Math.abs(a - b); return Math.min(d, 365 - d) <= 12; };

(async () => {
  const tick = Object.values(await get('company_tickers.json', 'https://www.sec.gov/files/company_tickers.json'));
  const byCik = {}; // cik -> companyfacts와 같은 모양
  for (const y of YEARS) for (const [tag, unit] of FRAMES) {
    const j = await get(`frames/us-gaap/${tag}/${unit}/CY${y}.json`, `https://data.sec.gov/api/xbrl/frames/us-gaap/${tag}/${unit}/CY${y}.json`); if (!j) continue;
    const u = unit.replace('-per-', '/');
    for (const d of j.data) {
      const g = ((byCik[d.cik] = byCik[d.cik] || { 'us-gaap': {} })['us-gaap'][tag] = byCik[d.cik]['us-gaap'][tag] || { units: { [u]: [] } });
      g.units[u].push({ start: d.start, end: d.end, val: d.val, accn: d.accn, form: '10-K', filed: d.accn.slice(11, 13) + d.accn.slice(14) });
    }
  }
  for (const f of Object.values(byCik)) f['us-gaap'] = clean(f['us-gaap']);
  for (const t of [...FOREIGN, ...DIRECT]) {
    const c = tick.find(x => x.ticker === t); if (!c) continue; const k = String(c.cik_str).padStart(10, '0');
    const j = await get(`companyfacts/CIK${k}.json`, `https://data.sec.gov/api/xbrl/companyfacts/CIK${k}.json`); if (j) byCik[c.cik_str] = j.facts;
  }
  const ko = {}; for (const [name, t, ...rest] of ALIASES) ko[t] = [name, ...rest];
  const list = new Map(), shards = {}; let has = 0;
  for (const c of tick) {
    const o = list.get(c.cik_str); if (o) { o.t.push(c.ticker); continue; }
    list.set(c.cik_str, { cik: c.cik_str, t: [c.ticker], name: c.title });
  }
  for (const o of list.values()) {
    const a = o.t.find(t => ko[t]); if (a) { o.t = [a, ...o.t.filter(t => t !== a)]; o.ko = ko[a]; }
    let x = byCik[o.cik] && extract(byCik[o.cik]); if (!x && PREDECESSOR[o.cik]) x = byCik[PREDECESSOR[o.cik]] && extract(byCik[PREDECESSOR[o.cik]]);
    if (!x) continue;
    if (NO_REVENUE.has(o.t[0])) { x.metrics.revenue = x.metrics.revenue.map(() => null); x.tags.revenue = []; }
    has++; o.has = 1;
    (shards[o.cik % 100] = shards[o.cik % 100] || {})[o.cik] = { c: x.currency, p: x.periods.map(p => [p.start, p.end, p.accn]), m: x.metrics, t: x.tags, ...(x.weak ? { w: 1 } : {}) };
  }
  fs.rmSync(path.join(OUT, 'c'), { recursive: true, force: true }); fs.mkdirSync(path.join(OUT, 'c'), { recursive: true });
  // 한 줄: [티커들, 이름, CIK, 실적 있음(1/0), 한글 이름들]
  const rows = [...list.values()].map(o => o.ko ? [o.t.join(' '), o.name, o.cik, o.has || 0, o.ko] : [o.t.join(' '), o.name, o.cik, o.has || 0]);
  fs.writeFileSync(path.join(OUT, 'index.json'), JSON.stringify({ asOf: AS_OF, companies: rows.length, withData: has, list: rows }));
  for (const [k, v] of Object.entries(shards)) fs.writeFileSync(path.join(OUT, 'c', k + '.json'), JSON.stringify(v));
  console.log(`회사 ${rows.length}개, 실적 있음 ${has}개, 파일 ${Object.keys(shards).length + 1}개`);
  const miss = ALIASES.filter(([, t]) => { const o = [...list.values()].find(o => o.t.includes(t)); return !o || !o.has; }).map(a => a[1]); const weak = Object.values(shards).flatMap(Object.entries).filter(([, v]) => v.w).map(([c]) => list.get(+c)); console.log('순이익이 반올림일 수 있는 회사', weak.length, '| 한글 이름표:', weak.filter(o => o.ko).map(o => o.t[0]).join(' ')); console.log('상위:', weak.slice(0, 60).map(o => o.t[0]).join(' ')); console.log('한글 이름표 중 실적 없음:', miss.join(' ') || '없음');
})();

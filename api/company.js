// GET /api/company?ticker=AAPL  ->  최근 3개 회계연도 실적
const { getJSON, companies, search, extract } = require('./_sec.js');
module.exports = async (req, res) => {
  const t = String((req.query && req.query.ticker) || '').trim().slice(0, 12);
  if (!/^[A-Za-z0-9.\-]{1,12}$/.test(t)) return res.status(400).json({ error: 'bad_ticker' });
  try {
    const c = search(await companies(), t, 1)[0];
    if (!c || !c.exact) { res.setHeader('Cache-Control', 'public, s-maxage=600'); return res.status(404).json({ error: 'not_found' }); }
    const base = { name: c.name, ko: c.ko, ticker: c.ticker, cik: c.cik, filings: `https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=${c.cik}&type=10-K` };
    let facts = null;
    try { facts = (await getJSON(`https://data.sec.gov/api/xbrl/companyfacts/CIK${String(c.cik).padStart(10, '0')}.json`)).facts; }
    catch (e) { if (e.status !== 404) throw e; }
    const x = facts && extract(facts);
    res.setHeader('Cache-Control', 'public, s-maxage=21600, stale-while-revalidate=86400');
    if (!x) return res.status(200).json({ ...base, error: 'no_annual' });
    for (const p of x.periods) p.url = `https://www.sec.gov/Archives/edgar/data/${c.cik}/${p.accn.replace(/-/g, '')}/${p.accn}-index.htm`;
    res.status(200).json({ ...base, ...x });
  } catch (e) { res.setHeader('Cache-Control', 'no-store'); res.status(503).json({ error: 'sec', detail: e.message }); }
};

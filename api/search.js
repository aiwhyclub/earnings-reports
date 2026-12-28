// GET /api/search?q=애플  ->  { results: [{ cik, ticker, name, ko, exact }] }
const { companies, search } = require('./_sec.js');
module.exports = async (req, res) => {
  const q = String((req.query && req.query.q) || '').trim().slice(0, 60);
  if (!q) return res.status(400).json({ error: 'empty' });
  try {
    const results = search(await companies(), q);
    res.setHeader('Cache-Control', 'public, s-maxage=3600, stale-while-revalidate=86400');
    res.status(200).json({ q, results });
  } catch (e) { res.setHeader('Cache-Control', 'no-store'); res.status(503).json({ error: 'sec', detail: e.message }); }
};

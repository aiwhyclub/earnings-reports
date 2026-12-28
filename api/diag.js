// 임시 진단용(브랜치에서만 사용, 합치기 전에 삭제)
module.exports = async (req, res) => {
  const out = [];
  const uas = { app: 'anthropic-ipo-app aiwhyclub@users.noreply.github.com', doc: 'AI Why Club aiwhyclub@users.noreply.github.com' };
  for (const [k, ua] of Object.entries(uas)) for (const u of ['https://www.sec.gov/files/company_tickers.json', 'https://data.sec.gov/submissions/CIK0000320193.json', 'https://data.sec.gov/api/xbrl/companyconcept/CIK0000320193/us-gaap/OperatingIncomeLoss.json']) {
    try { const r = await fetch(u, { headers: { 'User-Agent': ua, 'Accept-Encoding': 'gzip, deflate' }, signal: AbortSignal.timeout(15000) }); const t = await r.text(); out.push([k, u.slice(8, 40), r.status, r.headers.get('server'), t.length, r.ok ? '' : t.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').slice(0, 500)]); }
    catch (e) { out.push([k, u, 'ERR', e.message]); }
    await new Promise(s => setTimeout(s, 300));
  }
  res.setHeader('Cache-Control', 'no-store'); res.status(200).json({ region: process.env.VERCEL_REGION, out });
};

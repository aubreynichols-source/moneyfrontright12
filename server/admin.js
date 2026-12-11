// Owner-only dashboard data. Sign in with ADMIN_PASSWORD (environment variable); with none set, the dashboard is off.
// Visitors are counted anonymously: a one-way hash of address + browser + the day, so nobody can be followed across days.
const express = require('express');
const crypto = require('crypto');

function makeAdmin({ store, live, pay, ipOf, now = () => Date.now() }) {
  const { db } = store;
  db.exec(`
    CREATE TABLE IF NOT EXISTS hits (day TEXT NOT NULL, page TEXT NOT NULL, n INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (day, page));
    CREATE TABLE IF NOT EXISTS visitors (day TEXT NOT NULL, tag TEXT NOT NULL, first INTEGER NOT NULL, PRIMARY KEY (day, tag));
    CREATE TABLE IF NOT EXISTS revenue (day TEXT NOT NULL, source TEXT NOT NULL, usd REAL NOT NULL, PRIMARY KEY (day, source));
  `);
  const q = s => db.prepare(s);
  const Q = {
    hit: q('INSERT INTO hits (day, page, n) VALUES (?, ?, 1) ON CONFLICT(day, page) DO UPDATE SET n = n + 1'),
    vis: q('INSERT OR IGNORE INTO visitors (day, tag, first) VALUES (?, ?, ?)'),
    revPut: q('INSERT INTO revenue (day, source, usd) VALUES (?, ?, ?) ON CONFLICT(day, source) DO UPDATE SET usd = excluded.usd'),
  };
  const day = t => new Date(t).toISOString().slice(0, 10);
  const present = new Map();                 // tag -> { page, since, last, device }
  const secret = crypto.randomBytes(16).toString('hex');   // kept in memory only; changes on restart
  const sessions = new Map();                // token -> expiry
  const fails = new Map();
  setInterval(() => { const t = now(); for (const [k, v] of present) if (t - v.last > 180e3) present.delete(k); for (const [k, v] of sessions) if (v < t) sessions.delete(k); }, 30e3).unref();

  const pub = express.Router();              // no sign-in: anonymous page-view beacon
  pub.post('/hit', express.json({ limit: '1kb' }), (req, res) => {
    const t = now(), d = day(t), ua = String(req.headers['user-agent'] || '');
    const page = String((req.body && req.body.p) || '/').replace(/[^A-Za-z0-9/_-]/g, '').slice(0, 40) || '/';
    const tag = crypto.createHash('sha256').update(d + secret + ipOf(req) + ua).digest('hex').slice(0, 10);
    const cur = present.get(tag);
    if (!cur || cur.page !== page) Q.hit.run(d, page);
    Q.vis.run(d, tag, t);
    present.set(tag, { page, since: cur ? cur.since : t, last: t, device: /Mobi|Android|iPhone/i.test(ua) ? 'phone' : /iPad|Tablet/i.test(ua) ? 'tablet' : 'desktop' });
    res.sendStatus(204);
  });

  const adm = express.Router();
  adm.use(express.json({ limit: '4kb' }));
  adm.post('/login', (req, res) => {
    const pw = process.env.ADMIN_PASSWORD; if (!pw) return res.status(503).json({ error: 'Admin is off. Set ADMIN_PASSWORD on the server.' });
    const k = ipOf(req), f = fails.get(k) || { n: 0, t: now() };
    if (now() - f.t > 15 * 60e3) { f.n = 0; f.t = now(); }
    if (f.n >= 5) return res.status(429).json({ error: 'Too many tries. Wait 15 minutes.' });
    const a = crypto.createHash('sha256').update(String((req.body && req.body.password) || '')).digest(), b = crypto.createHash('sha256').update(pw).digest();
    if (!crypto.timingSafeEqual(a, b)) { f.n++; fails.set(k, f); return res.status(401).json({ error: 'Wrong password.' }); }
    const tok = crypto.randomBytes(24).toString('hex'); sessions.set(crypto.createHash('sha256').update(tok).digest('hex'), now() + 12 * 3600e3);
    res.json({ token: tok });
  });
  adm.use((req, res, next) => {
    const h = String(req.headers.authorization || ''), tok = h.startsWith('Bearer ') ? h.slice(7) : '';
    const exp = sessions.get(crypto.createHash('sha256').update(tok).digest('hex'));
    if (!exp || exp < now()) return res.status(401).json({ error: 'Sign in again.' });
    next();
  });
  adm.post('/revenue', (req, res) => {
    const b = req.body || {}, usd = +b.usd, d = String(b.day || day(now()));
    const src = String(b.source || 'ads').replace(/[^A-Za-z0-9 _-]/g, '').slice(0, 20) || 'ads';
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d) || !(usd >= 0) || usd > 1e6) return res.status(400).json({ error: 'Give a date and a dollar amount.' });
    Q.revPut.run(d, src, Math.round(usd * 100) / 100); res.json({ ok: true });
  });
  // Public receiving addresses for crypto checkout. Secret keys are refused by the address check.
  adm.get('/pay', (req, res) => res.json(pay ? pay.adminView() : { usdc: '', ltc: '', orders: [] }));
  adm.post('/pay', (req, res) => { if (!pay) return res.status(503).json({ error: 'Crypto checkout is not available.' }); const r = pay.setAddrs(req.body || {}); r.error ? res.status(400).json({ error: r.error }) : res.json(pay.adminView()); });
  adm.get('/stats', (req, res) => {
    const t = now(), d = day(t), since = n => t - n * 864e5, one = (sql, ...a) => db.prepare(sql).get(...a);
    const days = [...Array(14)].map((_, i) => day(t - (13 - i) * 864e5));
    const rows = (sql, ...a) => db.prepare(sql).all(...a);
    const byDay = (sql, key = 'd') => { const m = {}; for (const r of rows(sql, since(14))) m[r[key]] = r.n; return days.map(x => m[x] || 0); };
    const dt = "strftime('%Y-%m-%d', {c}/1000, 'unixepoch')";
    const visitorsDay = (() => { const m = {}; for (const r of rows('SELECT day, COUNT(*) n FROM visitors WHERE day >= ? GROUP BY day', days[0])) m[r.day] = r.n; return days.map(x => m[x] || 0); })();
    const viewsDay = (() => { const m = {}; for (const r of rows('SELECT day, SUM(n) n FROM hits WHERE day >= ? GROUP BY day', days[0])) m[r.day] = r.n; return days.map(x => m[x] || 0); })();
    const soloDay = byDay(`SELECT ${dt.replace('{c}', 'at')} d, COUNT(*) n FROM ledger WHERE what='solo' AND at >= ? GROUP BY d`);
    const mpDay = byDay(`SELECT ${dt.replace('{c}', 'ended')} d, COUNT(*) n FROM matches WHERE ended >= ? GROUP BY d`);
    const newDay = byDay(`SELECT ${dt.replace('{c}', 'created')} d, COUNT(*) n FROM accounts WHERE created >= ? GROUP BY d`);
    const sales = rows("SELECT at, d_cr, detail FROM ledger WHERE what='paid' ORDER BY at DESC LIMIT 15");
    const revRows = rows('SELECT day, source, usd FROM revenue WHERE day >= ? ORDER BY day', days[0]);
    const revDay = days.map(x => Math.round(revRows.filter(r => r.day === x).reduce((a, r) => a + r.usd, 0) * 100) / 100);
    const sum = a => a.reduce((x, y) => x + y, 0);
    let longestMp = 0, longestSolo = 0, winsAll = 0;
    for (const r of rows('SELECT rec FROM matches ORDER BY ended DESC LIMIT 200')) { try { const m = JSON.parse(r.rec); longestMp = Math.max(longestMp, (m.ticks || 0) / 10); } catch (_) {} }
    for (const r of rows("SELECT detail FROM ledger WHERE what='solo' ORDER BY at DESC LIMIT 2000")) { try { const d = JSON.parse(r.detail); longestSolo = Math.max(longestSolo, d.seconds || 0); if (d.won) winsAll++; } catch (_) {} }
    const lv = live();
    const people = [...present.values()].sort((a, b) => b.last - a.last);
    const tally = k => { const m = {}; for (const p of people) m[p[k]] = (m[p[k]] || 0) + 1; return m; };
    res.json({
      at: t, live: { visitors: people.length, pages: tally('page'), devices: tally('device'), rooms: lv.rooms, playersInMatches: lv.players, tickAvgMs: lv.tickAvgMs,
        list: people.slice(0, 60).map(p => ({ page: p.page, device: p.device, mins: Math.round((t - p.since) / 60e3), seenSecAgo: Math.round((t - p.last) / 1e3) })) },
      days, visitors: visitorsDay, views: viewsDay, solo: soloDay, multiplayer: mpDay, newAccounts: newDay, revenue: revDay,
      totals: {
        accounts: one('SELECT COUNT(*) n FROM accounts').n, members: one("SELECT COUNT(*) n FROM accounts WHERE CAST(json_extract(state,'$.mf_member') AS INTEGER) > ?", t).n,
        gamesToday: soloDay[13] + mpDay[13], games14d: sum(soloDay) + sum(mpDay), gamesAll: one("SELECT COUNT(*) n FROM ledger WHERE what IN ('solo','match')").n,
        visitorsToday: visitorsDay[13], viewsToday: viewsDay[13], visitors14d: sum(visitorsDay),
        revenueToday: revDay[13], revenue14d: Math.round(sum(revDay) * 100) / 100, revenueAll: Math.round(one('SELECT COALESCE(SUM(usd),0) n FROM revenue').n * 100) / 100,
        gamesPerVisitor: visitorsDay[13] ? +((soloDay[13] + mpDay[13]) / visitorsDay[13]).toFixed(2) : 0,
        rpm14d: sum(viewsDay) ? +(sum(revDay) / sum(viewsDay) * 1000).toFixed(2) : 0,
        creditsInCirculation: one("SELECT COALESCE(SUM(CAST(json_extract(state,'$.mf_cr') AS INTEGER)),0) n FROM accounts").n,
        longestSoloMin: +(longestSolo / 60).toFixed(1), longestMultiplayerMin: +(longestMp / 60).toFixed(1), soloWins: winsAll,
        returning7d: one("SELECT COUNT(DISTINCT account) n FROM ledger WHERE what IN ('solo','match') AND at >= ?", since(7)).n,
      },
      topPages: rows('SELECT page, SUM(n) n FROM hits WHERE day >= ? GROUP BY page ORDER BY n DESC LIMIT 8', days[0]),
      topPlayers: rows("SELECT name, CAST(json_extract(state,'$.mf_xp') AS INTEGER) xp FROM accounts ORDER BY xp DESC LIMIT 5"),
      sales: sales.map(r => ({ at: r.at, detail: r.detail })), revenueRows: revRows.slice(-20),
    });
  });
  return { pub, adm };
}
module.exports = { makeAdmin };

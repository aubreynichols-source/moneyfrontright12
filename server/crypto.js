// Crypto checkout for the Command Pass and bundles: USDC on Solana, and Litecoin.
// The owner stores PUBLIC receiving addresses in the admin dashboard (never a private key; those are refused).
// An order shows the buyer an exact amount; the server watches the chain for a payment of exactly that amount
// after the order was made, then grants the item once. Nothing here can move or spend funds.
// Env (all optional): SOLANA_RPC, LTC_API, ONRAMP_URL (link for buying crypto with a card).
const express = require('express');
const crypto = require('crypto');

const USDC_MINT = 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v';
const B58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';
function b58len(s) { let n = 0n; for (const c of s) { const i = B58.indexOf(c); if (i < 0) return -1; n = n * 58n + BigInt(i); } let len = 0; while (n > 0n) { len++; n >>= 8n; } for (const c of s) { if (c === '1') len++; else break; } return len; }
const okSol = a => typeof a === 'string' && a.length >= 32 && a.length <= 44 && b58len(a) === 32;
const okLtc = a => typeof a === 'string' && /^(ltc1[ac-hj-np-z02-9]{20,90}|[LM3][1-9A-HJ-NP-Za-km-z]{25,34})$/.test(a);
const EXPIRE = 2 * 3600e3;

function makeCrypto({ store, quote, grant, accountFromToken, env = process.env, now = () => Date.now(), getJson, rpc }) {
  const db = store.db;
  db.exec(`CREATE TABLE IF NOT EXISTS settings (k TEXT PRIMARY KEY, v TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS crypto_orders (id TEXT PRIMARY KEY, account TEXT NOT NULL, item TEXT NOT NULL, coin TEXT NOT NULL, amount TEXT NOT NULL, usd REAL NOT NULL, addr TEXT NOT NULL, created INTEGER NOT NULL, status TEXT NOT NULL, tx TEXT);
    CREATE TABLE IF NOT EXISTS crypto_tx (tx TEXT PRIMARY KEY, order_id TEXT)`);
  const setting = (k) => { const r = db.prepare('SELECT v FROM settings WHERE k = ?').get(k); return r ? r.v : ''; };
  const put = (k, v) => db.prepare('INSERT INTO settings (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v').run(k, v);
  const SOLRPC = env.SOLANA_RPC || 'https://api.mainnet-beta.solana.com', LTCAPI = (env.LTC_API || 'https://litecoinspace.org/api').replace(/\/$/, '');
  const jget = getJson || (async url => { const r = await fetch(url, { signal: AbortSignal.timeout(10000) }); if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  const jrpc = rpc || (async (method, params) => { const r = await fetch(SOLANA_URL(), { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ jsonrpc: '2.0', id: 1, method, params }), signal: AbortSignal.timeout(15000) }); const j = await r.json(); if (j.error) throw new Error(j.error.message); return j.result; });
  function SOLANA_URL() { return SOLRPC; }

  const addrs = () => ({ usdc: setting('addr_usdc'), ltc: setting('addr_ltc') });
  function setAddrs(b) {
    const out = {};
    for (const [coin, test, key] of [['usdc', okSol, 'usdc'], ['ltc', okLtc, 'ltc']]) {
      if (b[key] == null) continue; const v = String(b[key]).trim();
      if (v === '') { put('addr_' + coin, ''); continue; }
      if (!test(v)) return { error: coin === 'usdc' ? 'That is not a Solana wallet address. Paste the public address only (32 to 44 characters). Secret keys are never accepted.' : 'That is not a Litecoin address (starts with ltc1, L, M or 3). Paste the public address only.' };
      put('addr_' + coin, v); out[coin] = v;
    }
    return { ok: true };
  }
  const client = () => { const a = addrs(), coins = []; if (a.usdc) coins.push({ id: 'usdc', name: 'USDC', net: 'Solana' }); if (a.ltc) coins.push({ id: 'ltc', name: 'Litecoin', net: 'Litecoin' }); return { on: coins.length > 0, coins, onramp: /^https:\/\//.test(env.ONRAMP_URL || '') ? env.ONRAMP_URL : 'https://www.moonpay.com/buy' }; };

  let rateAt = 0, rate = 0;
  async function ltcUsd() { if (rate && now() - rateAt < 60e3) return rate; const j = await jget('https://api.coingecko.com/api/v3/simple/price?ids=litecoin&vs_currencies=usd'); const r = +(j && j.litecoin && j.litecoin.usd); if (!(r > 1)) throw new Error('No rate'); rate = r; rateAt = now(); return r; }

  // Amounts are whole base units (USDC 6 decimals, LTC 8). The last four digits are a unique tag per open order, so two buyers never share an amount.
  const taken = coin => new Set(db.prepare("SELECT amount FROM crypto_orders WHERE coin = ? AND status = 'pending' AND created > ?").all(coin, now() - EXPIRE).map(r => r.amount));
  function fmt(coin, base) { const dec = coin === 'usdc' ? 6 : 8, s = String(base).padStart(dec + 1, '0'); return (s.slice(0, -dec) + '.' + s.slice(-dec)).replace(/0+$/, '').replace(/\.$/, '.0'); }

  async function start(acct, { kind, id, coin }) {
    const c = client(); if (!c.on) return { status: 503, error: 'Crypto payments are not switched on yet.' };
    if (!c.coins.find(x => x.id === coin)) return { status: 400, error: 'Pick one of the listed coins.' };
    if (!['member', 'bundle'].includes(kind)) return { status: 400, error: 'Unknown purchase.' };
    const q = quote(acct, kind, null, kind === 'member' ? null : String(id || '')); if (q.error) return { status: 400, error: q.error };
    const usd = q.usd, addr = addrs()[coin], used = taken(coin);
    let base; if (coin === 'usdc') base = Math.round(usd * 100) * 10000; else { let r; try { r = await ltcUsd(); } catch (_) { return { status: 503, error: 'Could not get the Litecoin price right now. Try again in a minute.' }; } base = Math.round(usd / r * 1e8 / 10000) * 10000; }
    let n = 1 + crypto.randomInt(9000); for (let i = 0; i < 9999 && used.has(String(base + n)); i++) n = n % 9999 + 1;
    const amount = String(base + n), oid = 'co_' + crypto.randomBytes(8).toString('hex');
    db.prepare('INSERT INTO crypto_orders (id, account, item, coin, amount, usd, addr, created, status) VALUES (?,?,?,?,?,?,?,?,?)').run(oid, acct.id, kind === 'member' ? 'member' : 'bundle:' + id, coin, amount, usd, addr, now(), 'pending');
    return { status: 200, order: view(db.prepare('SELECT * FROM crypto_orders WHERE id = ?').get(oid)) };
  }
  const view = o => ({ id: o.id, coin: o.coin, net: o.coin === 'usdc' ? 'Solana' : 'Litecoin', amount: fmt(o.coin, BigInt(o.amount)), addr: o.addr, usd: o.usd, status: o.status === 'pending' && now() - o.created > EXPIRE ? 'expired' : o.status, expires: o.created + EXPIRE, item: o.item });

  function finish(o, tx) {
    if (db.prepare('SELECT 1 FROM crypto_tx WHERE tx = ?').get(tx)) return;
    db.prepare('INSERT INTO crypto_tx (tx, order_id) VALUES (?, ?)').run(tx, o.id);
    const acct = store.S.acctById.get(o.account); let note = 'paid';
    if (acct) { const [kind, , iid] = o.item === 'member' ? ['member'] : ['bundle', null, o.item.slice(7)]; const r = grant(acct, kind, null, iid || null, 'crypto:' + o.coin + ':' + tx); if (r.r) note = 'paid, but: ' + r.r; }
    db.prepare("UPDATE crypto_orders SET status = 'paid', tx = ? WHERE id = ?").run(tx, o.id);
    if (note !== 'paid') console.error('crypto: order', o.id, note);
  }

  const ata = {};
  async function scanSolana(orders) {
    const owner = addrs().usdc; if (!owner) return;
    if (!ata[owner]) { const r = await jrpc('getTokenAccountsByOwner', [owner, { mint: USDC_MINT }, { encoding: 'jsonParsed' }]); if (!r.value || !r.value.length) return; ata[owner] = r.value[0].pubkey; }
    const sigs = await jrpc('getSignaturesForAddress', [ata[owner], { limit: 40, commitment: 'finalized' }]);
    for (const s of sigs) {
      if (s.err || db.prepare('SELECT 1 FROM crypto_tx WHERE tx = ?').get(s.signature)) continue;
      if (s.blockTime && orders.every(o => s.blockTime * 1000 < o.created - 60e3)) continue;
      const t = await jrpc('getTransaction', [s.signature, { encoding: 'jsonParsed', maxSupportedTransactionVersion: 0, commitment: 'finalized' }]); if (!t || !t.meta || t.meta.err) continue;
      const sum = (arr) => (arr || []).filter(b => b.mint === USDC_MINT && b.owner === owner).reduce((x, b) => x + BigInt(b.uiTokenAmount.amount), 0n);
      const got = sum(t.meta.postTokenBalances) - sum(t.meta.preTokenBalances);
      const o = orders.find(o => BigInt(o.amount) === got && (t.blockTime || 0) * 1000 >= o.created - 60e3); if (o) { finish(o, s.signature); o.status = 'paid'; }
    }
  }
  async function scanLtc(orders) {
    const addr = addrs().ltc; if (!addr) return;
    const txs = await jget(LTCAPI + '/address/' + addr + '/txs');
    for (const t of txs || []) {
      if (!t.status || !t.status.confirmed || db.prepare('SELECT 1 FROM crypto_tx WHERE tx = ?').get(t.txid)) continue;
      const got = (t.vout || []).filter(v => v.scriptpubkey_address === addr).reduce((x, v) => x + BigInt(v.value), 0n);
      const o = orders.find(o => BigInt(o.amount) === got && (t.status.block_time || 0) * 1000 >= o.created - 60e3); if (o) { finish(o, t.txid); o.status = 'paid'; }
    }
  }
  let busy = false;
  async function sweep() {
    if (busy) return; busy = true;
    try {
      const open = db.prepare("SELECT * FROM crypto_orders WHERE status = 'pending' AND created > ?").all(now() - EXPIRE);
      for (const [coin, fn] of [['usdc', scanSolana], ['ltc', scanLtc]]) { const os = open.filter(o => o.coin === coin); if (os.length) { try { await fn(os); } catch (e) { console.error('crypto scan', coin, e.message); } } }
    } finally { busy = false; }
  }
  let timer = null; const begin = () => { timer = setInterval(sweep, 25e3); timer.unref(); };

  const router = express.Router(); router.use(express.json({ limit: '2kb' }));
  const auth = (req, res, next) => { const h = String(req.headers.authorization || ''), a = accountFromToken(h.startsWith('Bearer ') ? h.slice(7) : ''); if (!a) return res.status(401).json({ error: 'Sign in again.' }); req.acct = a; next(); };
  router.get('/options', (req, res) => res.json(client()));
  router.post('/start', auth, async (req, res) => { const b = req.body || {}; const r = await start(req.acct, { kind: String(b.kind || ''), id: b.id, coin: String(b.coin || '') }); r.error ? res.status(r.status).json({ error: r.error }) : res.json(r.order); });
  let lastPoll = 0;
  router.get('/order/:id', auth, async (req, res) => {
    const o = db.prepare('SELECT * FROM crypto_orders WHERE id = ? AND account = ?').get(String(req.params.id), req.acct.id); if (!o) return res.status(404).json({ error: 'No such order.' });
    if (o.status === 'pending' && now() - lastPoll > 8e3) { lastPoll = now(); await sweep(); }
    res.json(view(db.prepare('SELECT * FROM crypto_orders WHERE id = ?').get(o.id)));
  });
  const adminView = () => ({ ...addrs(), orders: db.prepare('SELECT id, item, coin, amount, usd, created, status, tx FROM crypto_orders ORDER BY created DESC LIMIT 15').all().map(o => ({ ...o, amount: fmt(o.coin, BigInt(o.amount)), status: o.status === 'pending' && now() - o.created > EXPIRE ? 'expired' : o.status })) });
  return { router, client, addrs, setAddrs, adminView, sweep, begin, start, okSol, okLtc };
}
module.exports = { makeCrypto, okSol, okLtc };

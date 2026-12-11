// Paddle Billing: the server only grants what a verified Paddle webhook says was paid for.
// Env: PADDLE_WEBHOOK_SECRET (notification secret key), PADDLE_CLIENT_TOKEN (public client-side token), PADDLE_ENV (sandbox|production),
//      PADDLE_PRICES (JSON: {"member":"pri_...","bundle:midas":"pri_..."}). Nothing here works until all four are set.
const crypto = require('crypto');

function makePaddle({ store, paidGrant, env = process.env, now = () => Date.now() }) {
  const secret = env.PADDLE_WEBHOOK_SECRET || '', token = env.PADDLE_CLIENT_TOKEN || '', mode = env.PADDLE_ENV === 'production' ? 'production' : 'sandbox';
  let prices = {}; try { prices = JSON.parse(env.PADDLE_PRICES || '{}') || {}; } catch (_) {}
  const byPrice = {}; for (const k of Object.keys(prices)) byPrice[prices[k]] = k;
  const on = !!(secret && token && Object.keys(prices).length);
  store.db.exec('CREATE TABLE IF NOT EXISTS paddle_tx (id TEXT PRIMARY KEY, account TEXT, at INTEGER NOT NULL, items TEXT)');
  const seen = store.db.prepare('SELECT id FROM paddle_tx WHERE id = ?'), put = store.db.prepare('INSERT OR IGNORE INTO paddle_tx (id, account, at, items) VALUES (?, ?, ?, ?)');

  function verify(raw, header) {
    const parts = {}; for (const kv of String(header || '').split(';')) { const [k, v] = kv.split('='); if (k && v) parts[k.trim()] = v.trim(); }
    if (!parts.ts || !parts.h1 || Math.abs(now() / 1000 - +parts.ts) > 300) return false;
    const want = crypto.createHmac('sha256', secret).update(parts.ts + ':' + raw).digest('hex');
    const a = Buffer.from(want), b = Buffer.from(parts.h1); return a.length === b.length && crypto.timingSafeEqual(a, b);
  }
  // returns { status, body }
  function handle(raw, header) {
    if (!on) return { status: 503, body: 'Paddle is not set up.' };
    if (!verify(raw, header)) return { status: 400, body: 'Bad signature.' };
    let ev; try { ev = JSON.parse(raw); } catch (_) { return { status: 400, body: 'Bad body.' }; }
    if (ev.event_type !== 'transaction.completed') return { status: 200, body: 'ignored' };   // refunds and cancellations are handled by hand for now
    const d = ev.data || {}, id = String(d.id || ''), acctId = d.custom_data && d.custom_data.account;
    if (!id) return { status: 400, body: 'No id.' };
    if (seen.get(id)) return { status: 200, body: 'duplicate' };
    const acct = store.S.acctById.get(String(acctId || ''));
    if (!acct) { console.error('paddle: unknown account on', id); return { status: 200, body: 'no account' }; }   // 200 so Paddle stops retrying; check the log and grant by hand
    const done = [];
    for (const it of d.items || []) {
      const pid = (it.price && it.price.id) || it.price_id, key = byPrice[pid]; if (!key) continue;
      const [kind, cat, iid] = key === 'member' ? ['member'] : key.startsWith('bundle:') ? ['bundle', null, key.slice(7)] : key.startsWith('item:') ? ['item', ...key.slice(5).split(':')] : [null];
      if (!kind) continue;
      const r = paidGrant(store.S.acctById.get(acct.id), kind, cat || null, iid || null, 'paddle:' + id);
      done.push(key + (r.r ? ' (' + r.r + ')' : ''));
    }
    put.run(id, acct.id, now(), JSON.stringify(done));
    return { status: 200, body: 'ok' };
  }
  return { on, handle, verify, client: () => ({ on, token: on ? token : '', env: mode, prices: on ? prices : {} }) };
}
module.exports = { makePaddle };

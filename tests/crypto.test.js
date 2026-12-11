// Crypto checkout test: real account store, fake blockchain. node tests/crypto.test.js
const path = require('path'), fs = require('fs'), os = require('os'), express = require('express');
const { openStore } = require('../server/store'), { makeApi } = require('../server/api'), { makeCrypto, okSol, okLtc } = require('../server/crypto');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'mfcr-')), store = openStore(path.join(dir, 't.db'));
  let T = 1e12; const now = () => T;
  const api = makeApi({ store, now }); const app = express(); app.use(express.json()); app.use('/api', api.router);
  const srv = app.listen(0), U = 'http://127.0.0.1:' + srv.address().port;
  const g = await (await fetch(U + '/api/auth/guest', { method: 'POST', headers: { 'content-type': 'application/json' }, body: '{"edition":"free"}' })).json();
  const acct = store.S.acctById.get(g.id);
  const OWNER = 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', LTC = 'ltc1qw508d6qejxtdg4y5r3zarvary0c5xw7kgmn4n9';
  ok(okSol(OWNER) && !okSol('x'.repeat(88)) && !okSol('0OIl' + 'a'.repeat(30)), 'solana address check');
  ok(okLtc(LTC) && okLtc('LbTjMGN7gELw4KgthdSzMeQvTz1hY6Y1sf') && !okLtc('T' + 'a'.repeat(50)) && !okLtc('6Pf' + 'a'.repeat(48)), 'litecoin address check, WIF keys refused');
  let chain = { sigs: [], txs: {}, ltc: [] };
  const rpc = async (m, p) => { if (m === 'getTokenAccountsByOwner') return { value: [{ pubkey: 'ATAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx' }] }; if (m === 'getSignaturesForAddress') return chain.sigs; if (m === 'getTransaction') return chain.txs[p[0]]; throw new Error(m); };
  const getJson = async u => u.includes('coingecko') ? { litecoin: { usd: 100 } } : chain.ltc;
  const pay = makeCrypto({ store, quote: api.quote, grant: api.paidGrant, accountFromToken: api.accountFromToken, now, rpc, getJson, env: {} });
  ok(!pay.client().on, 'off with no address');
  ok((await pay.start(acct, { kind: 'member', coin: 'usdc' })).status === 503, 'start refused when off');
  ok(pay.setAddrs({ usdc: 'secretkey' }).error && !pay.client().on, 'bad address refused');
  ok(pay.setAddrs({ usdc: OWNER, ltc: LTC }).ok && pay.client().coins.length === 2, 'addresses saved');
  // USDC order
  const r = await pay.start(acct, { kind: 'member', coin: 'usdc' }); ok(r.status === 200 && /^4\.99\d{4}$/.test(r.order.amount), 'usdc order amount ' + (r.order && r.order.amount));
  const r2 = await pay.start(acct, { kind: 'member', coin: 'usdc' }); ok(r2.order.amount !== r.order.amount, 'two open orders never share an amount');
  ok((await pay.start(acct, { kind: 'item', coin: 'usdc' })).status === 400, 'only pass and bundles sell');
  ok((await pay.start(acct, { kind: 'bundle', id: 'nope', coin: 'usdc' })).status === 400, 'unknown bundle refused');
  const base = BigInt(Math.round(+r.order.amount * 1e6));
  const mk = (amt, bt) => ({ blockTime: bt, meta: { err: null, preTokenBalances: [], postTokenBalances: [{ mint: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', owner: OWNER, uiTokenAmount: { amount: String(amt) } }] } });
  // wrong amount does nothing; right amount grants once
  chain.sigs = [{ signature: 's1', err: null, blockTime: T / 1000 + 5 }, { signature: 's2', err: null, blockTime: T / 1000 + 6 }];
  chain.txs = { s1: mk(base + 1n, T / 1000 + 5), s2: mk(base, T / 1000 + 6) };
  T += 10000; await pay.sweep();
  const st = store.db.prepare('SELECT id,status FROM crypto_orders').all(); ok(st.filter(o => o.status === 'paid').length === 1, 'exactly one order paid: ' + JSON.stringify(st));
  const A = JSON.parse(store.S.acctById.get(acct.id).state); ok(Object.keys(A).some(k => /member/i.test(k)), 'membership granted: ' + Object.keys(A).join(','));
  T += 10000; await pay.sweep(); ok(store.db.prepare("SELECT COUNT(*) n FROM crypto_tx").get().n === 1, 'same tx never counted twice');
  // old payment from before the order is ignored
  const r3 = await pay.start(acct, { kind: 'bundle', id: 'midas', coin: 'usdc' }); ok(r3.status === 200, 'bundle order: ' + JSON.stringify(r3));
  chain.sigs = [{ signature: 's9', err: null, blockTime: T / 1000 - 9999 }]; chain.txs.s9 = mk(BigInt(Math.round(+r3.order.amount * 1e6)), T / 1000 - 9999); await pay.sweep();
  ok(store.db.prepare("SELECT status FROM crypto_orders WHERE id = ?").get(r3.order.id).status === 'pending', 'old payment ignored');
  // litecoin
  const l = await pay.start(acct, { kind: 'bundle', id: 'midas', coin: 'ltc' }); ok(l.status === 200 && Math.abs(+l.order.amount - l.order.usd / 100) < 0.001, 'ltc amount ' + (l.order && l.order.amount));
  chain.ltc = [{ txid: 'L1', status: { confirmed: false }, vout: [{ scriptpubkey_address: LTC, value: Math.round(+l.order.amount * 1e8) }] }]; await pay.sweep();
  ok(store.db.prepare("SELECT status FROM crypto_orders WHERE id = ?").get(l.order.id).status === 'pending', 'unconfirmed ltc waits');
  chain.ltc[0].status = { confirmed: true, block_time: T / 1000 + 1 }; T += 5000; await pay.sweep();
  ok(store.db.prepare("SELECT status FROM crypto_orders WHERE id = ?").get(l.order.id).status === 'paid', 'confirmed ltc paid');
  // expiry
  const e = await pay.start(acct, { kind: 'member', coin: 'ltc' }); T += 3 * 3600e3; ok(pay.adminView().orders.find(o => o.id === e.order.id).status === 'expired', 'orders expire');
  srv.close(); console.log('PASSED', pass, 'FAILED', fail); process.exit(fail ? 1 : 0);
})();

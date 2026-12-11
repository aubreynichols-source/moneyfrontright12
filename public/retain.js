// Daily supply drop and "next unlock" strip. Renders into <div id="retain"> on the Hideout and Profile pages.
// Uses the page's own shared rules (SKINS, isOwned, crPrice, crGet) and mfApi for the server-side daily claim.
(function () {
  var box = document.getElementById('retain'); if (!box) return;
  var LADDER = [50, 60, 75, 90, 110, 130, 200];
  var css = document.createElement('style');
  css.textContent = '#retain{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:14px;margin:0 0 26px}' +
    '#retain .rt{border:1px solid var(--bd,#25352c);background:var(--card,#0f1813);padding:16px 18px;border-radius:4px;min-width:0}' +
    '#retain h3{margin:0 0 4px;font:700 17px/1.2 var(--display,inherit);letter-spacing:.01em}#retain p{margin:0;color:var(--mut,#93a497);font-size:13.5px;line-height:1.5}' +
    '#retain .days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:5px;margin:12px 0}' +
    '#retain .d{border:1px solid var(--bd,#25352c);padding:6px 0 5px;text-align:center;font:600 12px/1.2 var(--mono,monospace);color:var(--mut,#93a497);border-radius:3px}' +
    '#retain .d small{display:block;font-size:10px;opacity:.75;margin-bottom:2px}#retain .d.got{background:rgba(185,245,92,.12);border-color:rgba(185,245,92,.45);color:#d9f7b0}' +
    '#retain .d.now{border-color:#ffd34d;color:#ffe7a1}#retain .row{display:flex;gap:12px;align-items:center;flex-wrap:wrap}' +
    '#retain button{font:700 13px inherit;padding:9px 16px;border:0;border-radius:3px;background:#b9f55c;color:#07110d;cursor:pointer}#retain button[disabled]{opacity:.45;cursor:default}' +
    '#retain .bar{height:8px;background:rgba(255,255,255,.07);border-radius:4px;overflow:hidden;margin:12px 0 8px}#retain .bar i{display:block;height:100%;background:linear-gradient(90deg,#b9f55c,#ffd34d);transition:width .9s cubic-bezier(.2,.7,.2,1)}' +
    '#retain a{color:#b9f55c}@media(max-width:720px){#retain{grid-template-columns:minmax(0,1fr)}}';
  document.head.appendChild(css);
  var msg = '';
  function day(t) { return new Date(t).toISOString().slice(0, 10); }
  function state() { var d = {}; try { d = JSON.parse(localStorage.getItem('mf_daily') || '{}') || {}; } catch (_) {} return d; }
  function online() { try { return typeof mfApi === 'function' && typeof MF_SYNC !== 'undefined' && !!MF_SYNC.token; } catch (_) { return false; } }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function next() {
    var best = null;
    try { SKIN_CATS.forEach(function (c) { (SKINS[c[0]] || []).forEach(function (it) { if (isOwned(c[0], it.id)) return; var p = crPrice(c[0], it.id); if (p == null) return; if (!best || p < best.p) best = { name: it.name, p: p }; }); }); } catch (_) {}
    return best;
  }
  function render() {
    var d = state(), today = day(Date.now()), yday = day(Date.now() - 864e5);
    var done = d.day === today, alive = done || d.day === yday, streak = alive ? (d.streak | 0) : 0;
    var pos = done ? ((streak - 1) % 7) : (streak % 7);       // the slot claimed today, or the one about to be claimed
    var cells = LADDER.map(function (v, i) { var cls = i < pos || (done && i === pos) ? 'got' : (!done && i === pos ? 'now' : ''); return '<div class="d ' + cls + '"><small>Day ' + (i + 1) + '</small>' + v + '</div>'; }).join('');
    var on = online(), h = '<section class="rt" aria-label="Daily supply drop"><h3>Daily supply drop</h3>';
    h += '<p>' + (done ? 'Collected. Come back tomorrow for ' + LADDER[streak % 7] + ' Credits' + (streak > 0 ? ' (day ' + (streak + 1) + ' in a row).' : '.') : (streak > 0 ? 'Day ' + (streak + 1) + ' in a row. Miss a day and the ladder starts again.' : 'Free Credits every day. Come back on consecutive days and the drop grows.')) + '</p>';
    h += '<div class="days">' + cells + '</div><div class="row"><button type="button" id="rtClaim"' + (done || !on ? ' disabled' : '') + '>' + (done ? 'Collected today' : 'Collect ' + LADDER[pos] + ' Credits') + '</button><p id="rtMsg">' + esc(msg || (on ? '' : 'Needs the game server to collect.')) + '</p></div></section>';
    var u = next(), cr = 0; try { cr = crGet(); } catch (_) {}
    h += '<section class="rt" aria-label="Next unlock"><h3>Next unlock</h3>';
    if (u) { var pct = Math.min(100, Math.round(cr / u.p * 100)); h += '<p>' + (cr >= u.p ? 'You have enough for <b>' + esc(u.name) + '</b>. Grab it in the <a href="/hideout#items">shop</a>.' : '<b>' + esc(u.name) + '</b> · ' + (u.p - cr).toLocaleString() + ' Credits to go') + '</p><div class="bar"><i style="width:' + pct + '%"></i></div><p>' + cr.toLocaleString() + ' / ' + u.p.toLocaleString() + ' Credits</p>'; }
    else h += '<p>You own everything that Credits can buy. Nice.</p>';
    h += '</section>';
    box.innerHTML = h;
    var b = document.getElementById('rtClaim');
    if (b) b.onclick = function () {
      b.disabled = true;
      mfApi('/daily', {}).then(function (j) { msg = '+' + j.got + ' Credits.'; dispatchEvent(new Event('mf-sync')); render(); })
        .catch(function (e) { msg = e.message; render(); });
    };
  }
  render(); addEventListener('mf-sync', render);
  // the server copy arrives after sign-in; draw again once it has had a moment
  setTimeout(render, 2500);
})();

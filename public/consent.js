// Cookie choice + ad slots. Nothing from an ad network loads until the visitor accepts.
// Set the ad details in config.js: window.MF_ADS = { script: 'https://… (optional Social Bar)', slots: { home: {key:'…', w:728, h:90} } } (Adsterra).
(function () {
  var KEY = 'mf_consent', ADS = window.MF_ADS || {};
  function get() { try { return localStorage.getItem(KEY); } catch (_) { return null; } }
  function put(v) { try { localStorage.setItem(KEY, v); } catch (_) {} }
  function track() { // anonymous page-view count for the site owner; no cookie, no id (see /privacy)
    try { if (navigator.sendBeacon) navigator.sendBeacon('/api/hit', new Blob([JSON.stringify({ p: location.pathname })], { type: 'application/json' })); } catch (_) {}
  }
  function member() { try { return (+localStorage.getItem('mf_member') || 0) > Date.now(); } catch (_) { return false; } }
  function loadAds() {
    if (member()) return;
    if (window.__mfAds || !/^https:\/\//.test(ADS.script || '')) return; window.__mfAds = 1;
    var s = document.createElement('script'); s.async = true; s.src = ADS.script; s.crossOrigin = 'anonymous'; document.head.appendChild(s);
  }
  function ads_slot(n) { var d = ADS.slots && ADS.slots[n]; return d && /^[A-Za-z0-9]{16,40}$/.test(d.key || '') ? { key: d.key, w: +d.w || 728, h: +d.h || 90 } : null; }
  function slots() {
    var on = !member() && get() === 'yes';
    [].forEach.call(document.querySelectorAll('.adslot'), function (el) {
      if (!on) { el.hidden = true; return; }
      el.hidden = false;
      if (el.dataset.ready) return; el.dataset.ready = 1;
      var lab = document.createElement('small'); lab.textContent = 'Advertisement'; el.appendChild(lab);
      var d = ads_slot(el.dataset.slot); if (!d) { el.hidden = true; return; }
      // Adsterra banner: each slot runs in its own small frame so atOptions never clashes between slots.
      var f = document.createElement('iframe'); f.width = d.w; f.height = d.h; f.style.cssText = 'border:0;max-width:100%;display:block;margin:0 auto'; f.setAttribute('scrolling', 'no'); f.setAttribute('title', 'Advertisement');
      f.srcdoc = '<body style="margin:0"><script>atOptions={key:' + JSON.stringify(d.key) + ',format:"iframe",height:' + d.h + ',width:' + d.w + ',params:{}};<\/script><script src="https://www.highperformanceformat.com/' + encodeURIComponent(d.key) + '/invoke.js"><\/script>';
      el.appendChild(f);
    });
  }
  function bar() {
    var old = document.getElementById('mf-consent'); if (old) old.remove();
    var b = document.createElement('div'); b.id = 'mf-consent'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Cookie choices');
    b.innerHTML = '<p><b>Cookies and ads.</b> Moneyfront is free because of ads. With your OK, our ad partners may use cookies to show and measure ads. Declining keeps the game fully playable. <a href="/privacy">Privacy policy</a></p><div><button type="button" data-v="no">Decline</button><button type="button" data-v="yes" class="y">Accept</button></div>';
    b.onclick = function (e) { var v = e.target.dataset && e.target.dataset.v; if (!v) return; put(v); b.remove(); if (v === 'yes') loadAds(); slots(); };
    document.body.appendChild(b);
  }
  var css = document.createElement('style');
  css.textContent = '#mf-consent{position:fixed;left:max(12px,env(safe-area-inset-left,0px));right:max(12px,env(safe-area-inset-right,0px));bottom:max(12px,env(safe-area-inset-bottom,0px));z-index:100;max-width:760px;margin:0 auto;background:#111a15;color:#edf1e6;border:1px solid #2c4236;border-left:3px solid #b9f55c;padding:14px 16px;display:flex;gap:16px;align-items:center;flex-wrap:wrap;font:14px/1.45 "DM Sans",system-ui,sans-serif;box-shadow:0 10px 40px #000a}#mf-consent p{margin:0;flex:1 1 280px}#mf-consent a{color:#b9f55c}#mf-consent div{display:flex;gap:8px}#mf-consent button{font:700 13px "DM Sans",system-ui,sans-serif;padding:9px 16px;border:1px solid #3a5446;background:transparent;color:#edf1e6;cursor:pointer}#mf-consent button.y{background:#b9f55c;color:#07110d;border-color:#b9f55c}.adslot{max-width:970px;min-height:90px;margin:24px auto;padding:0 16px;text-align:center}.adslot small{display:block;font-size:11px;color:#83958a;letter-spacing:.08em;text-transform:uppercase;margin-bottom:4px}';
  document.head.appendChild(css);
  function init() {
    track(); setInterval(function () { if (!document.hidden) track(); }, 60000);
    var foot = document.querySelector('.foot-in > div');
    if (foot && !document.getElementById('mf-cookie-link')) { var a = document.createElement('a'); a.href = '#'; a.id = 'mf-cookie-link'; a.textContent = 'Cookie settings'; a.onclick = function (e) { e.preventDefault(); bar(); }; foot.appendChild(a); }
    if (get() === 'yes') loadAds(); else if (!get() && !member()) bar();
    slots();
    addEventListener('mf-sync', function () { if (member()) { var b = document.getElementById('mf-consent'); if (b) b.remove(); } slots(); });
  }
  window.mfCookieSettings = bar;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

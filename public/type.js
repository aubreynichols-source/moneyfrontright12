// Typeface sets for the whole site. The site default is window.MF_TYPE in config.js ('field' if unset).
// Open any page with ?fonts to get the picker; a choice there applies only to your own browser until you copy it into config.js.
(function () {
  var SETS = {
    field:     { name: 'Field manual', disp: 'Barlow Condensed', body: 'DM Sans', url: '' },
    stencil:   { name: 'Stencil yard', disp: 'Big Shoulders Display', body: 'IBM Plex Sans', url: 'family=Big+Shoulders+Display:wght@700;800;900&family=IBM+Plex+Sans:wght@400;500;600;700' },
    editorial: { name: 'War room press', disp: 'Fraunces', body: 'Work Sans', url: 'family=Fraunces:opsz,wght@9..144,600;9..144,800;9..144,900&family=Work+Sans:wght@400;500;600;700' },
    poster:    { name: 'Recruiting poster', disp: 'Teko', body: 'Source Sans 3', url: 'family=Teko:wght@500;600;700&family=Source+Sans+3:wght@400;500;600;700' },
    dispatch:  { name: 'Dispatch', disp: 'Saira Extra Condensed', body: 'Karla', url: 'family=Saira+Extra+Condensed:wght@600;700;800;900&family=Karla:wght@400;500;600;700' },
    archive:   { name: 'Archive', disp: 'Archivo Narrow', body: 'Archivo', url: 'family=Archivo+Narrow:wght@500;600;700&family=Archivo:wght@400;500;600;700' }
  };
  var get = function (k) { try { return localStorage.getItem(k); } catch (_) { return null; } };
  var put = function (k, v) { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch (_) {} };
  if (/[?&]fonts\b/.test(location.search)) put('mf_type_picker', '1');
  var site = SETS[window.MF_TYPE] ? window.MF_TYPE : 'field';
  var cur = SETS[get('mf_type')] ? get('mf_type') : site;
  var orig = new WeakMap(), loaded = {};

  function eachRule(fn) {
    [].forEach.call(document.styleSheets, function (sh) {
      var rules; try { rules = sh.cssRules; } catch (_) { return; }       // other-origin sheets (Google Fonts) can't be read; that's fine
      (function walk(list) { [].forEach.call(list || [], function (r) { if (r.style) fn(r); if (r.cssRules) walk(r.cssRules); }); })(rules);
    });
  }
  function apply(id) {
    var s = SETS[id]; if (!s) return;
    if (s.url && !loaded[id]) { var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?' + s.url + '&display=swap'; document.head.appendChild(l); loaded[id] = 1; }
    var swap = function (v) { return id === 'field' ? v : v.replace(/['"]?Barlow Condensed['"]?/g, "'" + s.disp + "', 'Barlow Condensed'").replace(/['"]?DM Sans['"]?/g, "'" + s.body + "', 'DM Sans'"); };
    eachRule(function (r) {
      var o = orig.get(r);
      if (!o) {                                   // first visit: remember every font value that names the house faces (font-family and --custom properties)
        o = {}; var st = r.style;
        if (/Barlow Condensed|DM Sans/.test(st.fontFamily || '')) o.ff = st.fontFamily;
        for (var i = 0; i < st.length; i++) { var n = st[i]; if (n.slice(0, 2) === '--') { var v = st.getPropertyValue(n); if (/Barlow Condensed|DM Sans/.test(v)) (o.vars = o.vars || {})[n] = v; } }
        orig.set(r, o);
      }
      if (o.ff) r.style.fontFamily = swap(o.ff);
      if (o.vars) for (var k in o.vars) r.style.setProperty(k, swap(o.vars[k]));
    });
    document.documentElement.dataset.type = id; cur = id;
  }
  function picker() {
    var p = document.createElement('div'); p.id = 'mf-type';
    p.innerHTML = '<style>#mf-type{position:fixed;right:max(12px,env(safe-area-inset-right,0px));bottom:max(12px,env(safe-area-inset-bottom,0px));z-index:120;width:290px;max-width:calc(100vw - 24px);background:#0d1511;color:#edf1e6;border:1px solid #2c4236;border-radius:4px;box-shadow:0 12px 40px #000b;font:13px/1.45 system-ui,sans-serif}' +
      '#mf-type header{display:flex;justify-content:space-between;align-items:center;padding:10px 12px;border-bottom:1px solid #22332a;font-weight:700}#mf-type header button{background:none;border:0;color:#93a497;cursor:pointer;font:inherit}' +
      '#mf-type ul{list-style:none;margin:0;padding:6px}#mf-type li button{display:flex;justify-content:space-between;align-items:baseline;width:100%;padding:9px 10px;background:none;border:1px solid transparent;color:inherit;cursor:pointer;text-align:left;border-radius:3px}' +
      '#mf-type li button[aria-pressed=true]{border-color:#b9f55c;background:rgba(185,245,92,.07)}#mf-type b{font-size:21px;text-transform:uppercase;letter-spacing:.01em}#mf-type small{color:#93a497}' +
      '#mf-type footer{padding:10px 12px;border-top:1px solid #22332a;color:#93a497}#mf-type code{color:#d9f7b0;font-size:12px}</style>' +
      '<header>Typeface<button type="button" data-x>Hide</button></header><ul>' +
      Object.keys(SETS).map(function (k) { var s = SETS[k]; return '<li><button type="button" data-t="' + k + '"><b style="font-family:\'' + s.disp + '\',sans-serif;font-weight:800">' + s.name + '</b><small style="font-family:\'' + s.body + '\',sans-serif">' + s.body + '</small></button></li>'; }).join('') +
      '</ul><footer id="mf-type-f"></footer>';
    document.body.appendChild(p);
    // preload every set so the names show in their own faces
    Object.keys(SETS).forEach(function (k) { if (SETS[k].url && !loaded[k]) { var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?' + SETS[k].url + '&display=swap'; document.head.appendChild(l); loaded[k] = 1; } });
    function foot() {
      [].forEach.call(p.querySelectorAll('[data-t]'), function (b) { b.setAttribute('aria-pressed', String(b.dataset.t === cur)); });
      p.querySelector('#mf-type-f').innerHTML = cur === site ? 'This is the site default.' : 'Only you see this. To make it the site default, set <code>window.MF_TYPE = \'' + cur + '\';</code> in public/config.js.';
    }
    p.addEventListener('click', function (e) {
      var t = e.target.closest('[data-t]'); if (t) { apply(t.dataset.t); put('mf_type', t.dataset.t === site ? null : t.dataset.t); foot(); }
      if (e.target.closest('[data-x]')) { put('mf_type_picker', null); p.remove(); }
    });
    foot();
  }
  function go() { if (cur !== 'field') apply(cur); if (get('mf_type_picker') === '1') picker(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();

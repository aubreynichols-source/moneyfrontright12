// Quiet motion layer: sections ease in once, cards catch a soft light under the pointer, buttons respond, header settles on scroll.
// Everything is skipped for visitors who ask for reduced motion, and nothing is hidden if this script fails.
(function () {
  if (window.__mfFx) return; window.__mfFx = 1;
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var css = document.createElement('style');
  css.textContent =
    '.fx-in{opacity:0;transform:translateY(14px)}' +
    '.fx-in.fx-on{opacity:1;transform:none;transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1);transition-delay:var(--fxd,0ms)}' +
    '.fx-lit{position:relative;overflow:hidden}' +
    '.fx-lit::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .3s;background:radial-gradient(260px circle at var(--mx,50%) var(--my,50%),rgba(185,245,92,.10),transparent 70%)}' +
    '.fx-lit:hover::after{opacity:1}' +
    '.btn,button{transition:transform .15s ease,background-color .2s,border-color .2s,color .2s,box-shadow .2s}' +
    '.btn:hover{transform:translateY(-1px)}.btn:active{transform:translateY(0) scale(.985)}' +
    'a:focus-visible,button:focus-visible{outline:2px solid #b9f55c;outline-offset:3px}' +
    'header.fx-stuck,.nav.fx-stuck{box-shadow:0 1px 0 rgba(255,255,255,.06),0 8px 24px rgba(0,0,0,.25)}' +
    '@media (prefers-reduced-motion:reduce){.fx-in{opacity:1;transform:none}.btn,button{transition:none}}';
  document.head.appendChild(css);

  function ready() {
    var vh = innerHeight;
    if (!calm && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('fx-on'); io.unobserve(e.target); } });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
      [].forEach.call(document.querySelectorAll('main section, body > section, .sec'), function (el) {
        if (el.getBoundingClientRect().top < vh * 0.9) return; // already on screen: leave it alone
        el.classList.add('fx-in'); io.observe(el);
      });
      // children of a grid arrive one after another
      [].forEach.call(document.querySelectorAll('.fx-in .card, .fx-in .cr, .fx-in .tk'), function (c, i) { c.style.setProperty('--fxd', (i % 4) * 70 + 'ms'); });
    }
    if (!calm && matchMedia('(hover:hover)').matches) {
      [].forEach.call(document.querySelectorAll('.card, .cr, .tk, .row'), function (c) {
        c.classList.add('fx-lit');
        c.addEventListener('pointermove', function (e) { var r = c.getBoundingClientRect(); c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px'); });
      });
    }
    var hd = document.querySelector('header, .nav');
    if (hd) { var f = function () { hd.classList.toggle('fx-stuck', scrollY > 8); }; addEventListener('scroll', f, { passive: true }); f(); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
})();

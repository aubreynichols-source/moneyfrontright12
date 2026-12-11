from shell import page
SK = open('/tmp/claude-0/pages/skins.js').read()

css = r"""
.hero{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:0;padding:0;overflow:hidden;margin-bottom:26px}
.hero canvas{width:100%;height:100%;min-height:300px;display:block;background:#173f6b}
.hero .side{padding:22px;display:flex;flex-direction:column;gap:12px}
.slot{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:9px 12px;border:1px solid var(--bd);border-radius:10px;background:var(--bg2);font-size:14px}
.slot span{color:var(--mut);font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:700}
.slot b{font-weight:700}
.cols{display:flex;gap:8px;flex-wrap:wrap}
.cols button{width:30px;height:30px;border-radius:50%;border:2px solid transparent;cursor:pointer}
.cols button.on{border-color:#fff;box-shadow:0 0 0 2px var(--bg)}
.tabs{margin-bottom:18px}
.items{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.it{padding:0;overflow:hidden;display:flex;flex-direction:column;transition:border-color .15s,transform .15s}
.it:hover{transform:translateY(-2px);border-color:rgba(185,245,92,.35)}
.it.eq{border-color:var(--lime);box-shadow:0 0 0 1px var(--lime)}
.it canvas{width:100%;aspect-ratio:5/3;display:block;background:#173f6b}
.it .ii{padding:12px 14px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.it h3{margin:0;font:800 20px/1 var(--display);text-transform:uppercase}
.tier{font:700 10.5px var(--body);letter-spacing:.12em;text-transform:uppercase}
.it p{margin:0;color:var(--mut);font-size:13px;flex:1}
.it .row{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:6px}
.price{font:700 14px var(--mono)}
.price.free{color:var(--lime)}
.it .btn{padding:7px 14px;font-size:13px}
.it.eq .btn{background:var(--lime);color:var(--ink);border-color:var(--lime)}


/* ---- Quartermaster counter (shop) ---- */
.board{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:18px}
.tk{position:relative;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);background:var(--card);border:1px solid var(--bd);border-left:0}
.tk::before{content:'';position:absolute;left:0;top:0;bottom:0;width:6px;background:repeating-linear-gradient(180deg,var(--gold) 0 10px,transparent 10px 16px)}
.tk canvas{width:100%;height:100%;min-height:170px;display:block;background:#173f6b;object-fit:cover}
.tk .tb{padding:16px 18px 16px 20px;display:flex;flex-direction:column;gap:6px;border-left:2px dashed var(--bd);position:relative}
.tk .tb::before,.tk .tb::after{content:'';position:absolute;left:-9px;width:16px;height:16px;border-radius:50%;background:var(--bg)}
.tk .tb::before{top:-8px}.tk .tb::after{bottom:-8px}
.tk h3{margin:2px 0 0;font:800 26px/1 var(--display);text-transform:uppercase}
.tk p{margin:0;color:var(--mut);font-size:13px;flex:1}
.stamp{position:absolute;right:14px;top:12px;transform:rotate(-9deg);font:800 15px var(--display);letter-spacing:.08em;color:var(--gold);border:2px solid var(--gold);padding:1px 8px;opacity:.9}
.tk .fin{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:8px}
.crates{display:grid;gap:14px}
.cr{display:grid;grid-template-columns:minmax(0,230px) minmax(0,1fr) auto;gap:20px;align-items:center;padding:14px 18px;background:linear-gradient(90deg,rgba(185,245,92,.05),transparent 40%),var(--card);border:1px solid var(--bd);position:relative}
.cr::after{content:attr(data-save);position:absolute;right:0;top:0;font:800 11px var(--mono);letter-spacing:.08em;background:var(--lime);color:var(--ink);padding:3px 9px}
.cr h3{margin:0;font:800 26px/1 var(--display);text-transform:uppercase}.cr p{margin:3px 0 0;color:var(--mut);font-size:13px}
.minis{display:flex;gap:6px;flex-wrap:wrap}
.minis div{position:relative;width:84px}.minis canvas{width:84px;height:50px;display:block;border:1px solid var(--bd);background:#173f6b}
.minis div.own canvas{opacity:.4}.minis div.own::after{content:'OWNED';position:absolute;inset:auto 0 3px;text-align:center;font:700 9px var(--mono);color:#fff}
.cr .buy2{display:flex;flex-direction:column;align-items:flex-end;gap:6px;min-width:130px}
.counter{display:grid;grid-template-columns:150px minmax(0,1fr) minmax(0,360px);gap:0;border:1px solid var(--bd);background:var(--card);align-items:start}
.rail{display:flex;flex-direction:column;border-right:1px solid var(--bd);align-self:stretch;background:var(--bg2)}
.rail button{display:flex;justify-content:space-between;align-items:baseline;gap:8px;text-align:left;padding:13px 14px;background:none;border:0;border-bottom:1px solid var(--bd);color:var(--mut);font:700 13px var(--body);letter-spacing:.1em;text-transform:uppercase;cursor:pointer}
.rail button small{font:600 11px var(--mono);letter-spacing:0;color:var(--mut)}
.rail button:hover{color:var(--fg)}.rail button.on{color:var(--ink);background:var(--lime)}.rail button.on small{color:var(--ink)}
.rows{display:flex;flex-direction:column;max-height:640px;overflow-y:auto;min-width:0}
.r2{display:grid;grid-template-columns:96px minmax(0,1fr) auto;gap:14px;align-items:center;padding:10px 14px;border-bottom:1px solid var(--bd);cursor:pointer}
.r2:hover,.r2.sel{background:rgba(185,245,92,.07)}.r2.sel{box-shadow:inset 3px 0 var(--lime)}
.r2 canvas{width:96px;height:58px;display:block;background:#173f6b}
.r2 h3{margin:0;font:800 19px/1.05 var(--display);text-transform:uppercase}
.r2 .tier{display:block;margin-bottom:2px}
.r2 .pr{display:flex;flex-direction:column;align-items:flex-end;gap:5px}
.r2 .btn{padding:6px 12px;font-size:12.5px}.r2.eq h3::after{content:' · worn';font:600 11px var(--mono);color:var(--lime);text-transform:none}
.stage{position:sticky;top:76px;padding:16px;border-left:1px solid var(--bd);display:flex;flex-direction:column;gap:8px;align-self:stretch}
.stage canvas{width:100%;aspect-ratio:5/3;display:block;background:#173f6b;border:1px solid var(--bd)}
.stage h3{margin:4px 0 0;font:800 30px/1 var(--display);text-transform:uppercase}.stage p{margin:0;color:var(--mut);font-size:13.5px}
.stage .ln{display:flex;justify-content:space-between;font:600 13px var(--mono);border-top:1px dashed var(--bd);padding-top:8px}
.stage .btn{width:100%;justify-content:center;padding:11px}
@media(max-width:980px){.counter{grid-template-columns:minmax(0,1fr)}.rail{flex-direction:row;overflow-x:auto;border-right:0;border-bottom:1px solid var(--bd)}.rail button{flex:none;border-bottom:0;border-right:1px solid var(--bd)}.stage{position:static;border-left:0;border-top:1px solid var(--bd);order:-1}.rows{max-height:none}.cr{grid-template-columns:minmax(0,1fr)}.cr .buy2{align-items:flex-start}}
@media(max-width:560px){.tk{grid-template-columns:minmax(0,1fr)}.tk .tb{border-left:0;border-top:2px dashed var(--bd)}.tk .tb::before,.tk .tb::after{display:none}.r2{grid-template-columns:72px minmax(0,1fr) auto;gap:10px}.r2 canvas{width:72px;height:44px}}

.cols button{position:relative;box-shadow:inset 0 0 0 1px rgba(255,255,255,.18)}.cols button.lock{opacity:.75}.cols button.lock::after{content:'';position:absolute;right:-5px;bottom:-5px;width:15px;height:15px;border-radius:50%;border:1.5px solid var(--card);background:#2a3530 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23fff'%3E%3Cpath d='M7 10V7a5 5 0 0 1 10 0v3h1a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1zm2 0h6V7a3 3 0 0 0-6 0z'/%3E%3C/svg%3E") center/9px no-repeat}
.wallet{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.wb{display:flex;flex-direction:column;align-items:flex-end;padding:8px 14px;border:1px solid var(--bd);border-radius:12px;background:var(--bg2)}
.wb small{font:700 10px var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}.wb b{font:800 22px/1.1 var(--display);font-variant-numeric:tabular-nums}
.sec{margin:34px 0 14px;display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex-wrap:wrap}.sec h2{margin:0}
.cd{font:600 13px var(--mono);color:var(--gold)}
.feat{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.off{font:800 11px var(--body);letter-spacing:.06em;background:var(--gold);color:var(--ink);padding:2px 7px;border-radius:5px}
.was{color:var(--mut);text-decoration:line-through;font:600 12px var(--mono);margin-right:6px}
.bund{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}
.bd{display:flex;flex-direction:column;gap:10px}.bd h3{margin:0;font:800 22px/1 var(--display);text-transform:uppercase}.bd p{margin:0;color:var(--mut);font-size:13px}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chip{font:600 12px var(--body);padding:4px 9px;border-radius:14px;border:1px solid var(--bd);background:var(--bg2)}.chip.own{color:var(--lime);border-color:rgba(185,245,92,.4)}
.bd .row{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:auto}
.pass{padding:18px}
.ph{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center;margin-bottom:14px}
.xpbar{height:8px;border-radius:5px;background:var(--bg2);overflow:hidden;border:1px solid var(--bd);margin-top:8px;width:min(420px,70vw)}.xpbar i{display:block;height:100%;background:linear-gradient(90deg,var(--lime),#e3ff9a)}
.track{display:grid;grid-auto-flow:column;grid-auto-columns:96px;gap:6px;overflow-x:auto;padding-bottom:8px;scrollbar-width:thin}
.tc{display:grid;grid-template-rows:20px 96px 96px;gap:6px;align-content:start}
.tn{height:20px;line-height:20px;text-align:center;font:700 12px var(--mono);color:var(--mut)}.tc.got .tn{color:var(--lime)}.tc.cur .tn{color:var(--fg);background:rgba(185,245,92,.15);border-radius:6px}
.rw{height:96px;border:1px solid var(--bd);border-radius:10px;background:var(--bg2);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:6px 4px;text-align:center;font-size:11px;line-height:1.2;color:var(--mut)}
.rw.empty{background:transparent;border-style:dashed;opacity:.35}.rw.prem{background:linear-gradient(180deg,rgba(255,211,77,.08),var(--bg2))}.rw.on{color:var(--fg);border-color:rgba(185,245,92,.45)}.rw.prem.on{border-color:rgba(255,211,77,.55)}
.rw canvas{width:58px;height:34px;border-radius:6px;display:block}.rw.lock canvas{filter:grayscale(.5) brightness(.85)}.rw.lock{opacity:.8}
.trk{display:flex;flex-direction:column;justify-content:space-around;font:700 10.5px var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);padding-right:4px}
.passwrap{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px}
.trkcol{display:grid;grid-template-rows:20px 96px 96px;gap:6px;align-content:start}.trkcol span{height:96px;display:flex;align-items:center;font:700 10.5px var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
dialog{border:1px solid var(--bd);border-radius:16px;background:var(--card);color:var(--fg);padding:0;width:min(420px,calc(100vw - 32px))}
dialog::backdrop{background:rgba(0,0,0,.6);backdrop-filter:blur(3px)}
.dlg{padding:20px;display:flex;flex-direction:column;gap:12px}.dlg canvas{width:100%;aspect-ratio:5/3;border-radius:10px;display:block;background:#173f6b}
.dlg h3{margin:0;font:800 26px/1 var(--display);text-transform:uppercase}
.ln{display:flex;justify-content:space-between;font-size:14px}.ln b{font-family:var(--mono)}
.dlg .acts{display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap}
.it .btn.buy{border-color:rgba(255,211,77,.5)}.it .btn.buy:hover{background:rgba(255,211,77,.08);border-color:var(--gold)}
@media(max-width:860px){.hero{grid-template-columns:minmax(0,1fr)}}
.wb.cr b{color:var(--lime)}
.ops{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,2fr);gap:0;padding:0;overflow:hidden;margin-bottom:26px}
.ops .till{padding:22px;background:linear-gradient(160deg,#16261b,#0d1511);border-right:1px solid var(--bd);display:flex;flex-direction:column;gap:10px}
.ops .till .big{font:800 46px/1 var(--display);color:var(--lime);font-variant-numeric:tabular-nums}
.ops .till .big small{font:600 14px var(--body);color:var(--mut);margin-left:6px}
.fill{height:10px;border-radius:6px;background:var(--bg2);border:1px solid var(--bd);overflow:hidden}.fill i{display:block;height:100%;background:var(--lime);width:0;transition:width .4s}
.fill.full i{background:var(--gold)}
.ops .rooms{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0}
.room{display:flex;flex-direction:column;border-right:1px solid var(--bd);min-width:0}.room:last-child{border-right:0}
.room h3{margin:0;font:800 22px var(--display);display:flex;justify-content:space-between;align-items:baseline;gap:8px}.room h3 span{font:700 12px var(--body);color:var(--mut);letter-spacing:.06em}
.room p{margin:0;color:var(--mut);font-size:13px;line-height:1.45;flex:1}
.room .now{font:700 15px var(--body);color:var(--fg)}.room .next{font-size:12px;color:var(--lime)}
.room .btn{width:100%;padding:9px 10px;font-size:13px}
.pips{display:flex;gap:3px}.pips i{flex:1;height:5px;border-radius:3px;background:var(--bd)}.pips i.on{background:var(--lime)}
.room{padding:0}.room .rb{padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.room svg.rs{display:block;width:100%;height:auto;background:#0b120e;border-bottom:1px solid var(--bd)}
.press{animation:press 1.6s ease-in-out infinite}@keyframes press{0%,100%{transform:translateY(0)}45%{transform:translateY(9px)}55%{transform:translateY(9px)}}
.belt{stroke-dasharray:6 8;animation:belt 1.2s linear infinite}@keyframes belt{to{stroke-dashoffset:-14}}
.coinr{animation:coinr 3.2s linear infinite}@keyframes coinr{from{transform:translateX(0)}to{transform:translateX(150px)}}
.ring{transform-origin:center;transform-box:fill-box;animation:ring 2.4s ease-out infinite;opacity:0}@keyframes ring{0%{transform:scale(.3);opacity:.9}100%{transform:scale(1.25);opacity:0}}
.blink{animation:blink 1.4s steps(2) infinite}@keyframes blink{50%{opacity:.25}}
.spin{transform-origin:center;transform-box:fill-box;animation:spin 8s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.ops .till{position:relative;overflow:hidden}.ops .till::after{content:'';position:absolute;right:-60px;top:-60px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle,rgba(185,245,92,.16),transparent 65%);pointer-events:none}
@media(prefers-reduced-motion:reduce){.press,.belt,.coinr,.ring,.blink,.spin{animation:none}.ring{opacity:.5}}
.den{padding:0;overflow:hidden;margin-bottom:26px;position:relative}
.den .hud{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:22px;align-items:center;padding:16px 22px;border-bottom:1px solid var(--bd);background:linear-gradient(90deg,#17281c,#0e1612)}
.den .hv small{display:block;font:700 10px var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}
.den .hv b{font:800 34px/1 var(--display);color:var(--lime);font-variant-numeric:tabular-nums}.den .hv em{font:600 13px var(--body);color:var(--mut);font-style:normal}
.den .hv .fill{width:220px;max-width:40vw;margin-top:6px}
.den #fstat{margin:0;font-size:14px}
.den .scroll{overflow-x:auto}.scene{position:relative;min-width:860px}
.scene svg{display:block;width:100%;height:auto}
.hot{cursor:pointer}.hot .halo{fill:rgba(185,245,92,0);stroke:#b9f55c;stroke-width:3;stroke-dasharray:10 8;opacity:0;transition:opacity .15s,fill .15s}
.hot:hover .halo,.hot.on .halo{opacity:.9;fill:rgba(185,245,92,.05)}
.tag{z-index:4;position:absolute;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:1px;padding:7px 12px;border-radius:9px;border:1px solid rgba(255,255,255,.2);background:rgba(7,17,13,.88);color:#fff;cursor:pointer;white-space:nowrap}
.tag b{font:800 16px/1 var(--display);letter-spacing:.06em;text-transform:uppercase}.tag span{font:600 12px var(--body);color:var(--lime)}
.tag:hover,.tag.on{border-color:var(--lime);background:#17281c}.tag:focus-visible{outline:2px solid var(--lime);outline-offset:2px}
.pop{position:absolute;z-index:5;top:206px;width:330px;max-width:calc(100% - 24px);background:#0f1813;border:1px solid var(--lime);border-radius:14px;padding:20px;box-shadow:0 18px 50px rgba(0,0,0,.6);display:flex;flex-direction:column;gap:10px}
.pop[data-at=mint],.pop[data-at=vault]{right:16px}.pop[data-at=relay],.pop[data-at=bench]{left:16px}
.pop h3{margin:0;font:800 26px var(--display);text-transform:uppercase;display:flex;justify-content:space-between;align-items:baseline;gap:8px}.pop h3 span{font:700 12px var(--body);color:var(--mut);letter-spacing:.06em}
.pop p{margin:0;color:#b3c2b7;font-size:14px;line-height:1.45}.pop .now{font:700 17px var(--body)}.pop .next{font-size:13px;color:var(--lime)}
.pop .btn{width:100%}.pop .x{position:absolute;top:8px;right:10px;background:none;border:0;color:var(--mut);font-size:22px;cursor:pointer;line-height:1;padding:4px}
.pop .sl{display:flex;justify-content:space-between;gap:10px;font-size:14px;padding:6px 0;border-bottom:1px solid var(--bd)}.pop .sl span{color:var(--mut)}
.den .hint{margin:0;padding:10px 22px;border-top:1px solid var(--bd);color:var(--mut);font-size:13px}
.led{animation:blink 1.1s steps(2) infinite}.fan{transform-origin:center;transform-box:fill-box;animation:spin 1.4s linear infinite}
@media(max-width:760px){.den .hud{grid-template-columns:minmax(0,1fr) auto}.den #fstat{grid-column:1/-1;grid-row:2}.pop,.pop[data-at]{position:static;transform:none;width:auto;max-width:none;margin:12px;left:auto;right:auto}}
@media(prefers-reduced-motion:reduce){.led,.fan{animation:none}}
.steam .wb:not(.cr),.steam #topup,.steam .sample,.steam #ddep,.steam #dtop,.steam #dok{display:none!important}
.alt{display:block;font-size:12px;color:var(--lime);font-weight:600}
@media(max-width:980px){.ops{grid-template-columns:minmax(0,1fr)}.ops .till{border-right:0;border-bottom:1px solid var(--bd)}}
@media(max-width:620px){.ops .rooms{grid-template-columns:minmax(0,1fr)}.room{border-right:0;border-bottom:1px solid var(--bd)}.room:last-child{border-bottom:0}}
"""

body = r"""
<div class="head"><div><p class="eyebrow">The Hideout</p><h1>Gear up your <em>nation</em></h1><p class="lede">Territory skins, borders, missile designs, explosions, fleets and drones. Cosmetic only: nothing here changes how strong you are.</p></div>
<div class="wallet"><div class="wb cr"><small>Credits · earned</small><b id="crb">0</b></div><div class="wb"><small>SOL · premium</small><b id="bal">0.00 SOL</b></div><button class="btn" type="button" id="topup">Add 1 test SOL</button><a class="btn pri" href="/game">Play with this loadout</a></div></div>
<div class="sample">Prototype: Credits, rooms and purchases are kept on this device and the SOL shown is a test balance, so nothing real is charged. At launch all of it moves to your account on the server.</div>
<div class="sec" style="margin-top:8px"><h2>Your hideout</h2><span class="mut" style="font-size:13px">It earns Credits while you are away. Credits buy cosmetics. They can't be bought or cashed out.</span></div>
<section class="card den" aria-label="Your hideout">
 <div class="hud"><div class="hv"><small>In the vault</small><b><span id="fpend">0</span> <em id="fcap"></em></b><div class="fill" id="ffill"><i></i></div></div><p class="mut" id="fstat"></p><button class="btn pri" type="button" id="fcollect">Collect</button></div>
 <div class="scroll"><div class="scene" id="scene3">
 <svg viewBox="0 0 1200 520" aria-hidden="true">
  <defs><linearGradient id="wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1410"/><stop offset="1" stop-color="#121d17"/></linearGradient><radialGradient id="gl"><stop offset="0" stop-color="#ffd34d" stop-opacity=".95"/><stop offset="1" stop-color="#ffd34d" stop-opacity="0"/></radialGradient><radialGradient id="lg"><stop offset="0" stop-color="#b9f55c" stop-opacity=".2"/><stop offset="1" stop-color="#b9f55c" stop-opacity="0"/></radialGradient></defs>
  <rect width="1200" height="520" fill="url(#wl)"/>
  <g stroke="#17241d" stroke-width="2"><path d="M0 110h1200M0 210h1200M0 310h1200M150 0v400M410 0v400M790 0v400M1010 0v400"/></g>
  <path d="M0 400h1200v120H0z" fill="#101a15"/><g stroke="#1c2b23" stroke-width="2"><path d="M0 400h1200M0 440h1200M0 490h1200M600 400v120M300 400l-120 120M900 400l120 120M100 400L-80 520M1100 400l180 120"/></g>
  <g fill="none" stroke="#24362c" stroke-width="10" stroke-linecap="round"><path d="M0 34h1200"/><path d="M0 58h430M770 58h430"/></g><g fill="#2c4135"><rect x="196" y="24" width="12" height="44"/><rect x="592" y="24" width="12" height="20"/><rect x="976" y="24" width="12" height="44"/></g>
  <g><path d="M214 68v26M600 44v50M986 68v26" stroke="#2c4135" stroke-width="3"/><path d="M196 94h36l-8 14h-20zM582 94h36l-8 14h-20zM968 94h36l-8 14h-20z" fill="#b9f55c"/><ellipse cx="214" cy="250" rx="190" ry="170" fill="url(#lg)"/><ellipse cx="600" cy="250" rx="210" ry="170" fill="url(#lg)"/><ellipse cx="986" cy="250" rx="190" ry="170" fill="url(#lg)"/></g>

  <defs><pattern id="hz" width="24" height="24" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="24" height="24" fill="#0a110d"/><rect width="12" height="24" fill="#ffd34d"/></pattern></defs>
  <rect x="462" y="404" width="276" height="14" fill="url(#hz)" opacity=".85"/>
  <g font-family="Barlow Condensed,system-ui,sans-serif" font-weight="900" fill="#1a2921" letter-spacing=".12em"><text x="60" y="126" font-size="38">BAY 01 · MINING</text><text x="1014" y="104" font-size="26">WORKSHOP</text></g>
  <g><rect x="392" y="170" width="52" height="150" rx="5" fill="#0a110d" stroke="#2c4135" stroke-width="3"/><g fill="#b9f55c"><rect class="led" x="400" y="286" width="7" height="24" style="animation-delay:-.2s"/><rect class="led" x="411" y="262" width="7" height="48" style="animation-delay:-.6s"/><rect x="422" y="240" width="7" height="70"/><rect class="led" x="433" y="222" width="7" height="88" style="animation-delay:-.9s"/></g><path d="M398 196h40M398 208h28" stroke="#3a5244" stroke-width="3" stroke-linecap="round"/><text x="418" y="188" text-anchor="middle" font-family="DM Sans,system-ui,sans-serif" font-size="10" font-weight="700" fill="#9fb0a4">HASH</text></g>
  <g fill="none" stroke="#24362c" stroke-width="4" stroke-linecap="round"><path d="M102 160V62M176 160V62M250 160V62M324 160V62"/></g>
  <g><rect x="760" y="150" width="34" height="46" rx="3" fill="#16221b" stroke="#2c4135" stroke-width="2"/><path d="M766 162h22M766 172h22M766 182h14" stroke="#3a5244" stroke-width="2"/><circle class="blink" cx="777" cy="142" r="4" fill="#e6194b"/></g>
  <g class="hot" data-room="mint"><rect class="halo" x="46" y="132" width="330" height="284" rx="16"/>
   <g id="racks"></g>
   <path d="M60 400c40 22 90 26 130 8M200 402c40 20 110 22 160 2" fill="none" stroke="#2c4135" stroke-width="4" stroke-linecap="round"/></g>

  <g class="hot" data-room="vault"><rect class="halo" x="452" y="120" width="340" height="300" rx="16"/>
   <rect x="474" y="138" width="252" height="262" rx="10" fill="#0a110d" stroke="#2c4135" stroke-width="4"/>
   <circle id="vglow" cx="600" cy="268" r="150" fill="url(#gl)" opacity="0"/>
   <circle cx="600" cy="268" r="108" fill="#1b2a22" stroke="#3a5244" stroke-width="6"/><circle cx="600" cy="268" r="86" fill="#14201a" stroke="#32493c" stroke-width="3"/>
   <g fill="#3a5244"><circle cx="600" cy="170" r="6"/><circle cx="600" cy="366" r="6"/><circle cx="502" cy="268" r="6"/><circle cx="698" cy="268" r="6"/><circle cx="531" cy="199" r="6"/><circle cx="669" cy="199" r="6"/><circle cx="531" cy="337" r="6"/><circle cx="669" cy="337" r="6"/></g>
   <g id="vwheel" class="spin"><path d="M600 208v120M540 268h120M558 226l84 84M642 226l-84 84" stroke="#b9f55c" stroke-width="7" stroke-linecap="round"/><circle cx="600" cy="268" r="60" fill="none" stroke="#b9f55c" stroke-width="5"/></g><circle id="vhub" cx="600" cy="268" r="14" fill="#b9f55c"/>
   <rect x="716" y="232" width="18" height="72" rx="4" fill="#24362c" stroke="#3a5244" stroke-width="2"/>
   <g id="crates"></g></g>

  <g class="hot" data-room="relay"><rect class="halo" x="806" y="80" width="176" height="336" rx="16"/>
   <path d="M894 330V104" stroke="#3a5244" stroke-width="6"/><path d="M880 300h28M882 250h24M884 200h20M886 150h16" stroke="#3a5244" stroke-width="3"/><circle class="blink" cx="894" cy="98" r="7" fill="#b9f55c"/><g id="rings"></g>
   <rect x="820" y="330" width="150" height="12" rx="3" fill="#2c4135"/><path d="M830 342v58M960 342v58" stroke="#2c4135" stroke-width="8"/>
   <rect x="832" y="276" width="96" height="54" rx="6" fill="#1b2a22" stroke="#3a5244" stroke-width="3"/><rect x="840" y="284" width="52" height="22" rx="3" fill="#0a110d"/><path class="belt" d="M844 295h44" stroke="#b9f55c" stroke-width="3"/><circle cx="906" cy="290" r="6" fill="#0a110d" stroke="#3a5244" stroke-width="2"/><circle cx="906" cy="312" r="6" fill="#0a110d" stroke="#3a5244" stroke-width="2"/><circle class="blink" cx="846" cy="318" r="3" fill="#ffd34d"/><circle cx="858" cy="318" r="3" fill="#b9f55c"/>
   <path d="M938 330v-26h20v26" fill="#1b2a22" stroke="#3a5244" stroke-width="3"/></g>

  <g class="hot" data-room="bench"><rect class="halo" x="1004" y="120" width="184" height="296" rx="16"/>
   <rect x="1020" y="138" width="152" height="120" rx="6" fill="#16221b" stroke="#2c4135" stroke-width="3"/><g fill="#22332a"><circle cx="1040" cy="158" r="2"/><circle cx="1070" cy="158" r="2"/><circle cx="1100" cy="158" r="2"/><circle cx="1130" cy="158" r="2"/><circle cx="1160" cy="158" r="2"/><circle cx="1040" cy="238" r="2"/><circle cx="1070" cy="238" r="2"/><circle cx="1100" cy="238" r="2"/><circle cx="1130" cy="238" r="2"/><circle cx="1160" cy="238" r="2"/></g>
   <path d="M1044 176v50M1036 176h16" stroke="#9fb0a4" stroke-width="5" stroke-linecap="round"/><path d="M1078 172l0 54" stroke="#9fb0a4" stroke-width="5" stroke-linecap="round"/><rect x="1068" y="168" width="20" height="14" rx="2" fill="#9fb0a4"/><path d="M1112 176c10 0 10 14 0 14v36" fill="none" stroke="#9fb0a4" stroke-width="5" stroke-linecap="round"/>
   <path d="M1142 170v58" stroke="#3a5244" stroke-width="4"/><path id="flag" d="M1144 172h24l-6 9 6 9h-24z" fill="#00a2ff"/>
   <g stroke="#07110d" stroke-width="1.5"><path d="M1024 262v-4M1052 262v-4M1080 262v-4M1108 262v-4" stroke="#3a5244" stroke-width="2"/><rect x="1014" y="262" width="20" height="16" fill="#00a2ff"/><rect x="1042" y="262" width="20" height="16" fill="#f58231"/><rect x="1070" y="262" width="20" height="16" fill="#911eb4"/><rect x="1098" y="262" width="20" height="16" fill="#b9f55c"/></g><rect x="1012" y="318" width="168" height="14" rx="3" fill="#3a5244"/><path d="M1024 332v68M1168 332v68M1024 372h144" stroke="#2c4135" stroke-width="8"/>
   <g stroke="#07110d" stroke-width="2"><rect x="1030" y="290" width="26" height="28" rx="3" fill="#e6194b"/><rect x="1062" y="284" width="26" height="34" rx="3" fill="#ffd34d"/><rect x="1094" y="290" width="26" height="28" rx="3" fill="#46e0e0"/></g><path d="M1130 318l30-16 6 6-28 12z" fill="#9fb0a4"/></g>
 </svg>
 <button class="tag" type="button" data-room="mint" style="left:17.5%;top:19%"><b>Miners</b><span id="tg-mint"></span></button>
 <button class="tag" type="button" data-room="vault" style="left:50%;top:15%"><b>Vault</b><span id="tg-vault"></span></button>
 <button class="tag" type="button" data-room="relay" style="left:74.5%;top:8%"><b>Relay</b><span id="tg-relay"></span></button>
 <button class="tag" type="button" data-room="bench" style="left:91.3%;top:15%"><b>Workbench</b><span>Loadout</span></button>
 </div></div>
 <div class="pop" id="pop" hidden></div>
 <p class="hint" id="denHint">Click the miners, the vault door, the radio or the workbench.</p>
</section>
<section class="card hero" aria-label="Your loadout">
 <canvas id="scene" width="640" height="380" aria-label="Animated preview of your equipped loadout"></canvas>
 <div class="side"><p class="lbl" style="margin:0">Your loadout</p><div id="slots" class="grid" style="gap:8px"></div>
  <p class="lbl" style="margin:6px 0 0">Nation colour</p><div class="cols" id="cols" role="group" aria-label="Nation colour"></div></div>
</section>
<div class="sec"><div><p class="eyebrow" style="margin:0 0 6px">Season 1</p><h2>Frontline pass</h2></div><span class="mut" style="font-size:13px">Earn XP by playing matches. Every tier unlocks on its own.</span></div>
<section class="card pass" aria-label="Season pass"><div class="ph"><div><b id="lvl" style="font:800 26px var(--display)">Tier 0</b> <span class="mut" id="xpt"></span><div class="xpbar"><i id="xpf"></i></div></div><div id="passbtn"></div></div>
 <div class="passwrap"><div class="trkcol"><span style="height:20px"></span><span>Free</span><span style="color:var(--gold)">Premium</span></div><div class="track" id="track"></div></div></section>
<div id="retain"></div><script src="/retain.js" defer></script>
<div class="sec"><div><p class="eyebrow" style="margin:0 0 6px">Requisition board</p><h2>This week</h2></div><span class="cd" id="cd"></span></div>
<div class="board" id="feat"></div>
<div class="sec"><div><p class="eyebrow" style="margin:0 0 6px">Supply crates</p><h2>Bundles</h2></div><span class="mut" style="font-size:13px">You only pay for the pieces you don't own yet.</span></div>
<div class="crates" id="bund"></div>
<div class="sec"><div><p class="eyebrow" style="margin:0 0 6px">The counter</p><h2>All items</h2></div><span class="mut" style="font-size:13px">Pick a shelf, then an item to see it large.</span></div>
<div class="counter"><div class="rail" role="tablist" aria-label="Category" id="tabs"></div><div class="rows" id="items"></div><aside class="stage" id="stage" aria-live="polite"></aside></div>
<p class="mut" id="msg" role="status" style="margin-top:16px;min-height:22px"></p>
<dialog id="dlg" aria-labelledby="dt"><form method="dialog" class="dlg"><canvas id="dcv" width="380" height="228" aria-hidden="true"></canvas><span class="tier" id="dtier"></span><h3 id="dt"></h3><p class="mut" id="dd" style="margin:0;font-size:13px"></p>
 <div class="ln"><span class="mut">Price</span><b id="dp"></b></div><div class="ln"><span class="mut">Balance after</span><b id="da"></b></div><p id="derr" style="margin:0;color:var(--red);font-size:13px"></p>
 <div class="acts"><button class="btn" value="cancel">Cancel</button><a class="btn" href="/hideout" id="ddep" hidden>Deposit SOL</a><button class="btn" type="button" id="dtop" hidden>Add 1 test SOL</button><button class="btn" type="button" id="dcr" hidden></button><button class="btn pri" type="button" id="dok">Buy</button></div></form></dialog>
"""

script = SK + r"""
const BOAT_PATH=['M1.6 14.2h20.8l-3.3 5.8H4.9z','M5.6 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8zM10.5 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8zM15.4 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8z','M7.1 6.8a1.5 1.5 0 1 0 .01 0zM12 6.8a1.5 1.5 0 1 0 .01 0zM16.9 6.8a1.5 1.5 0 1 0 .01 0z'];
let EQ=skinLoad(),cat='territory',color=colorLoad();
const rgb=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
// ---- painters ----
function landBg(c,w,h){const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#7fb24f');g.addColorStop(1,'#6aa043');c.fillStyle=g;c.fillRect(0,0,w,h)}
function blob(c,w,h,terrId,borderId,cell,col,cxp,cyp,rx,ry){
 // tile-based nation blob so patterns look exactly like in game
 const T=Math.max(2,cell),gw=Math.ceil(w/T),gh=Math.ceil(h/T),base=rgb(col),inside=(x,y)=>{const dx=(x*T+T/2-cxp)/rx,dy=(y*T+T/2-cyp)/ry;return dx*dx+dy*dy+.12*Math.sin(x*.7)*Math.cos(y*.6)<1};
 for(let y=0;y<gh;y++)for(let x=0;x<gw;x++){if(!inside(x,y))continue;const edge=!inside(x-1,y)||!inside(x+1,y)||!inside(x,y-1)||!inside(x,y+1);
  const cc=edge?skinBorder(borderId,base):skinCell(terrId,x,y,base,(Math.sin(x*.18)+Math.cos(y*.15))*.25+.5);c.fillStyle='rgba('+cc.map(Math.round).join(',')+','+(edge?.97:.78)+')';c.fillRect(x*T,y*T,T,T)}
}
function boatBadge(c,x,y,r,id){const col=skinHull(id)||color,pt=skinHullPat(id);c.save();c.translate(x,y);c.beginPath();c.arc(0,0,r,0,7);c.fillStyle=col;c.fill();if(pt){c.save();c.clip();c.scale(r/9,r/9);drawHullPat(c,pt,24,18);c.restore();c.beginPath();c.arc(0,0,r,0,7)}c.lineWidth=Math.max(1.8,r*.17);c.strokeStyle='rgba(0,0,0,.5)';c.stroke();c.scale(r*1.25/24,r*1.25/24);c.translate(-12,-12);c.fillStyle=['ivory','hivis','dazzle','flamingo','tan'].includes(id)?'#1c1f22':'#fff';if(pt){c.strokeStyle=col;c.lineWidth=3.2;c.lineJoin='round';for(const d of BOAT_PATH)c.stroke(new Path2D(d))}for(const d of BOAT_PATH)c.fill(new Path2D(d));c.restore()}
function trailArc(c,x0,y0,x1,y1,f,id,t){const arc=Math.min(120,Math.hypot(x1-x0,y1-y0)*.4),pos=q=>[x0+(x1-x0)*q,y0+(y1-y0)*q-Math.sin(Math.PI*q)*arc];c.lineCap='round';
 drawTrail(c,pos,f,id,t,1.25);
 const[mx,my]=pos(f),[qx,qy]=pos(Math.max(0,f-.01));c.save();c.translate(mx,my);c.rotate(Math.atan2(my-qy,mx-qx));c.scale(2,2);drawMissile(c,id,color,7+Math.sin(t*30)*2);c.restore()}
function blastAt(c,x,y,r,a,id){const bc=skinBlast(id),rr=r*(.35+.75*a);c.fillStyle='rgba('+bc[0]+','+bc[1]+','+bc[2]+','+(.6*(1-a))+')';c.beginPath();c.arc(x,y,rr,0,7);c.fill();c.strokeStyle='rgba('+bc[3]+','+bc[4]+','+bc[5]+','+(1-a)+')';c.lineWidth=3;c.stroke();
 if(id==='gold'){c.fillStyle='rgba(255,240,180,'+(1-a)+')';for(let q=0;q<12;q++){const an=q*.53+a*2,d=rr*(.6+.5*((q*7)%5)/5);c.fillRect(x+Math.cos(an)*d-1.5,y+Math.sin(an)*d-1.5,3,3)}}}
function preview(cv,kind,id){const c=cv.getContext('2d'),w=cv.width,h=cv.height;c.clearRect(0,0,w,h);
 if(kind==='territory'||kind==='border'){landBg(c,w,h);blob(c,w,h,kind==='territory'?id:EQ.territory,kind==='border'?id:EQ.border,4,color,w/2,h/2,w*.38,h*.38)}
 else if(kind==='trail'){c.fillStyle='#173f6b';c.fillRect(0,0,w,h);trailArc(c,20,h-20,w-30,h-30,.82,id,1.3)}
 else if(kind==='blast'){landBg(c,w,h);blastAt(c,w/2,h/2,h*.42,.35,id)}
 else if(kind==='drone'){landBg(c,w,h);c.save();c.translate(w*.5,h*.52);c.rotate(-.5);const z=Math.min(w,h)/26;c.scale(z,z);drawDrone(c,color,id,performance.now(),.3);c.restore()}
 else if(kind==='boat'){c.fillStyle='#1f4f86';c.fillRect(0,0,w,h);c.strokeStyle='rgba(255,255,255,.18)';c.setLineDash([4,6]);c.beginPath();c.moveTo(20,h*.7);c.quadraticCurveTo(w*.5,h*.2,w-20,h*.45);c.stroke();c.setLineDash([]);boatBadge(c,w*.5,h*.48,h*.2,id)}
}
// ---- animated loadout scene ----
const scene=$('#scene'),sc=scene.getContext('2d');let t0=performance.now();
function frame(now){const w=scene.width,h=scene.height,t=(now-t0)/1000;
 sc.fillStyle='#1d4f86';sc.fillRect(0,0,w,h);sc.fillStyle='#7fb24f';sc.beginPath();sc.ellipse(w*.34,h*.55,w*.33,h*.42,0,0,7);sc.fill();sc.fillStyle='#d6cc96';sc.beginPath();sc.ellipse(w*.86,h*.28,w*.16,h*.2,0,0,7);sc.fill();sc.fillStyle='#8fb85a';sc.beginPath();sc.ellipse(w*.86,h*.28,w*.14,h*.18,0,0,7);sc.fill();
 const grow=.75+.25*Math.min(1,(t%8)/4);blob(sc,w,h,EQ.territory,EQ.border,5,color,w*.34,h*.55,w*.3*grow,h*.38*grow);
 const f=(t%3)/2.2;if(f<=1)trailArc(sc,w*.36,h*.5,w*.86,h*.28,f,EQ.trail,t);else blastAt(sc,w*.86,h*.28,55,(f-1)/.36,EQ.blast);
 const bp=(t%6)/6,bx=w*.62+Math.sin(bp*Math.PI*2)*30,by=h*.78+Math.cos(bp*Math.PI*2)*10;boatBadge(sc,bx,by,15,EQ.boat);
 requestAnimationFrame(frame)}
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)requestAnimationFrame(frame);else frame(performance.now()+2200);
// ---- UI ----
const SOL=n=>(Math.round(n*1000)/1000).toLocaleString('en',{minimumFractionDigits:2,maximumFractionDigits:3})+' SOL';
const say=t=>{$('#msg').textContent=t};
function refreshBal(){const b=balGet();$('#bal').textContent=SOL(b);const nb=$('.bal');if(nb)nb.textContent=STEAM_ED?crGet().toLocaleString('en')+' Credits':SOL(b);$('#crb').textContent=crGet().toLocaleString()}
const CR=n=>n.toLocaleString()+' Credits';
function dur(h){if(h<=0)return'now';const m=Math.ceil(h*60);return m<60?m+' min':Math.floor(m/60)+'h'+(m%60?' '+m%60+'m':'')}
let openRoom=null;
function sceneDraw(f,fill){
 // miners: one rack per three levels, each a tower of rigs with blinking lights and fans
 const n=Math.min(4,1+Math.floor((f.mint-1)/3));let h='';
 for(let i=0;i<n;i++){const x=70+i*74;h+='<rect x="'+x+'" y="160" width="64" height="240" rx="5" fill="#16221b" stroke="#32493c" stroke-width="3"/>';
  for(let r=0;r<6;r++){const y=170+r*38;h+='<rect x="'+(x+6)+'" y="'+y+'" width="52" height="30" rx="3" fill="#0a110d" stroke="#24362c" stroke-width="2"/><g class="fan" style="animation-duration:'+(1+((i*3+r)%4)*.25)+'s"><circle cx="'+(x+20)+'" cy="'+(y+15)+'" r="9" fill="#1b2a22" stroke="#3a5244" stroke-width="2"/><path d="M'+(x+20)+' '+(y+7)+'v16M'+(x+12)+' '+(y+15)+'h16" stroke="#3a5244" stroke-width="2"/></g><circle class="led" style="animation-delay:'+(-((i*5+r*3)%7)*.17)+'s" cx="'+(x+40)+'" cy="'+(y+10)+'" r="3" fill="#b9f55c"/><circle class="led" style="animation-delay:'+(-((i*2+r*5)%7)*.21)+'s" cx="'+(x+50)+'" cy="'+(y+10)+'" r="3" fill="'+((i+r)%3?'#b9f55c':'#ffd34d')+'"/><path d="M'+(x+36)+' '+(y+21)+'h16" stroke="#24362c" stroke-width="3"/>'}}
 $('#racks').innerHTML=h;
 const st=Math.round(fill*8);let c='';for(let i=0;i<st;i++){const col=i%2,row=Math.floor(i/2);c+='<rect x="'+(738+col*26)+'" y="'+(378-row*22)+'" width="23" height="19" rx="2" fill="#ffd34d" stroke="#8a6a12" stroke-width="2"/>'}$('#crates').innerHTML=c;
 $('#vglow').setAttribute('opacity',(fill*.55).toFixed(2));const full=fill>=1;$('#vwheel').classList.toggle('spin',!full);for(const e of $('#vwheel').children)e.setAttribute('stroke',full?'#ffd34d':'#b9f55c');$('#vhub').setAttribute('fill',full?'#ffd34d':'#b9f55c');
 const rg=Math.min(4,1+Math.floor(f.relay/3));$('#rings').innerHTML=Array.from({length:rg},(_,i)=>'<circle class="ring" cx="894" cy="98" r="'+(30+i*8)+'" fill="none" stroke="#b9f55c" stroke-width="3" style="animation-delay:'+(-i*.6)+'s"/>').join('');
 $('#flag').setAttribute('fill',color);
}
function farmTick(){const f=farmLoad(),n=farmPending(f),cap=farmCap(f),rate=farmRate(f),boost=f.boost>Date.now(),full=n>=cap;
 $('#fpend').textContent=n.toLocaleString();$('#fcap').textContent='of '+cap.toLocaleString()+' Credits';$('#ffill').classList.toggle('full',full);$('#ffill i').style.width=Math.min(100,n/cap*100)+'%';
 $('#fstat').textContent=full?'The vault is full and the miners have stopped. Collect to start them again.':'Mining '+(boost?rate*BOOST.mult:rate)+' Credits an hour'+(boost?' (boosted)':'')+'. Full in '+dur((cap-n)/(boost?rate*BOOST.mult:rate))+'.';
 $('#fcollect').disabled=n<1;$('#fcollect').textContent=n<1?'Nothing to collect yet':'Collect '+CR(n);
 $('#tg-mint').textContent=(boost?rate*BOOST.mult:rate)+' / hour';$('#tg-vault').textContent=n.toLocaleString()+' / '+cap.toLocaleString();$('#tg-relay').textContent='+'+FARM.relay.val[f.relay]+'% per match';
 const st=Math.round(Math.min(1,n/cap)*8);if(st!==farmTick.st){farmTick.st=st;sceneDraw(f,Math.min(1,n/cap))}}
function popHtml(k){const f=farmLoad(),have=crGet();
 if(k==='bench')return'<button class="x" type="button" data-close aria-label="Close">×</button><h3>Workbench<span>LOADOUT</span></h3><p>Everything your nation wears in a match. Pick a slot to change it.</p>'+SKIN_CATS.map(([c,nm])=>{const it=itemOf(c,EQ[c]);return'<div class="sl"><span>'+nm+'</span><b style="color:'+TIER_COL[it.tier]+'">'+it.name+'</b></div>'}).join('')+'<button class="btn pri" type="button" data-shop>Open the shop</button>';
 const m=FARM[k],l=f[k],top=l>=m.max,c=top?0:m.cost(l),boost=f.boost>Date.now();
 let h='<button class="x" type="button" data-close aria-label="Close">×</button><h3>'+m.name+'<span>LEVEL '+l+' / '+m.max+'</span></h3><div class="pips" aria-hidden="true">'+Array.from({length:m.max},(_,i)=>'<i class="'+(i<l?'on':'')+'"></i>').join('')+'</div><p>'+m.what+'</p><div class="now">'+m.unit(l)+'</div><div class="next">'+(top?'Top level':'Next level: '+m.unit(l+1))+'</div>';
 h+=top?'<button class="btn" type="button" disabled>Maxed</button>':'<button class="btn'+(have>=c?' pri':'')+'" type="button" data-up="'+k+'">Upgrade · '+CR(c)+'</button>'+(have<c?'<p style="font-size:12px">You have '+CR(have)+'.</p>':'');
 if(k==='vault'){const n=farmPending(f);h+='<button class="btn" type="button" data-act="collect"'+(n<1?' disabled':'')+'>'+(n<1?'Nothing to collect yet':'Collect '+CR(n))+'</button>'}
 if(k==='mint'&&!STEAM_ED)h+='<button class="btn" type="button" data-act="boost"'+(boost?' disabled':'')+'>'+(boost?'Boost running: '+dur((f.boost-Date.now())/36e5)+' left':'Boost ×'+BOOST.mult+' for '+BOOST.hours+'h · '+BOOST.price+' SOL')+'</button>';
 return h}
function showRoom(k){openRoom=k;const p=$('#pop');$$('.hot,.tag').forEach(e=>e.classList.toggle('on',e.dataset.room===k));if(!k){p.hidden=true;return}p.dataset.at=k;p.innerHTML=popHtml(k);p.hidden=false;$('#denHint').textContent='Click anything else in the room, or × to close.'}
function farmUI(){farmTick.st=-1;farmTick();if(openRoom)showRoom(openRoom)}
function priceHtml(cat,id){const it=itemOf(cat,id),p=priceOf(cat,id);if(p==null)return'';const c=crPrice(cat,id);if(STEAM_ED)return CR(c);return(p!==it.price?'<span class="was">'+it.price+'</span>':'')+p+' SOL'+(c?'<span class="alt">or '+CR(c)+'</span>':'')}
function btnFor(cat,id){const it=itemOf(cat,id),eq=cat==='color'?color===id:EQ[cat]===id;
 if(isOwned(cat,id))return'<button class="btn" type="button" data-eq="'+id+'" data-cat="'+cat+'">'+(eq?'Equipped':'Equip')+'</button>';
 if(it.price==null){const pt=passTierOf(cat,id);return'<button class="btn" type="button" disabled title="'+(pt&&pt.track==='prem'?'Premium':'Free')+' track">Tier '+(pt?pt.tier:'?')+(pt&&pt.track==='prem'?' ★':'')+'</button>'}
 return'<button class="btn buy" type="button" data-buy="'+id+'" data-cat="'+cat+'">Buy</button>'}
function card(cat,s,extra){const eq=cat==='color'?color===s.id:EQ[cat]===s.id,p=priceOf(cat,s.id);
 return'<article class="card it'+(eq&&isOwned(cat,s.id)?' eq':'')+'"><canvas width="250" height="150" data-id="'+s.id+'" data-cat="'+cat+'" aria-hidden="true"></canvas><div class="ii"><span class="tier" style="color:'+TIER_COL[s.tier]+'">'+s.tier+(extra||'')+'</span><h3>'+s.name+'</h3><p>'+s.desc+'</p><div class="row"><span class="price '+(s.price?'':'free')+'">'+(isOwned(cat,s.id)?'Owned':s.price===0?'Free':s.price==null?'Season pass':priceHtml(cat,s.id))+'</span>'+btnFor(cat,s.id)+'</div></div></article>'}
function paintCanvases(root){root.querySelectorAll('canvas[data-cat]').forEach(cv=>preview(cv,cv.dataset.cat,cv.dataset.id))}
function preview2(cv,cat,id){if(cat==='color'){const c=cv.getContext('2d'),w=cv.width,h=cv.height;landBg(c,w,h);blob(c,w,h,EQ.territory,EQ.border,4,id,w/2,h/2,w*.38,h*.38)}else preview(cv,cat,id)}
const _prev=preview;preview=function(cv,cat,id){return cat==='color'?preview2(cv,cat,id):_prev(cv,cat,id)};
function slots(){$('#slots').innerHTML=SKIN_CATS.map(([k,n])=>{const it=itemOf(k,EQ[k]);return'<div class="slot"><span>'+n+'</span><b style="color:'+TIER_COL[it.tier]+'">'+it.name+'</b></div>'}).join('')}
function cols(){$('#cols').innerHTML=SKINS.color.map(c=>{const own=isOwned('color',c.id),p=priceOf('color',c.id);return'<button type="button" style="background:'+c.id+'" data-c="'+c.id+'" title="'+c.name+(own?'':p==null?' · season pass reward':' · '+p+' SOL')+'" aria-label="'+c.name+(own?'':', locked')+'" class="'+(c.id===color?'on':'')+(own?'':' lock')+'"></button>'}).join('')}
let sel=null;
function priceTxt(cat,id){const it=itemOf(cat,id);return isOwned(cat,id)?'Owned':it.price===0?'Free':it.price==null?'Season pass':priceHtml(cat,id)}
function rail(){$('#tabs').innerHTML=SHOP_CATS.map(([k,n])=>{const L=SKINS[k],o=L.filter(x=>isOwned(k,x.id)).length;return'<button type="button" role="tab" data-c="'+k+'" class="'+(k===cat?'on':'')+'">'+n+'<small>'+o+'/'+L.length+'</small></button>'}).join('')}
function row(cat,s){const eq=cat==='color'?color===s.id:EQ[cat]===s.id,own=isOwned(cat,s.id);
 return'<div class="r2'+(eq&&own?' eq':'')+(sel&&sel.id===s.id&&sel.cat===cat?' sel':'')+'" data-row="'+s.id+'" data-cat="'+cat+'"><canvas width="192" height="116" data-id="'+s.id+'" data-cat="'+cat+'" aria-hidden="true"></canvas><div><span class="tier" style="color:'+TIER_COL[s.tier]+'">'+s.tier+'</span><h3>'+s.name+'</h3></div><div class="pr"><span class="price '+(s.price?'':'free')+'">'+priceTxt(cat,s.id)+'</span>'+btnFor(cat,s.id)+'</div></div>'}
function stage(){const st=$('#stage');if(!sel||!itemOf(sel.cat,sel.id)){st.innerHTML='';return}const s=itemOf(sel.cat,sel.id),cat=sel.cat;
 st.innerHTML='<canvas width="680" height="408" id="scv" aria-label="Preview of '+s.name+'"></canvas><span class="tier" style="color:'+TIER_COL[s.tier]+'">'+s.tier+' · '+(SHOP_CATS.find(c=>c[0]===cat)||[0,''])[1]+'</span><h3>'+s.name+'</h3><p>'+s.desc+'</p><div class="ln"><span>Price</span><b>'+priceTxt(cat,s.id)+'</b></div>'+btnFor(cat,s.id);
 preview($('#scv'),cat,s.id)}
function items(){const L=SKINS[cat];if(!sel||sel.cat!==cat){const w=cat==='color'?color:EQ[cat];sel={cat,id:(L.find(x=>x.id===w)||L[0]).id}}
 $('#items').innerHTML=L.map(s=>row(cat,s)).join('');paintCanvases($('#items'));rail();stage()}
function ticket(c,id){const s=itemOf(c,id);return'<article class="tk"><canvas width="520" height="320" data-id="'+id+'" data-cat="'+c+'" aria-hidden="true"></canvas><div class="tb"><span class="stamp">-'+Math.round(FEATURE_OFF*100)+'%</span><span class="tier" style="color:'+TIER_COL[s.tier]+'">'+s.tier+' · '+(SHOP_CATS.find(x=>x[0]===c)||[0,''])[1]+'</span><h3>'+s.name+'</h3><p>'+s.desc+'</p><div class="fin"><span class="price '+(s.price?'':'free')+'">'+priceTxt(c,id)+'</span>'+btnFor(c,id)+'</div></div></article>'}
function feat(){$('#feat').innerHTML=featured().map(([c,id])=>ticket(c,id)).join('');paintCanvases($('#feat'))}
function bund(){$('#bund').innerHTML=BUNDLES.map(b=>{const p=bundlePrice(b),full=bundleFull(b),save=Math.round(b.off*100);
 const minis=b.items.map(([c,i])=>'<div class="'+(isOwned(c,i)?'own':'')+'" title="'+itemOf(c,i).name+'"><canvas width="168" height="100" data-cat="'+c+'" data-id="'+i+'"></canvas></div>').join('');
 return'<article class="cr" data-save="SAVE '+save+'%"><div><h3>'+b.name+'</h3><p>'+b.desc+'</p></div><div class="minis">'+minis+'</div><div class="buy2"><span class="price">'+(p>0?(STEAM_ED?CR(crCost('bundle',null,b.id)):'<span class="was">'+full.toFixed(2)+'</span>'+p.toFixed(2)+' SOL'):'All owned')+'</span>'+(p>0?'<button class="btn buy" type="button" data-bundle="'+b.id+'">Buy bundle</button>':'')+'</div></article>'}).join('');paintCanvases($('#bund'))}
function tick(){const ms=weekEnds()-Date.now(),d=Math.floor(ms/864e5),h=Math.floor(ms/36e5)%24,m=Math.floor(ms/6e4)%60;$('#cd').textContent='New items in '+(d?d+'d ':'')+h+'h '+m+'m';if(ms<1000)setTimeout(()=>{feat();items()},1500)}
function passUI(){const xp=xpGet(),lv=passLevel(),pr=passPremium(),into=lv>=PASS.tiers?PASS.xpPer:xp%PASS.xpPer;
 $('#lvl').textContent='Tier '+lv;$('#xpt').textContent=lv>=PASS.tiers?'Season complete':into+' / '+PASS.xpPer+' XP to tier '+(lv+1);$('#xpf').style.width=(into/PASS.xpPer*100)+'%';
 $('#passbtn').innerHTML=pr?'<span class="pill ok">Premium unlocked</span>':'<button class="btn pri" type="button" id="buypass">Unlock premium · '+(STEAM_ED?CR(crCost('pass')):PASS.price+' SOL')+'</button>';
 let h='';for(let t=1;t<=PASS.tiers;t++){if(!PASS.free[t]&&!PASS.prem[t])continue;const cell=(tr)=>{const r=PASS[tr][t];if(!r)return'<div class="rw empty'+(tr==='prem'?' prem':'')+'"></div>';const it=itemOf(r[0],r[1]),on=t<=lv&&(tr==='free'||pr);
   return'<div class="rw'+(tr==='prem'?' prem':'')+(on?' on':' lock')+'" title="'+it.name+'"><canvas width="116" height="68" data-cat="'+r[0]+'" data-id="'+r[1]+'"></canvas>'+it.name+'</div>'};
  h+='<div class="tc'+(t<=lv?' got':'')+(t>lv&&!h.includes(' cur')?' cur':'')+'"><div class="tn">Tier '+t+'</div>'+cell('free')+cell('prem')+'</div>'}
 $('#track').innerHTML=h;paintCanvases($('#track'));const cur=$('#track .cur');if(cur)$('#track').scrollLeft=Math.max(0,cur.offsetLeft-$('#track').offsetLeft-120)}
function all(){refreshBal();farmUI();slots();cols();feat();bund();passUI();items()}
// ---- buying ----
let pend=null;
function openBuy(kind,cat,id){pend={kind,cat,id};const d=$('#dlg'),cv=$('#dcv');let name,tier,desc,cost;
 if(kind==='item'){const it=itemOf(cat,id);name=it.name;tier=it.tier+' · '+(SHOP_CATS.find(c=>c[0]===cat)||[0,''])[1];desc=it.desc;cost=priceOf(cat,id);preview(cv,cat,id)}
 else if(kind==='bundle'){const b=BUNDLES.find(x=>x.id===id);name=b.name;tier='Bundle';desc=b.items.filter(([c,i])=>!isOwned(c,i)).map(([c,i])=>itemOf(c,i).name).join(', ');cost=bundlePrice(b);const c=cv.getContext('2d');c.clearRect(0,0,cv.width,cv.height);const [c0,i0]=b.items[0];_prev(cv,c0,i0)}
 else{name='Frontline premium pass';tier='Season 1';desc='Unlocks the premium track: '+Object.keys(PASS.prem).length+' rewards, including everything on tiers you have already reached.';cost=PASS.price;const c=cv.getContext('2d');const g=c.createLinearGradient(0,0,cv.width,cv.height);g.addColorStop(0,'#3a2f0a');g.addColorStop(1,'#111a15');c.fillStyle=g;c.fillRect(0,0,cv.width,cv.height);c.fillStyle='#ffd34d';c.font='900 64px Barlow Condensed, system-ui';c.textAlign='center';c.fillText('PREMIUM',cv.width/2,cv.height/2+20)}
 const bal=balGet(),short=bal+1e-9<cost;
 $('#dt').textContent=name;$('#dtier').textContent=tier;$('#dd').textContent=desc;$('#dp').textContent=SOL(cost);$('#da').textContent=short?'—':SOL(bal-cost);
 const crc=crCost(kind,cat,id),crOk=crc!=null&&crGet()>=crc,dcr=$('#dcr');dcr.hidden=crc==null;if(crc!=null){dcr.textContent=crOk?'Buy with '+CR(crc):CR(crc)+' needed (you have '+crGet().toLocaleString()+')';dcr.disabled=!crOk}
 $('#dok').textContent='Buy with '+SOL(cost);if(STEAM_ED){$('#dp').textContent=CR(crc);$('#da').textContent=crOk?CR(crGet()-crc):'—'}
 $('#derr').textContent=STEAM_ED?(crOk?'':'Not enough Credits yet. Win matches and collect from your vault.'):short&&!crOk?'Not enough SOL. You have '+SOL(bal)+'.'+(crc!=null?' You can also earn the Credits for this in your hideout.':''):'';$('#dok').disabled=short;$('#ddep').hidden=!short;$('#dtop').hidden=!short;
 d.showModal()}
$('#dcr').addEventListener('click',()=>finishBuy('cr'));
$('#fcollect').addEventListener('click',()=>collectNow());
async function collectNow(){const R=await doCollect();if(R.r){say(R.r);return}all();if(R.n)say('Collected '+CR(R.n)+'.')}

$('#dok').addEventListener('click',()=>finishBuy());
async function finishBuy(cur){if(!pend||finishBuy.busy)return;finishBuy.busy=true;let r;try{r=(await doBuy(pend.kind,pend.cat,pend.id,cur)).r}finally{finishBuy.busy=false}if(r){$('#derr').textContent=r;return}
 let nm;if(pend.kind==='item'){nm=itemOf(pend.cat,pend.id).name;if(pend.cat==='color'){color=pend.id;lsSet('mf_color',color)}else{EQ[pend.cat]=pend.id;skinSave(EQ)}}else if(pend.kind==='bundle')nm=BUNDLES.find(b=>b.id===pend.id).name;else nm='Premium pass';
 $('#dlg').close();all();say(nm+' unlocked'+(pend.kind==='item'?' and equipped.':'.'));pend=null}
$('#dtop').addEventListener('click',async()=>{const R=await doTopup();if(R.r){$('#derr').textContent=R.r;return}refreshBal();if(pend)openBuy(pend.kind,pend.cat,pend.id)});
$('#topup').addEventListener('click',async()=>{const R=await doTopup();if(R.r){say(R.r);return}refreshBal();say('Added 1 test SOL. This is not real money.')});
document.addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;
 if(t.dataset.up){const k=t.dataset.up;t.disabled=true;doUpgrade(k).then(R=>{t.disabled=false;if(R.r){say(R.r);return}all();say(FARM[k].name+' upgraded to level '+farmLoad()[k]+'.')});return}
 if(t.dataset.room){showRoom(openRoom===t.dataset.room?null:t.dataset.room);return}
 if(t.dataset.close!==undefined){showRoom(null);return}
 if(t.dataset.shop!==undefined){showRoom(null);$('#items').scrollIntoView({behavior:'smooth',block:'start'});return}
 if(t.dataset.act==='collect'){collectNow();return}
 if(t.dataset.act==='boost'){doBoost().then(R=>{if(R.r){say(R.r);return}all();say('Boost on: the miners run at ×'+BOOST.mult+' for '+BOOST.hours+' hours.')});return}
 if(t.dataset.buy){openBuy('item',t.dataset.cat,t.dataset.buy);return}
 if(t.dataset.bundle){openBuy('bundle',null,t.dataset.bundle);return}
 if(t.id==='buypass'){openBuy('pass');return}
 if(t.dataset.eq){const c=t.dataset.cat,id=t.dataset.eq;if(!isOwned(c,id))return;if(c==='color'){color=id;lsSet('mf_color',id)}else{EQ[c]=id;skinSave(EQ)}doLoadout();all();say(itemOf(c,id).name+' equipped.');return}
 if(t.parentElement&&t.parentElement.id==='cols'){const id=t.dataset.c;if(isOwned('color',id)){color=id;lsSet('mf_color',id);doLoadout();all();say(itemOf('color',id).name+' equipped.')}else if(priceOf('color',id)!=null)openBuy('item','color',id);else{const pt=passTierOf('color',id);say(itemOf('color',id).name+' is a season pass reward (tier '+pt.tier+(pt.track==='prem'?', premium':'')+').')}}});
$('#tabs').addEventListener('click',e=>{const b=e.target.closest('button[data-c]');if(b){cat=b.dataset.c;items()}});
$('#items').addEventListener('click',e=>{if(e.target.closest('button'))return;const r=e.target.closest('.r2');if(r){sel={cat:r.dataset.cat,id:r.dataset.row};$$('#items .r2').forEach(x=>x.classList.toggle('sel',x===r));stage()}});
addEventListener('storage',()=>{EQ=skinLoad();color=colorLoad();all()});
addEventListener('mf-sync',()=>{try{EQ=skinLoad();color=colorLoad()}catch(_){}all()});
mfConnect().then(on=>{const n=document.querySelector('.sample');if(n)n.textContent=on?'Testing phase: your Credits, items and hideout are saved on the game server. The SOL shown is a test balance; nothing real is charged.':'Offline: progress is saved on this device only. Credits, rooms and purchases move to your account when the game server is reachable.'});
document.addEventListener('click',e=>{const h=e.target.closest('.hot');if(h){showRoom(openRoom===h.dataset.room?null:h.dataset.room)}});
all();tick();setInterval(tick,30000);setInterval(()=>{farmTick();if(+$('#crb').textContent.replace(/\D/g,'')!==crGet())refreshBal()},1000);addEventListener('storage',e=>{if(e.key==='mf_cr'||e.key==='mf_farm')all()});
"""
page('moneyfront-hideout.html', 'The Hideout', 'Hideout', body, script, css)
print('hideout ok')

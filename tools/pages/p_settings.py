from shell import page

# ---------------- Settings ----------------
scss = r"""
.set{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:start}
.f{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 0;border-bottom:1px solid var(--bd)}
.f:last-child{border-bottom:0}.f b{display:block;font-weight:600}.f small{color:var(--mut);font-size:13px}
.f select,.f input[type=text]{max-width:220px}
.tog{position:relative;width:46px;height:26px;flex-shrink:0}
.tog input{position:absolute;opacity:0;inset:0;margin:0;cursor:pointer}
.tog span{position:absolute;inset:0;border-radius:13px;background:var(--bd);transition:background .15s;pointer-events:none}
.tog span::after{content:'';position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#cfd8cc;transition:transform .15s}
.tog input:checked+span{background:var(--lime)}.tog input:checked+span::after{transform:translateX(20px);background:var(--ink)}
.tog input:focus-visible+span{outline:2px solid var(--lime);outline-offset:2px}
.cols{display:flex;gap:8px;flex-wrap:wrap}
.cols button{width:30px;height:30px;border-radius:50%;border:2px solid transparent;cursor:pointer}
.cols button.on{border-color:#fff;box-shadow:0 0 0 2px var(--bg)}
.rg{display:flex;align-items:center;gap:10px;min-width:200px}.rg input{flex:1;accent-color:var(--lime)}
.saved{position:fixed;left:50%;bottom:calc(24px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);background:var(--lime);color:var(--ink);font-weight:700;padding:10px 18px;border-radius:24px;opacity:0;transition:opacity .2s;pointer-events:none}
.saved.show{opacity:1}
@media(max-width:860px){.set{grid-template-columns:minmax(0,1fr)}.f{flex-wrap:wrap}}
"""
sbody = r"""
<div class="head"><div><p class="eyebrow">Settings</p><h1>Your <em>setup</em></h1><p class="lede">Changes save as you make them, in this browser.</p></div></div>
<div class="set">
<div class="grid">
 <section class="card"><h2>Profile</h2>
  <div class="f"><div><b><label for="nm">Display name</label></b><small>Shown on the leaderboard and in matches.</small></div><input type="text" id="nm" maxlength="18"></div>
  <div class="f"><div><b>Nation colour</b><small>Your territory and icons. Four colours are free; more are in the Hideout.</small></div><a class="btn" href="/hideout">Choose in the Hideout</a></div></section>
 <section class="card"><h2>Gameplay</h2>
  <div class="f"><div><b><label for="send">Default send</label></b><small>Share of your army each click sends.</small></div><div class="rg"><input type="range" id="send" min="5" max="100" step="5"><span class="mono" id="sendv"></span></div></div>
  <div class="f"><div><b><label for="diff">Practice AI</label></b><small>How tough AI nations are in practice matches.</small></div><select id="diff"><option value="easy">Easy</option><option value="medium">Medium</option><option value="hard">Hard</option></select></div>
  <div class="f"><div><b>Show grey nation names</b><small>Hide them for a cleaner map.</small></div><label class="tog"><input type="checkbox" id="grey"><span></span></label></div>
  <div class="f"><div><b>Confirm missile launches</b><small>Ask before each missile fires.</small></div><label class="tog"><input type="checkbox" id="confirm"><span></span></label></div></section>
</div>
<div class="grid">
 <section class="card"><h2>Sound &amp; display</h2>
  <div class="f"><div><b><label for="vol">Volume</label></b></div><div class="rg"><input type="range" id="vol" min="0" max="100"><span class="mono" id="volv"></span></div></div>
  <div class="f"><div><b>Battle sounds</b></div><label class="tog"><input type="checkbox" id="sfx"><span></span></label></div>
  <div class="f"><div><b>Reduce motion</b><small>Fewer animations on the map.</small></div><label class="tog"><input type="checkbox" id="motion"><span></span></label></div></section>
 <section class="card webonly"><h2>Responsible play</h2>
  <div class="f"><div><b><label for="lim">Daily deposit limit</label></b><small>Lowering applies now. Raising takes 24 hours.</small></div><select id="lim"><option value="0">No limit</option><option value="0.5">0.5 SOL</option><option value="1">1 SOL</option><option value="5">5 SOL</option><option value="10">10 SOL</option></select></div>
  <div class="f"><div><b>Take a break</b><small>Blocks paid matches and deposits. Free practice still works.</small></div><select id="brk"><option value="0">Off</option><option value="1">24 hours</option><option value="7">7 days</option><option value="30">30 days</option></select></div>
  <p class="mut" style="font-size:12.5px;margin:10px 0 0">Limits will be enforced by the server at launch. For now they're saved in this browser.</p></section>
</div></div>
<div class="saved" id="saved" role="status">Saved</div>
"""
sscript = r"""
const COLS=['#2f80ed','#e6194b','#f58231','#ffe119','#3cb44b','#46e0e0','#911eb4','#f032e6','#ff6f61','#b9f55c'];
const get=(k,d)=>{try{const v=localStorage.getItem(k);return v===null?d:v}catch(_){return d}};
const set=(k,v)=>{try{localStorage.setItem(k,v)}catch(_){}clearTimeout(set.t);$('#saved').classList.add('show');set.t=setTimeout(()=>$('#saved').classList.remove('show'),1100)};
$('#nm').value=get('mf_name','Commander');$('#nm').addEventListener('change',e=>set('mf_name',e.target.value.trim()||'Commander'));
const rng=(id,key,d,suffix)=>{const el=$('#'+id),out=$('#'+id+'v');el.value=get(key,d);out.textContent=el.value+suffix;el.addEventListener('input',()=>out.textContent=el.value+suffix);el.addEventListener('change',()=>set(key,el.value))};
rng('send','mf_send','20','%');rng('vol','mf_vol','70','%');
const sel=(id,key,d)=>{const el=$('#'+id);el.value=get(key,d);el.addEventListener('change',()=>set(key,el.value))};
sel('diff','mf_diff','medium');sel('lim','mf_limit','0');sel('brk','mf_break','0');
const tog=(id,key,d)=>{const el=$('#'+id);el.checked=get(key,d)==='1';el.addEventListener('change',()=>set(key,el.checked?'1':'0'))};
tog('grey','mf_grey','1');tog('confirm','mf_confirm','0');tog('sfx','mf_sfx','1');tog('motion','mf_motion','0');
"""
page('moneyfront-settings.html', 'Moneyfront Settings', '', sbody, sscript, scss)

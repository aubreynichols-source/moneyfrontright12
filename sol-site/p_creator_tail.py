# ---------------- Creator dashboard ----------------
dcss = r"""
.est{display:grid;gap:10px}.est label{display:flex;justify-content:space-between;font-size:13px;color:var(--mut)}.est label b{color:var(--fg)}.est input{accent-color:var(--lime);width:100%}
.est .out{font:900 40px/1 var(--display);color:var(--lime)}.est .out small{font:600 13px var(--body);color:var(--mut);margin-left:6px}
.k4{grid-template-columns:repeat(4,minmax(0,1fr));margin-bottom:22px}
.two{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:16px;margin-bottom:22px}
svg text{fill:var(--mut);font:11px var(--body)}
.pos{color:var(--lime)}
@media(max-width:900px){.k4{grid-template-columns:repeat(2,minmax(0,1fr))}.two{grid-template-columns:minmax(0,1fr)}}
"""
dbody = r"""
<div class="head"><div><p class="eyebrow">Creator earnings</p><h1>Your maps, <em>your cut</em></h1><p class="lede">When paid matches go live, 2.5% of every buy-in goes to a creator pool, shared each week by how many minutes people spend playing each creator's maps.</p></div>
<a class="btn pri" href="/create">Open the map maker</a></div>
<div class="sample">Paid matches aren't live yet, so nothing has been earned. Your maps below are the ones saved in this browser.</div>
<div class="grid k4">
 <div class="card"><p class="lbl">Maps made</p><div class="num" id="k1">0</div></div>
 <div class="card"><p class="lbl">Ready to submit</p><div class="num pos" id="k2">0</div><p class="mut" style="margin:6px 0 0;font-size:13px">pass the map check</p></div>
 <div class="card"><p class="lbl">Submitted</p><div class="num" id="k3">0</div></div>
 <div class="card"><p class="lbl">Earned</p><div class="num">0 SOL</div><p class="mut" style="margin:6px 0 0;font-size:13px">starts with paid matches</p></div>
</div>
<div class="two">
 <section class="card"><p class="lbl">How your share is worked out</p>
  <p style="margin:0 0 10px;font:600 15px var(--mono)">your payout = pool × your minutes ÷ all minutes</p>
  <ul class="mut" style="margin:0;padding-left:18px;font-size:14px;line-height:1.6"><li>The pool is 2.5% of every buy-in on community maps.</li><li>Only minutes played by people count. AI-only matches and your own play don't.</li><li>Maps are reviewed before they go live: playable, fair, and named.</li><li>Payouts would go to the wallet on your profile each week.</li></ul></section>
 <section class="card"><p class="lbl">What could a map earn?</p><div class="est">
   <label for="e1">Matches a day on your map <b id="e1v">20</b></label><input type="range" id="e1" min="1" max="300" value="20">
   <label for="e2">Players per match <b id="e2v">8</b></label><input type="range" id="e2" min="2" max="20" value="8">
   <label for="e3">Average buy-in <b id="e3v">0.10 SOL</b></label><input type="range" id="e3" min="1" max="100" value="10">
   <div class="out" id="eout">0</div><p class="mut" style="font-size:12.5px;margin:0">A rough estimate that assumes your map's share of play matches its share of matches.</p></div></section>
</div>
<h2>Your maps</h2>
<div class="tw"><table><thead><tr><th>Map</th><th>Status</th><th class="r">Last saved</th><th class="r">Earned</th><th></th></tr></thead><tbody id="rows"></tbody></table></div>
"""
dscript = r"""
let L=[];try{L=JSON.parse(localStorage.getItem('mf_maps')||'[]')||[]}catch(_){}
$('#k1').textContent=L.length;$('#k2').textContent=L.filter(m=>m.grade==='ok').length;$('#k3').textContent=L.filter(m=>m.status==='submitted').length;
const tb=$('#rows');if(!L.length)tb.innerHTML='<tr><td colspan="5" class="mut">No maps yet. Make one in the map maker and save it.</td></tr>';
for(const m of L){const tr=document.createElement('tr');const td=(txt,cls)=>{const c=document.createElement('td');if(cls)c.className=cls;c.textContent=txt;tr.appendChild(c);return c};
 td(m.name);const st=td('');const sp=document.createElement('span');sp.className='pill '+(m.status==='submitted'?'info':m.grade==='ok'?'ok':'warn');sp.textContent=m.status==='submitted'?'Submitted':m.grade==='ok'?'Ready':'Draft';st.appendChild(sp);
 td(new Date(m.updated).toLocaleDateString(),'r mono');td('–','r mono');const e=td('','r');const a=document.createElement('a');a.href='/create';a.className='mut';a.textContent='Edit';a.addEventListener('click',()=>{try{localStorage.setItem('mf_map_cur',m.id)}catch(_){}});e.appendChild(a);tb.appendChild(tr)}
function est(){const a=+$('#e1').value,b=+$('#e2').value,c=+$('#e3').value/100;$('#e1v').textContent=a;$('#e2v').textContent=b;$('#e3v').textContent=c.toFixed(2)+' SOL';const m=a*30*b*c*.025;$('#eout').innerHTML=(m>=10?m.toFixed(0):m.toFixed(2))+' <small>SOL a month</small>'}
['e1','e2','e3'].forEach(id=>$('#'+id).addEventListener('input',est));est();
"""
page('moneyfront-creator.html', 'Moneyfront Creator Dashboard', 'Create', dbody, dscript, dcss)
print('create+creator ok')

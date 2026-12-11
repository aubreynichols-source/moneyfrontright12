from shell import page
SK = open('/tmp/claude-0/pages/skins.js').read()

css = r"""
.dossier{display:grid;grid-template-columns:minmax(260px,340px) minmax(0,1fr);gap:18px;margin-bottom:26px;align-items:stretch}
.tag{position:relative;padding:22px 22px 20px;background:linear-gradient(155deg,#2a3a31,#17231c 55%,#223228);border:1px solid #3d5648;border-radius:14px 14px 40px 14px;box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 14px 34px rgba(0,0,0,.4);overflow:hidden}
.tag::before{content:'';position:absolute;left:50%;top:10px;width:46px;height:9px;margin-left:-23px;border-radius:6px;background:#0a0f0c;box-shadow:inset 0 1px 3px #000}
.tag::after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.025) 0 2px,transparent 2px 7px);pointer-events:none}
.tag .rk{font:700 11px var(--mono);letter-spacing:.2em;color:var(--lime);margin-top:14px}
.tag h1{margin:6px 0 2px;font:900 44px/.95 var(--display);text-transform:uppercase;word-break:break-word}
.tag .lv{font:600 13px var(--mono);color:var(--mut)}
.av{width:74px;height:74px;border-radius:12px;display:grid;place-items:center;font:900 40px var(--display);color:var(--ink);background:var(--lime);margin-top:16px;box-shadow:0 0 0 3px #0a0f0c,0 0 0 4px #4a6455}
.tag .ft{margin-top:18px;display:flex;gap:8px;flex-wrap:wrap}
.tag .idline{font:500 11px var(--mono);color:#7a8d82;margin-top:14px;word-break:break-all}
.rec{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0;border:1px solid var(--bd);background:var(--card)}
.rec>div{padding:16px 18px;border-bottom:1px solid var(--bd);border-right:1px solid var(--bd)}
.rec>div:nth-child(2n){border-right:0}.rec>div:nth-last-child(-n+2){border-bottom:0}
.rec .n{font:900 40px/1 var(--display);font-variant-numeric:tabular-nums}.rec small{display:block;font:600 11px var(--mono);letter-spacing:.1em;color:var(--mut);text-transform:uppercase;margin-bottom:4px}
.xp{grid-column:1/-1}.xpbar{height:8px;background:var(--bg2);border:1px solid var(--bd);margin:10px 0 6px;position:relative}.xpbar i{position:absolute;inset:0 auto 0 0;background:var(--lime)}
.medals{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin-bottom:28px}
.md{padding:14px 12px;border:1px solid var(--bd);background:var(--card);text-align:center}
.md svg{width:46px;height:46px;display:block;margin:0 auto 8px}.md b{display:block;font:800 16px var(--display);text-transform:uppercase}.md span{font-size:12px;color:var(--mut)}
.md.off{opacity:.38;filter:grayscale(1)}
.load{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.load div{border:1px solid var(--bd);background:var(--bg2)}.load canvas{width:100%;aspect-ratio:5/3;display:block;background:#173f6b}
.load p{margin:0;padding:8px 10px;font-weight:700}.load small{display:block;font:600 10.5px var(--mono);letter-spacing:.1em;color:var(--mut);text-transform:uppercase}
.empty{padding:34px 22px;text-align:center}.empty p{color:var(--mut);margin:0 auto 16px;max-width:46ch}
.mem{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;padding:14px 18px;border:1px solid var(--bd);border-left:3px solid var(--gold);background:var(--card);margin-bottom:26px}
@media(max-width:860px){.dossier{grid-template-columns:minmax(0,1fr)}}
"""

body = r"""
<div class="dossier">
 <section class="tag" aria-label="Your tag"><div class="rk" id="rank">RECRUIT</div><h1 id="pname">Commander</h1><div class="lv" id="lvt">Level 0 · 0 XP</div><div class="av" id="av">C</div>
  <div class="ft"><a class="btn" href="/settings">Change name</a><a class="btn pri" href="/game">Play</a></div><div class="idline" id="pid"></div></section>
 <section class="rec" aria-label="Service record">
  <div class="xp"><small>Next level</small><div class="xpbar" role="progressbar" aria-label="Progress to the next level" aria-valuemin="0" aria-valuemax="100" id="xpbar"><i id="xpfill" style="width:0"></i></div><span class="mut" id="xpnote" style="font-size:13px"></span></div>
  <div><small>Matches</small><div class="n" id="sM">0</div></div><div><small>Wins</small><div class="n" id="sW">0</div></div>
  <div><small>Best land share</small><div class="n" id="sL">–</div></div><div><small>Credits</small><div class="n" id="cr" style="color:var(--lime)">0</div></div>
 </section>
</div>
<div class="mem" id="mem"></div>

<h2>Medals</h2>
<div class="medals" id="medals"></div>
<div id="retain" style="margin-top:22px"></div><script src="/retain.js" defer></script>


<h2>What you wear</h2>
<section class="card" style="margin-bottom:26px"><div class="load" id="load"></div><p class="mut" style="margin:14px 0 0;font-size:13.5px">Cosmetic only. Change it at the shop in the <a href="/hideout">Hideout</a>.</p></section>

<h2>Match history</h2>
<div id="hist"><section class="card empty"><p>Loading your matches.</p></section></div>
<div class="adslot" data-slot="profile" hidden></div>
"""

script = SK + r"""
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const BOAT_PATH=['M1.6 14.2h20.8l-3.3 5.8H4.9z','M5.6 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8zM10.5 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8zM15.4 13.6v-2.8a1.5 1.5 0 0 1 3 0v2.8z','M7.1 6.8a1.5 1.5 0 1 0 .01 0zM12 6.8a1.5 1.5 0 1 0 .01 0zM16.9 6.8a1.5 1.5 0 1 0 .01 0z'];
let EQ=skinLoad(),color=colorLoad();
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
function loadPrev(){EQ=skinLoad();color=colorLoad();$$('#load canvas').forEach(cv=>preview(cv,cv.dataset.cat,cv.dataset.id))}
const RANKS=[[0,'Recruit'],[3,'Private'],[6,'Corporal'],[9,'Sergeant'],[13,'Lieutenant'],[17,'Captain'],[21,'Major'],[25,'Colonel'],[30,'General']];
const rankOf=l=>RANKS.filter(r=>l>=r[0]).pop()[1];
let HIST=[];
const MEDAL=(c,p)=>'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="#0d1511" stroke="'+c+'" stroke-width="3"/><circle cx="24" cy="24" r="16" fill="none" stroke="'+c+'" stroke-width="1" stroke-dasharray="2 3"/>'+p+'</svg>';
function medals(own){const lv=passLevel(),f=farmLoad(),wins=HIST.filter(r=>r.won).length,best=Math.max(0,...HIST.map(r=>r.share||0)),top3=HIST.some(r=>r.top3||r.won),room=Math.max(f.mint||1,f.vault||1,f.relay||1);
 const M=[['First match','Finish a match',HIST.length>0,'#b9f55c','<path d="M17 30l7-14 7 14z" fill="#b9f55c"/>'],['Victor','Win a match',wins>0,'#ffd34d','<path d="M15 18h18l-3 12h-12z" fill="#ffd34d"/>'],['Five wins','Win 5 matches',wins>=5,'#ffd34d','<path d="M24 13l3.4 7 7.6 1-5.5 5.3 1.4 7.6-6.9-3.7-6.9 3.7 1.4-7.6L13 21l7.6-1z" fill="#ffd34d"/>'],
 ['Podium','Finish in the top 3',top3,'#5fb3e8','<path d="M14 32V24h6v8zM21 32V17h6v15zM28 32V21h6v11z" fill="#5fb3e8"/>'],['Land baron','Hold 50% of the map',best>=50,'#b49cff','<path d="M13 31l8-14 5 8 4-5 5 11z" fill="#b49cff"/>'],
 ['Collector','Own 10 cosmetics',own>=10,'#ff8a7a','<rect x="15" y="17" width="18" height="14" fill="#ff8a7a"/>'],['Builder','Upgrade a Hideout room to level 3',room>=3,'#83958a','<path d="M16 32V20l8-5 8 5v12z" fill="#83958a"/>'],['Veteran','Reach level 10',lv>=10,'#b9f55c','<path d="M24 14l9 5v7c0 5-4 8-9 10-5-2-9-5-9-10v-7z" fill="#b9f55c"/>'],['Member','Hold a Command Pass',isMember(),'#ffd34d','<path d="M24 14l3 6 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1z" fill="#ffd34d"/>']];
 $('#medals').innerHTML=M.map(m=>'<div class="md'+(m[2]?'':' off')+'">'+MEDAL(m[3],m[4])+'<b>'+esc(m[0])+'</b><span>'+esc(m[1])+'</span></div>').join('')}
function paint(){
 const name=MF_SYNC.name||lsGet('mf_name','')||'Commander',col=colorLoad(),xp=xpGet(),lv=passLevel(),into=lv>=PASS.tiers?PASS.xpPer:xp-lv*PASS.xpPer;
 $('#pname').textContent=name;$('#rank').textContent=(rankOf(lv)+(isMember()?' ★':'')).toUpperCase();$('#lvt').textContent='Level '+lv+' of '+PASS.tiers+' · '+xp.toLocaleString('en')+' XP';
 $('#av').textContent=name[0].toUpperCase();$('#av').style.background=col;document.title=name+' · Moneyfront';
 $('#xpfill').style.width=Math.round(into/PASS.xpPer*100)+'%';$('#xpbar').setAttribute('aria-valuenow',Math.round(into/PASS.xpPer*100));
 $('#xpnote').textContent=lv>=PASS.tiers?'Season pass complete.':(PASS.xpPer-into)+' XP to level '+(lv+1);
 $('#cr').textContent=crGet().toLocaleString('en');
 let own=0;for(const[k]of SKIN_CATS)for(const s of SKINS[k]){if(s.id!=='classic'&&isOwned(k,s.id))own++}for(const c of SKINS.color)if(isOwned('color',c.id))own++;
 $('#mem').innerHTML=isMember()?'<span><b style="color:var(--gold)">★ Command Pass</b> active until '+new Date(memberUntil()).toLocaleDateString(undefined,{year:'numeric',month:'long',day:'numeric'})+'</span><a class="btn" href="/store">Extend</a>':'<span><b>Command Pass</b> · premium season track, 50% more Credits, no ads.</span><a class="btn pri" href="/store">See membership</a>';
 const eq=skinLoad();$('#load').innerHTML=SKIN_CATS.map(([k,label])=>{const it=itemOf(k,eq[k]);return'<div><canvas width="300" height="180" data-cat="'+k+'" data-id="'+(it?it.id:'classic')+'" aria-hidden="true"></canvas><p><small>'+esc(label)+'</small>'+esc(it?it.name:'Classic')+'</p></div>'}).join('');
 loadPrev();medals(own);
 const b=document.querySelector('.bal.cr');if(b)b.textContent=crGet().toLocaleString('en')+' Credits'}
function history(rows){
 if(!rows.length){$('#hist').innerHTML='<section class="card empty"><p>No matches yet. Finish one and it shows up here with the Credits and XP it paid.</p><a class="btn pri" href="/game">Play a match</a></section>';return}
 HIST=rows;paint();const wins=rows.filter(r=>r.won).length,best=Math.max(0,...rows.map(r=>r.share||0));
 $('#sM').textContent=rows.length+(rows.length>=25?'+':'');$('#sW').textContent=wins;$('#sL').textContent=best?best.toFixed(1)+'%':'–';
 $('#hist').innerHTML='<div class="tw"><table><thead><tr><th>When</th><th>Mode</th><th>Result</th><th class="r">Land</th><th class="r">Length</th><th class="r">Credits</th><th class="r">XP</th></tr></thead><tbody>'+rows.map(r=>{const d=new Date(r.at),m=r.seconds?Math.floor(r.seconds/60)+':'+String(r.seconds%60).padStart(2,'0'):'–';
  return'<tr><td>'+d.toLocaleDateString()+' '+d.toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'})+'</td><td>'+(r.mode==='solo'?'Solo':'Multiplayer')+'</td><td>'+(r.won?'<span class="pill ok">Won</span>':r.top3?'<span class="pill info">Top 3</span>':'<span class="mut">Played</span>')+'</td><td class="r mono">'+(r.share!=null?r.share.toFixed(1)+'%':'–')+'</td><td class="r mono">'+m+'</td><td class="r mono" style="color:var(--lime)">+'+r.credits+'</td><td class="r mono">+'+r.xp+'</td></tr>'}).join('')+'</tbody></table></div>'}
paint();addEventListener('mf-sync',paint);
(async()=>{let ok=false;try{ok=await mfConnect()}catch(_){}
 paint();
 if(!ok){$('#pid').textContent='Playing offline: progress is saved on this device.';$('#hist').innerHTML='<section class="card empty"><p>Match history is kept on the game server, which is not online yet. Your Credits, XP and cosmetics are saved on this device.</p><a class="btn pri" href="/game">Play a match</a></section>';return}
 try{const me=await mfApi('/me');$('#pid').innerHTML='Account '+me.id+(me.kind==='guest'?' · guest · <a href="/login" style="color:var(--lime)">Keep your progress</a>':'')}catch(_){}
 try{const h=await mfApi('/me/history');history(h.rows||[])}catch(_){history([])}})();
"""

page('moneyfront-profile.html', 'Moneyfront Profile', 'Profile', body, script, css)

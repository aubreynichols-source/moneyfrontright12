from shell import page

MINIMAP_JS = r"""
// Tiny terrain preview from a seed (value noise), used for map thumbnails.
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function minimap(cv,seed,nations){
 const w=cv.width,h=cv.height,c=cv.getContext('2d'),r=rng(seed),G=[];
 for(let o=0;o<4;o++){const n=4<<o,g=[];for(let i=0;i<(n+1)*(n+1);i++)g.push(r());G.push([n,g])}
 const im=c.createImageData(w,h),v=new Float32Array(w*h);
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let s=0,a=1,t=0;for(const[n,g]of G){const fx=x/w*n,fy=y/h*n,ix=fx|0,iy=fy|0,tx=fx-ix,ty=fy-iy,k=n+1,q=(i,j)=>g[Math.min(n,j)*k+Math.min(n,i)];const sx=tx*tx*(3-2*tx),sy=ty*ty*(3-2*ty);s+=a*((q(ix,iy)*(1-sx)+q(ix+1,iy)*sx)*(1-sy)+(q(ix,iy+1)*(1-sx)+q(ix+1,iy+1)*sx)*sy);t+=a;a*=.5}v[y*w+x]=s/t}
 const sorted=[...v].sort((a,b)=>a-b),wl=sorted[Math.floor(v.length*.42)],ml=sorted[Math.floor(v.length*.9)];
 for(let i=0;i<w*h;i++){const e=v[i],p=i*4;let col;if(e<wl){const d=(wl-e)/wl;col=[30-d*10,74-d*20,122-d*20]}else if(e>ml)col=[214,210,196];else{const d=(e-wl)/(ml-wl);col=[96+d*60,150-d*20,70+d*30]}im.data[p]=col[0];im.data[p+1]=col[1];im.data[p+2]=col[2];im.data[p+3]=255}
 c.putImageData(im,0,0);
 const pal=['#2f80ed','#e6194b','#f58231','#ffe119','#911eb4','#46e0e0','#f032e6','#3cb44b'];
 for(let k=0;k<nations;k++){for(let t=0;t<200;t++){const x=(r()*w)|0,y=(r()*h)|0;if(v[y*w+x]>wl&&v[y*w+x]<ml){c.fillStyle=pal[k%pal.length];c.globalAlpha=.55;c.beginPath();c.arc(x,y,3+r()*6,0,7);c.fill();c.globalAlpha=1;break}}}
}
"""

css = r"""
.modes{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:16px;margin-bottom:26px}
.mode{display:grid;grid-template-rows:auto 1fr;padding:0;overflow:hidden}
.mode canvas{width:100%;height:210px;display:block;image-rendering:auto;border-bottom:1px solid var(--bd)}
.mode .in{padding:20px;display:flex;flex-direction:column;gap:10px}
.mode h2{margin:0;font-size:30px}
.mode p{margin:0;color:var(--mut)}
.mode .facts{display:flex;gap:18px;flex-wrap:wrap;font:600 12px var(--mono);letter-spacing:.06em;color:var(--sand,#d8c9a0);text-transform:uppercase;margin:2px 0 6px}
.mode .btn{align-self:flex-start;margin-top:auto}
.side{display:grid;gap:16px}
.side .mode canvas{height:104px}
.side .mode h2{font-size:24px}
.steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.steps .card b{font:800 34px/1 var(--display);color:var(--lime);display:block;margin-bottom:8px}
.steps .card h3{margin:0 0 6px;font:800 20px var(--display);text-transform:uppercase}
.steps .card p{margin:0;color:var(--mut);font-size:14px}
.room{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:4px}
.room input{max-width:170px;font-family:var(--mono);text-transform:uppercase;letter-spacing:.14em}
@media(max-width:900px){.modes{grid-template-columns:minmax(0,1fr)}.steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:480px){.steps{grid-template-columns:minmax(0,1fr)}}
"""

body = r"""
<div class="head"><div><p class="eyebrow">Lobby</p><h1>Pick your <em>front</em></h1><p class="lede">Every match is free. Start as one dot, take land, build an economy and an arsenal, and hold the most of the map when the clock runs out.</p></div></div>

<div class="modes">
 <section class="card mode" aria-label="Multiplayer">
  <canvas id="mapA" width="480" height="210" aria-hidden="true"></canvas>
  <div class="in"><h2>Multiplayer</h2>
   <div class="facts"><span>Up to 20 players</span><span>AI nations fill the map</span><span>Provably fair</span></div>
   <p>Open a room and share its link, or drop into the room that is filling now. Every room is locked to a secret seed before it starts, so anyone can replay the match and check it.</p>
   <div class="room"><a class="btn pri" href="/game?mp">Play multiplayer</a><label class="mut" for="code" style="font-size:13px">or join a room</label><input id="code" type="text" maxlength="8" placeholder="CODE" autocomplete="off" aria-label="Room code"><button class="btn" type="button" id="joinBtn">Join</button></div>
   <p id="srv" class="mut" style="font-size:13px" hidden></p>
  </div>
 </section>
 <div class="side">
  <section class="card mode" aria-label="Solo">
   <canvas id="mapB" width="360" height="104" aria-hidden="true"></canvas>
   <div class="in"><h2>Solo</h2><p>You against the AI nations. Matches earn Credits and season XP.</p><a class="btn pri" href="/game">Play solo</a></div>
  </section>
  <section class="card mode" aria-label="Watch">
   <canvas id="mapC" width="360" height="104" aria-hidden="true"></canvas>
   <div class="in"><h2>Watch a battle</h2><p>Thirty bots fight with towns, rail, missiles and fleets. Good for learning what works.</p><a class="btn" href="/game?battle">Watch</a></div>
  </section>
 </div>
</div>

<h2>How a match goes</h2>
<div class="steps">
 <div class="card"><b>1</b><h3>Place</h3><p>Click open land. Your nation starts as one dot and the first 15 seconds are peace.</p></div>
 <div class="card"><b>2</b><h3>Expand</h3><p>Click next to your border to send troops. More land and more towns grow your army faster.</p></div>
 <div class="card"><b>3</b><h3>Build</h3><p>Towns, factories and ports earn gold. Launchers, interceptors, MLRS and drones spend it.</p></div>
 <div class="card"><b>4</b><h3>Win</h3><p>Hold 80% of the land, or the most land when time is up. Surround a nation to annex it whole.</p></div>
</div>
"""

script = MINIMAP_JS + r"""
minimap($('#mapA'),11,8);minimap($('#mapB'),23,5);minimap($('#mapC'),41,7);
function join(){const c=$('#code').value.replace(/[^A-Za-z0-9]/g,'').toUpperCase();if(c)location.href='/game?room='+encodeURIComponent(c)}
$('#joinBtn').addEventListener('click',join);$('#code').addEventListener('keydown',e=>{if(e.key==='Enter')join()});
// say so plainly when the multiplayer server is not reachable from this site
(async()=>{const base=window.MF_SERVER||'';if(!base&&!/^(localhost|127\.0\.0\.1)$/.test(location.hostname)){try{const r=await fetch('/healthz');if(r.ok&&(r.headers.get('content-type')||'').includes('json'))return}catch(_){}
 const n=$('#srv');n.hidden=false;n.textContent='Multiplayer opens soon. Solo and bot battles work right now.'}})();
"""

page('moneyfront-lobby.html', 'Moneyfront Lobby', 'Lobby', body, script, css)

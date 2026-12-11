from shell import page
SK = open('/tmp/claude-0/pages/skins.js').read()

css = r"""
.pay{border:1px solid #2c4236;background:#0d1511;color:#edf1e6;padding:0;max-width:440px;width:calc(100% - 32px);border-radius:4px}.pay::backdrop{background:rgba(3,8,6,.72)}
.pay form{padding:22px;display:grid;gap:14px}.pay h3{margin:0;font:700 20px var(--disp,inherit)}.pay .coins{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pay .coins button{padding:12px;border:1px solid #2c4236;background:transparent;color:inherit;font:600 14px inherit;cursor:pointer;text-align:left;border-radius:3px}.pay .coins button small{display:block;font-weight:400;color:#83958a;font-size:12px}
.pay .coins button[aria-pressed=true]{border-color:#b9f55c;background:rgba(185,245,92,.07)}
.pay .amt{font:700 26px var(--mono,monospace);letter-spacing:-.01em}.pay .addr{font:13px var(--mono,monospace);word-break:break-all;padding:10px;border:1px dashed #3a5446;background:#08100c}
.pay .row2{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.pay .fine{font-size:12.5px;color:#83958a;line-height:1.5;margin:0}.pay a{color:#b9f55c}.pay .st{min-height:20px;font-size:13.5px}
.note{padding:11px 15px;border:1px solid rgba(216,201,160,.3);background:rgba(216,201,160,.05);color:#e9dfc4;font-size:13.5px;margin-bottom:22px;border-radius:3px}
.note b{font:700 10px var(--mono);letter-spacing:.1em;color:var(--ink);background:#d8c9a0;padding:3px 7px;border-radius:2px;margin-right:10px}
.pass{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:0;padding:0;margin-bottom:30px;overflow:hidden}
.pass .l{padding:26px 28px}
.pass .r{padding:26px 28px;background:linear-gradient(160deg,rgba(255,211,77,.1),rgba(185,245,92,.05));border-left:1px solid var(--bd);display:flex;flex-direction:column;gap:10px;justify-content:center}
.pass h2{font-size:36px;margin:0 0 4px}
.pass ul{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:10px}
.pass li{display:flex;gap:10px;align-items:flex-start;color:#d5ddd0}
.pass li::before{content:'';flex:none;width:10px;height:10px;margin-top:6px;background:var(--gold);transform:rotate(45deg)}
.price{font:900 62px/1 var(--display);font-variant-numeric:tabular-nums}
.price small{font:600 16px var(--body);color:var(--mut);margin-left:6px}
.star{color:var(--gold)}
.bgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-bottom:30px}
.bd h3{margin:0 0 4px;font:800 24px var(--display);text-transform:uppercase}
.bd p{margin:0 0 12px;color:var(--mut)}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px}
.chips span{font:600 11.5px var(--mono);padding:4px 8px;border:1px solid var(--bd);background:var(--bg2)}
.chips span.own{opacity:.45;text-decoration:line-through}
.buyrow{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.or{font:600 12px var(--mono);color:var(--mut)}
#say{min-height:22px;margin:0 0 18px;color:var(--lime);font-weight:600}
#say.bad{color:var(--red)}
details{border:1px solid var(--bd);border-radius:3px;padding:12px 16px;margin-bottom:10px;background:var(--card)}
summary{cursor:pointer;font-weight:600}details p{margin:10px 0 0;color:#c6d0c2}
@media(max-width:860px){.pass{grid-template-columns:minmax(0,1fr)}.pass .r{border-left:0;border-top:1px solid var(--bd)}.bgrid{grid-template-columns:minmax(0,1fr)}}
"""

body = r"""
<div class="head"><div><p class="eyebrow">Store</p><h1>Back the <em>front</em></h1><p class="lede">Moneyfront is free. Money buys looks and saves time, never strength: every nation follows the same rules whatever it is wearing.</p></div></div>
<div class="note" id="note" hidden></div>
<dialog class="pay" id="pay"><form method="dialog"><h3 id="pTitle">Pay with crypto</h3><div id="pBody"></div><div class="row2"><button class="btn" value="x" id="pClose">Close</button></div></form></dialog>

<p id="say" role="status"></p>

<section class="card pass" aria-label="Membership">
 <div class="l"><p class="lbl">Membership</p><h2 id="mName">Command Pass</h2><p class="mut" style="margin:0" id="mState">One payment, 30 days. Add more any time.</p><ul id="perks"></ul></div>
 <div class="r"><div class="price" id="mPrice">$4.99<small>/ 30 days</small></div><button class="btn pri" type="button" id="mBuy">Join</button><p class="mut" style="margin:0;font-size:13px">Buying again adds 30 more days.</p></div>
</section>

<h2>Skip the grind</h2>
<p class="mut" style="margin:-4px 0 16px;max-width:70ch">Every set below can be earned with Credits from matches and your Hideout. Paying is only a shortcut.</p>
<div class="bgrid" id="bund"></div>

<h2>Questions</h2>
<details><summary>Does paying make my nation stronger?</summary><p>No. Cosmetics change colours, patterns, trails and hulls. Troops, income, speed and range are the same for everyone, and every cosmetic is checked so it cannot hide a nation on the map.</p></details>
<details><summary>What do members get?</summary><p>The premium season track, 50% more Credits from matches, no ads, and a gold star by their name. Membership never changes anything inside a match.</p></details>
<details><summary>Can I get everything without paying?</summary><p>Yes, except the membership itself. Every cosmetic has a Credits price in the Hideout.</p></details>
<details><summary>Can Credits or cosmetics be cashed out?</summary><p>No. Nothing in Moneyfront has a cash value.</p></details>
"""

script = SK + r"""
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const USD=v=>'$'+v.toFixed(2),CR=n=>n.toLocaleString('en')+' Credits';
let STORE={open:false,test:false,reach:false,paddle:null,crypto:null},PADDLE_READY=false,MYID='';
function say(t,bad){const e=$('#say');e.textContent=t||'';e.classList.toggle('bad',!!bad)}
function paint(){
 $('#mName').innerHTML=esc(MEMBER.name)+(isMember()?' <span class="star" title="Member">&#9733;</span>':'');
 $('#perks').innerHTML=MEMBER.perks.map(p=>'<li>'+esc(p)+'</li>').join('');
 $('#mPrice').firstChild.nodeValue=USD(MEMBER.usd);
 $('#mState').textContent=isMember()?'You are a member until '+new Date(memberUntil()).toLocaleDateString(undefined,{year:'numeric',month:'long',day:'numeric'})+'.':'One payment, 30 days. Add more any time.';
 $('#mBuy').textContent=isMember()?'Add 30 days':'Join';
 const can=STORE.open||STORE.test;$('#mBuy').disabled=!can;
 $('#bund').innerHTML=BUNDLES.map(b=>{const usd=usdOf('bundle',null,b.id),cr=crCost('bundle',null,b.id),done=bundlePrice(b)<=0;
  return'<article class="card bd"><h3>'+esc(b.name)+'</h3><p>'+esc(b.desc)+'</p><div class="chips">'+b.items.map(([c,i])=>'<span class="'+(isOwned(c,i)?'own':'')+'">'+esc(itemOf(c,i).name)+'</span>').join('')+'</div>'+
   (done?'<span class="pill ok">You own this set</span>':'<div class="buyrow"><button class="btn pri" type="button" data-b="'+b.id+'"'+(can?'':' disabled')+'>'+USD(usd)+'</button><span class="or">or '+CR(cr)+' in the <a href="/hideout">Hideout</a></span></div>')+'</article>'}).join('');
 const n=$('#note');
 if(!STORE.reach){n.hidden=false;n.innerHTML='<b>NOT OPEN YET</b>The store needs the game server, which is not online yet. Everything can already be earned with Credits.'}
 else if(STORE.test){n.hidden=false;n.innerHTML='<b>TEST STORE</b>Nothing is charged. Purchases on this server are handed over free so the store can be tried.'}
 else if(!STORE.open){n.hidden=false;n.innerHTML='<b>OPENING SOON</b>Payments are not switched on yet. Everything here can already be earned with Credits in the Hideout.'}
 else n.hidden=true;
 const b=document.querySelector('.bal.cr');if(b)b.textContent=crGet().toLocaleString('en')+' Credits'}
function loadPaddle(){return new Promise((res,rej)=>{if(window.Paddle)return res();const s=document.createElement('script');s.src='https://cdn.paddle.com/paddle/v2/paddle.js';s.onload=res;s.onerror=()=>rej(new Error('Could not load the payment window.'));document.head.appendChild(s)})}
async function paddleOpen(key,label){const P=STORE.paddle,price=P.prices[key];if(!price)return false;
 await loadPaddle();if(!PADDLE_READY){if(P.env!=='production')Paddle.Environment.set('sandbox');Paddle.Initialize({token:P.token,eventCallback:ev=>{if(ev.name==='checkout.completed'){say('Payment received. Adding '+label+'...');let n=0;const t=setInterval(async()=>{n++;try{await mfApi('/me')}catch(_){}paint();if(isMember()||n>12){clearInterval(t);say(label+' added. Thank you.')}},2500)}}});PADDLE_READY=true}
 if(!MYID){const m=await mfApi('/me');MYID=m.id}
 Paddle.Checkout.open({items:[{priceId:price,quantity:1}],customData:{account:MYID},settings:{displayMode:'overlay',theme:'dark',successUrl:location.origin+'/store'}});return true}

let PAYT=0;
function payClose(){clearInterval(PAYT);PAYT=0}
$('#pay').addEventListener('close',payClose);
function openPay(kind,id,label){const d=$('#pay'),B=$('#pBody'),C=STORE.crypto;let coin=C.coins[0].id;$('#pTitle').textContent='Pay for '+label;
 const pick=()=>{B.innerHTML='<p class="fine">Choose a coin. You will get an exact amount and an address. Your '+esc(label)+' is added automatically once the payment is confirmed on the network.</p><div class="coins">'+C.coins.map(c=>'<button type="button" data-c="'+c.id+'" aria-pressed="'+(c.id===coin)+'">'+esc(c.name)+'<small>on '+esc(c.net)+'</small></button>').join('')+'</div><div class="row2"><button class="btn pri" type="button" id="pGo">Continue</button></div><p class="fine">No crypto yet? <a href="'+esc(C.onramp)+'" target="_blank" rel="noopener">Buy some with a card</a> from a third-party service, send it to the address you get next, then come back here.</p>';
  B.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{coin=b.dataset.c;pick()});$('#pGo').onclick=go};
 const go=async()=>{$('#pGo').disabled=true;try{const o=await mfApi('/pay/start',{kind,id:id||null,coin});show(o)}catch(e){B.insertAdjacentHTML('beforeend','<p class="st" style="color:#ff8a7a">'+esc(e.message)+'</p>');$('#pGo').disabled=false}};
 const show=o=>{const sym=o.coin==='usdc'?'USDC':'LTC';B.innerHTML='<p class="fine">Send exactly this amount of '+sym+' on the '+esc(o.net)+' network. The last digits identify your order, so do not round it.</p><div class="amt">'+esc(o.amount)+' '+sym+'</div><div class="addr" id="pAddr">'+esc(o.addr)+'</div><div class="row2"><button class="btn" type="button" id="pCopyA">Copy amount</button><button class="btn" type="button" id="pCopyB">Copy address</button></div><p class="st" id="pSt">Waiting for your payment…</p><p class="fine">This order is open for 2 hours. Crypto payments cannot be reversed, so check the network and the amount before you send. Problems: see the <a href="/terms">terms</a>.</p>';
  const cp=(b,t)=>{$(b).onclick=async()=>{try{await navigator.clipboard.writeText(t);$(b).textContent='Copied'}catch(_){}}};cp('#pCopyA',o.amount);cp('#pCopyB',o.addr);
  payClose();PAYT=setInterval(async()=>{try{const s=await mfApi('/pay/order/'+o.id);if(s.status==='paid'){payClose();$('#pSt').textContent='Payment confirmed. '+label+' added. Thank you.';try{await mfApi('/me')}catch(_){}paint()}else if(s.status==='expired'){payClose();$('#pSt').textContent='This order expired. Close this and start again.'}}catch(_){}},6000)};
 pick();d.showModal()}
async function buyIt(kind,id,label){say('');
 if(STORE.crypto){openPay(kind,id,label);return}
 if(STORE.paddle){try{if(await paddleOpen(kind==='member'?'member':'bundle:'+id,label))return;say('That item is not on sale yet.',true);return}catch(e){say(e.message,true);return}}
const R=await doStoreBuy(kind,null,id);if(R.r){say(R.r,true);return}paint();say(STORE.test?label+' added. This was a test purchase: nothing was charged.':label+' added. Thank you.')}
$('#mBuy').addEventListener('click',()=>buyIt('member',null,MEMBER.name));
$('#bund').addEventListener('click',e=>{const t=e.target.closest('[data-b]');if(t){const b=BUNDLES.find(x=>x.id===t.dataset.b);buyIt('bundle',b.id,b.name)}});
paint();addEventListener('mf-sync',paint);
(async()=>{let ok=false;try{ok=await mfConnect()}catch(_){}
 if(ok){try{const s=await mfApi('/store');STORE={open:!!s.open,test:!!s.test,reach:true,paddle:s.paddle||null,crypto:s.crypto||null}}catch(_){}}paint()})();
"""

page('moneyfront-store.html', 'Moneyfront Store', 'Store', body, script, css)

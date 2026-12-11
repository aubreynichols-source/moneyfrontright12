from shell import page

lcss = r"""
.ctl{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:16px}
.ctl input{max-width:240px}
tr.me td{background:rgba(185,245,92,.07)}
tr.me td:first-child{box-shadow:inset 3px 0 0 var(--lime)}
.rk{font:800 18px var(--display)}
.rk.r1{color:var(--gold)}
.lv{display:inline-block;min-width:34px;text-align:center;font:700 12px var(--mono);padding:3px 7px;border:1px solid var(--bd);border-radius:2px;color:var(--lime)}
.empty{padding:44px 22px;text-align:center}
.empty h2{margin-bottom:8px}
.empty p{color:var(--mut);margin:0 auto 18px;max-width:46ch}
"""

lbody = r"""
<div class="head"><div><p class="eyebrow">Season 1</p><h1>The <em>leaderboard</em></h1><p class="lede">Ranked by season XP. Every finished match counts, solo or multiplayer, and XP is the same for everyone: cosmetics never add to it.</p></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn pri" href="/game">Play a match</a></div></div>
<div class="ctl"><input id="q" type="text" placeholder="Find a player" aria-label="Find a player" autocomplete="off"><span class="mut" id="count" style="font-size:13px"></span></div>
<div id="board"><section class="card empty"><h2>Loading the standings</h2><p>One moment.</p></section></div>
"""

lscript = r"""
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let ROWS=[],ME='';
function empty(h,p,btn){$('#board').innerHTML='<section class="card empty"><h2>'+h+'</h2><p>'+p+'</p>'+(btn?'<a class="btn pri" href="/game">Play a match</a>':'')+'</section>';$('#count').textContent=''}
function draw(){const q=$('#q').value.trim().toLowerCase(),rows=ROWS.filter(r=>!q||r.name.toLowerCase().includes(q));
 if(!ROWS.length){empty('No ranked players yet','Finish one match and the first line on this board is yours.',true);return}
 $('#count').textContent=rows.length+' of '+ROWS.length+' players';
 $('#board').innerHTML='<div class="tw"><table><thead><tr><th>#</th><th>Player</th><th class="r">Level</th><th class="r">Season XP</th><th class="r">Matches</th></tr></thead><tbody>'+
  rows.map(r=>'<tr class="'+(r.id===ME?'me':'')+'"><td><span class="rk'+(r.rank===1?' r1':'')+'">'+r.rank+'</span></td><td>'+esc(r.name)+(r.member?' <span style="color:var(--gold)" title="Member">&#9733;</span>':'')+(r.id===ME?' <span class="pill ok">You</span>':'')+'</td><td class="r"><span class="lv">'+r.level+'</span></td><td class="r mono">'+r.xp.toLocaleString('en')+'</td><td class="r mono">'+r.matches+'</td></tr>').join('')+'</tbody></table></div>'}
$('#q').addEventListener('input',draw);
(async()=>{const base=window.MF_SERVER||'';
 try{const r=await fetch(base+'/api/leaderboard');if(!r.ok||!(r.headers.get('content-type')||'').includes('json'))throw 0;const j=await r.json();ROWS=j.rows||[];
  try{const t=localStorage.getItem('mf_acct');if(t){const m=await fetch(base+'/api/me',{headers:{authorization:'Bearer '+t}});if(m.ok)ME=(await m.json()).id||''}}catch(_){}
  draw()}
 catch(_){empty('Standings open with the game server','The leaderboard is kept on the Moneyfront game server, which is not online yet. Solo matches already save your XP on this device.',true)}})();
"""

page('moneyfront-leaderboard.html', 'Moneyfront Leaderboard', 'Leaderboard', lbody, lscript, lcss)

# ---------------- Terms, fair play, privacy, FAQ (free edition) ----------------
tcss = r"""
.doc{display:grid;grid-template-columns:200px minmax(0,1fr);gap:40px;align-items:start}
.toc{position:sticky;top:84px;display:grid;gap:2px;font-size:14px}
.toc a{padding:7px 10px;color:var(--mut);text-decoration:none;border-left:2px solid var(--bd)}
.toc a:hover{color:var(--fg);border-left-color:var(--lime)}
.doc section{padding-bottom:26px;margin-bottom:26px;border-bottom:1px solid var(--bd);max-width:74ch}
.doc section:last-child{border-bottom:0}
.doc p,.doc li{color:#c6d0c2}
.doc li{margin-bottom:6px}
.draft{padding:12px 16px;border:1px solid rgba(255,138,122,.4);border-radius:3px;background:rgba(255,138,122,.05);color:#f0cfc8;font-size:13.5px;margin-bottom:26px}
details{border:1px solid var(--bd);border-radius:3px;padding:12px 16px;margin-bottom:10px;background:var(--card)}
summary{cursor:pointer;font-weight:600}
details p{margin:10px 0 0}
@media(max-width:820px){.doc{grid-template-columns:minmax(0,1fr)}.toc{position:static;grid-auto-flow:column;overflow-x:auto;white-space:nowrap}}
"""

tbody = r"""
<div class="head"><div><p class="eyebrow">Rules</p><h1>Terms, fair play <em>&amp; FAQ</em></h1><p class="lede">Plain-language rules for playing Moneyfront. The game is free and nothing in it can be cashed out.</p></div></div>
<div class="draft"><b>Draft for legal review.</b> This text sets out how Moneyfront intends to work. It is not legal advice, and a lawyer should review it before the site takes payments or shows ads.</div>
<div class="doc">
<nav class="toc" aria-label="On this page"><a href="#tos">Terms of service</a><a href="#buy">Purchases</a><a href="#fair">Fair play</a><a href="#privacy">Privacy &amp; ads</a><a href="#faq">FAQ</a></nav>
<div>
<section id="tos"><h2>Terms of service</h2>
<p>By playing Moneyfront you agree to these terms. Moneyfront is a free strategy game. Match results depend on what players do; the map, the starting spots and the AI nations are generated the same way for every player in a match.</p>
<ul><li>You may play as a guest. Guest progress is kept on this device and on the game server under an anonymous account.</li><li>We may suspend accounts that break the fair-play rules below.</li><li>We may change these terms. Changes apply to matches started after they are posted.</li><li>The game is provided as it is, without a promise that it will always be available.</li></ul></section>
<section id="buy"><h2>Purchases</h2>
<ul><li><b>Gold</b> is match money. It exists only inside one match and resets when the match ends.</li><li><b>Credits</b> are earned by playing and by your Hideout. They buy cosmetics. They cannot be bought, sold, transferred or exchanged for money.</li><li><b>Cosmetics</b> change how your nation looks: territory skins, borders, colours, missile trails, explosions and fleets. They never change troop counts, income, speed or any other rule of the game, and every one is checked so it cannot hide a nation on the map.</li><li>Payments are handled by Paddle, which is the seller of record and collects any sales tax. The price and what you get are shown before you pay.</li><li><b>Membership</b> (Command Pass) is a one-time payment for 30 days. It does not renew by itself; pay again to add 30 more days.</li><li><b>Payments</b> are made in crypto (USDC on Solana or Litecoin), sent from your own wallet. Blockchain payments cannot be reversed or charged back, so check the amount and network before you send. If something goes wrong, such as an underpayment or a payment that was not credited, contact us within 14 days with your transaction id and we will put it right.</li><li>Nothing in Moneyfront has a cash value, and nothing can be cashed out.</li></ul></section>
<section id="fair"><h2>Fair play</h2>
<p>These are not allowed:</p>
<ul><li>Bots, scripts, macros or modified clients.</li><li>Running more than one account in the same match, or teaming with your own second account.</li><li>Exploiting a bug instead of reporting it.</li><li>Harassment, hate speech or offensive names.</li></ul>
<p>Every multiplayer match is locked to a secret seed before it starts and can be replayed afterwards. The <a href="/fair">provably fair</a> page explains how to check a match yourself.</p></section>
<section id="privacy"><h2>Privacy &amp; ads</h2>
<ul><li>We store an anonymous account id, your display name, your progress (Credits, XP, cosmetics, Hideout), and a record of multiplayer matches you played.</li><li>We keep short-lived server logs with IP addresses to stop abuse.</li><li>If you sign in with email, the sign-in provider handles your email address; we receive an account id.</li><li>The site may show ads. Ad partners may use cookies; where the law requires it, you will be asked for consent first.</li><li>To have your account and its data deleted, contact us with your account id from the Profile page.</li></ul></section>
<section id="faq"><h2>FAQ</h2>
<details><summary>Is Moneyfront free?</summary><p>Yes. Every match is free, and Credits for cosmetics are earned by playing.</p></details>
<details><summary>Can I win or cash out money?</summary><p>No. Nothing in the game has a cash value and nothing can be cashed out.</p></details>
<details><summary>Do cosmetics make me stronger?</summary><p>No. They only change how things look. A check runs on every skin and colour to make sure none of them is harder to see on the map.</p></details>
<details><summary>How do I know a multiplayer match was fair?</summary><p>The server commits to a secret seed before the match and reveals it at the end, together with every command. Anyone can replay the match and compare. See the provably fair page.</p></details>
<details><summary>Will my maps be shared?</summary><p>Maps you build are saved on your device today. A community map list is planned.</p></details>
</section>
</div></div>
"""
page('moneyfront-terms.html', 'Moneyfront Terms', '', tbody, '', tcss)

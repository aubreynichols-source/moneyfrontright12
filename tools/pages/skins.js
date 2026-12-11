// ---- Moneyfront cosmetics: catalog + drawing helpers (shared by the Hideout page and the game) ----
const SKINS={
 territory:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Solid nation colour.'},
  {id:'stripes',name:'Warpaint',price:.05,tier:'Common',desc:'Bold chevrons marching across your land.'},
  {id:'checker',name:'Flagstone',price:.05,tier:'Common',desc:'Hand-laid paving, every stone a slightly different shade.'},
  {id:'grid',name:'Survey Grid',price:.08,tier:'Rare',desc:'Fine map grid with heavy section lines and lit survey points.'},
  {id:'carbon',name:'Carbon Weave',price:.1,tier:'Rare',desc:'Twill-woven carbon fibre with a satin sheen.'},
  {id:'scales',name:'Dragon Scale',price:.1,tier:'Rare',desc:'Overlapping armoured scales.'},
  {id:'camo',name:'Digital Camo',price:.12,tier:'Rare',desc:'Pixel camouflage in three shades of your own colour. It never blends into the map.'},
  {id:'topo',name:'Topographic',price:.15,tier:'Epic',desc:'Contour lines that follow the real terrain.'},
  {id:'circuit',name:'Circuitry',price:.2,tier:'Epic',desc:'Glowing circuit traces and solder points.'},
  {id:'ripple',name:'Shockwave',price:.15,tier:'Epic',desc:'Rings rippling out across your territory.'},
  {id:'stars',name:'Starfield',price:.18,tier:'Epic',desc:'A night sky in your colour, scattered with stars.'},
  {id:'gold',name:'Gold Rush',price:.5,tier:'Legendary',desc:'Veins of gold and glittering flecks running through your colour.'},
  {id:'hex',name:'Honeycomb',price:.05,tier:'Common',desc:'Hexagonal cells, each a slightly different shade.'},
  {id:'brick',name:'Brickwork',price:.05,tier:'Common',desc:'Courses of brick with dark mortar lines.'},
  {id:'pinstripe',name:'Pinstripe',price:.05,tier:'Common',desc:'Fine tailored stripes with a bright thread.'},
  {id:'dots',name:'Halftone',price:.06,tier:'Common',desc:'Print dots that swell and shrink across the land.'},
  {id:'weave',name:'Basketweave',price:.06,tier:'Common',desc:'Over-and-under woven bands.'},
  {id:'hatch',name:'Engraved',price:.08,tier:'Rare',desc:'Cross-hatching like an old banknote.'},
  {id:'plaid',name:'Tartan',price:.08,tier:'Rare',desc:'Crossing bands with a pale thread through them.'},
  {id:'herring',name:'Herringbone',price:.08,tier:'Rare',desc:'Zigzag twill in alternating blocks.'},
  {id:'mosaic',name:'Mosaic',price:.1,tier:'Rare',desc:'Hundreds of small tiles set in dark grout.'},
  {id:'timber',name:'Timber',price:.1,tier:'Rare',desc:'Planks with a wandering grain.'},
  {id:'waves',name:'Tidelines',price:.1,tier:'Rare',desc:'Rolling bands like water marks on sand.'},
  {id:'tiger',name:'Tiger Stripe',price:.15,tier:'Epic',desc:'Bold organic stripes that never repeat.'},
  {id:'leopard',name:'Leopard',price:.15,tier:'Epic',desc:'Rosettes with a soft centre.'},
  {id:'blueprint',name:'Blueprint',price:.15,tier:'Epic',desc:'Drafting grid in white ink with dashed diagonals.'},
  {id:'wire',name:'Wireframe',price:.15,tier:'Epic',desc:'A lit triangle mesh with bright nodes.'},
  {id:'frost',name:'Permafrost',price:.18,tier:'Epic',desc:'Ice crystals with glints of white.'},
  {id:'radar',name:'Radar Sweep',price:.2,tier:'Epic',desc:'Range rings, bearing lines and a sweeping beam.'},
  {id:'glitch',name:'Glitch',price:.2,tier:'Epic',desc:'Torn scan lines with red and cyan fringes.'},
  {id:'marble',name:'Marble',price:.4,tier:'Legendary',desc:'Polished stone with dark veins.'},
  {id:'magma',name:'Magma',price:.5,tier:'Legendary',desc:'Cooling crust split by glowing cracks.'},
  {id:'hazard',name:'Hazard',price:null,season:1,tier:'Season',desc:'Warning stripes in your colour, edged with yellow tape.'},
  {id:'aurora',name:'Aurora',price:null,season:1,tier:'Season',desc:'Flowing bands of light.'},
 ],
 border:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Dark ink outline.'},
  {id:'white',name:'Chalk',price:.03,tier:'Common',desc:'Crisp white edge.'},
  {id:'frost',name:'Frostline',price:.06,tier:'Rare',desc:'Icy blue rim.'},
  {id:'neon',name:'Neon',price:.1,tier:'Epic',desc:'Bright glow in your colour.'},
  {id:'gold',name:'Gilded',price:.25,tier:'Legendary',desc:'Solid gold frontier.'},
  {id:'ember',name:'Ember',price:null,season:1,tier:'Season',desc:'Glowing orange edge.'},
 ],
 trail:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Orange exhaust.'},
  {id:'fire',name:'Inferno',price:.05,tier:'Common',desc:'Deep red flame.'},
  {id:'plasma',name:'Plasma',price:.08,tier:'Rare',desc:'Electric blue plume.'},
  {id:'toxic',name:'Toxic',price:.08,tier:'Rare',desc:'Radioactive green.'},
  {id:'royal',name:'Royal',price:.2,tier:'Epic',desc:'Golden comet tail.'},
  {id:'rainbow',name:'Prism',price:.3,tier:'Legendary',desc:'Full-spectrum trail.'},
  {id:'stinger',name:'Stinger',price:.06,tier:'Common',desc:'Slim white missile with a yellow band and thick white smoke.'},
  {id:'shark',name:'Sharkmouth',price:.08,tier:'Rare',desc:'Grey missile with painted teeth and a clean grey trail.'},
  {id:'pixel',name:'8-Bit',price:.1,tier:'Rare',desc:'A blocky missile leaving a trail of squares.'},
  {id:'viper',name:'Viper',price:.12,tier:'Rare',desc:'Green missile with a twin corkscrew trail.'},
  {id:'ember',name:'Ember',price:.12,tier:'Rare',desc:'Black missile shedding orange sparks.'},
  {id:'frostbite',name:'Frostbite',price:.15,tier:'Epic',desc:'Ice-blue missile that leaves glinting crystals.'},
  {id:'phantom',name:'Phantom',price:.18,tier:'Epic',desc:'Matte grey missile with fading purple afterimages.'},
  {id:'ion',name:'Ion Lance',price:.2,tier:'Epic',desc:'Dark missile riding a thin cyan beam with pulse rings.'},
  {id:'confetti',name:'Party Popper',price:.25,tier:'Epic',desc:'Striped missile throwing confetti.'},
  {id:'sunlance',name:'Sunlance',price:.4,tier:'Legendary',desc:'A golden dart with a long tapering blade of light.'},
  {id:'comet',name:'Comet',price:null,season:1,tier:'Season',desc:'Icy white comet tail.'},
 ],
 blast:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Fireball.'},
  {id:'plasma',name:'Plasma Burst',price:.08,tier:'Rare',desc:'Blue energy shockwave.'},
  {id:'toxic',name:'Toxic Cloud',price:.08,tier:'Rare',desc:'Green fallout.'},
  {id:'void',name:'Void',price:.15,tier:'Epic',desc:'Purple implosion.'},
  {id:'gold',name:'Midas',price:.3,tier:'Legendary',desc:'Golden blast that sparkles.'},
  {id:'nova',name:'Nova',price:null,season:1,tier:'Season',desc:'White-hot pink flash.'},
 ],
 boat:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Your nation colour.'},
  {id:'ivory',name:'Ivory',price:.05,tier:'Common',desc:'Bone-white hulls with your colour on the deck band.'},
  {id:'stealth',name:'Gunmetal',price:.1,tier:'Rare',desc:'Brushed steel hulls with your colour on the deck band.'},
  {id:'gold',name:'Treasure Fleet',price:.2,tier:'Epic',desc:'Gold-plated boats and warships.'},
  {id:'tan',name:'Desert Tan',price:.05,tier:'Common',desc:'Sand-coloured hulls.'},
  {id:'olive',name:'Olive Drab',price:.05,tier:'Common',desc:'Army green hulls.'},
  {id:'rescue',name:'Rescue Orange',price:.06,tier:'Common',desc:'Coastguard orange hulls.'},
  {id:'rust',name:'Rustbucket',price:.08,tier:'Rare',desc:'Weathered red-brown hulls.'},
  {id:'hivis',name:'Hi-Vis',price:.08,tier:'Rare',desc:'Safety-yellow hulls with black chevrons.'},
  {id:'flamingo',name:'Flamingo',price:.1,tier:'Rare',desc:'Pink hulls.'},
  {id:'copper',name:'Copper',price:.12,tier:'Epic',desc:'Burnished copper hulls.'},
  {id:'tiger',name:'Tiger Shark',price:.15,tier:'Epic',desc:'Orange hulls with black tiger stripes.'},
  {id:'dazzle',name:'Dazzle',price:.2,tier:'Epic',desc:'Black-and-white razzle-dazzle stripes from the 1910s.'},
  {id:'crimson',name:'Crimson Fleet',price:null,season:1,tier:'Season',desc:'Deep red hulls.'},
 ],
 drone:[
  {id:'classic',name:'Classic',price:0,tier:'Standard',desc:'Wings in your nation colour.'},
  {id:'arctic',name:'Arctic',price:.05,tier:'Common',desc:'White wings.'},
  {id:'raven',name:'Raven',price:.06,tier:'Common',desc:'Black wings.'},
  {id:'woodland',name:'Woodland',price:.08,tier:'Rare',desc:'Olive wings with dark blotches.'},
  {id:'hornet',name:'Hornet',price:.1,tier:'Rare',desc:'Yellow wings with black bands.'},
  {id:'sunset',name:'Sunset',price:.12,tier:'Epic',desc:'Wings fading from orange to magenta.'},
  {id:'chrome',name:'Chrome',price:.15,tier:'Epic',desc:'Polished metal with a bright streak.'},
  {id:'redtail',name:'Red Tail',price:.18,tier:'Epic',desc:'Silver wings, red tips and a red tail.'},
  {id:'gold',name:'Gilded Wing',price:.3,tier:'Legendary',desc:'Gold wings with a dark leading edge.'},
 ],
 color:[
  {id:'#00a2ff',name:'Azure',price:0,tier:'Standard',desc:'Bright sky blue. Stands out from water.'},
  {id:'#e6194b',name:'Scarlet',price:0,tier:'Standard',desc:'Nation colour.'},
  {id:'#00d68f',name:'Jade',price:0,tier:'Standard',desc:'Cool mint green. Stands out from grassland.'},
  {id:'#f58231',name:'Tangerine',price:0,tier:'Standard',desc:'Nation colour.'},
  {id:'#ffe119',name:'Sun',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#46e0e0',name:'Glacier',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#911eb4',name:'Royal Purple',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#f032e6',name:'Orchid',price:.02,tier:'Common',desc:'Nation colour.'},
  {id:'#7b1e3a',name:'Wine',price:.02,tier:'Common',desc:'Deep burgundy.'},
  {id:'#b9f55c',name:'Signal Lime',price:.03,tier:'Rare',desc:'Nation colour.'},
  {id:'#c4a6ff',name:'Lavender',price:.04,tier:'Rare',desc:'Pale violet. Readable on snow.'},
  {id:'#1c1f24',name:'Obsidian',price:.05,tier:'Epic',desc:'Nation colour.'},
  {id:'#7c4dff',name:'Ultraviolet',price:null,season:1,tier:'Season',desc:'Electric violet.'},
  {id:'#ff3d81',name:'Neon Rose',price:null,season:1,tier:'Season',desc:'Nation colour.'},
  {id:'#c9a227',name:'Bullion',price:null,season:1,tier:'Season',desc:'Nation colour.'},
 ],
};
const SKIN_CATS=[['territory','Territory'],['border','Borders'],['trail','Missiles'],['blast','Explosions'],['boat','Fleet'],['drone','Drones']];
const TIER_COL={Standard:'#83958a',Common:'#cfd8cc',Rare:'#5fb3e8',Epic:'#b49cff',Legendary:'#ffd34d',Season:'#ff8a5c'};
// ---- Ownership, prices, weekly shelf, bundles, season pass ----
// Prototype: ownership, balance and XP live in this browser. At launch the server is the source of truth.
const PASS={season:1,name:'Frontline',tiers:30,xpPer:400,price:.4,
 free:{2:['color','#7c4dff'],6:['border','white'],12:['border','ember'],18:['trail','comet'],24:['blast','nova'],30:['territory','stripes']},
 prem:{1:['boat','crimson'],4:['territory','hazard'],7:['color','#ff3d81'],10:['trail','fire'],14:['blast','void'],17:['color','#c9a227'],20:['territory','topo'],23:['border','neon'],26:['boat','stealth'],30:['territory','aurora']}};
const BUNDLES=[
 {id:'midas',name:'Midas Collection',off:.32,desc:'Everything gold.',items:[['territory','gold'],['border','gold'],['trail','royal'],['blast','gold'],['boat','gold']]},
 {id:'plasma',name:'Plasma Ops',off:.3,desc:'Electric blue from border to blast.',items:[['territory','circuit'],['border','frost'],['trail','plasma'],['blast','plasma']]},
 {id:'fallout',name:'Fallout',off:.3,desc:'Camouflage and radioactive green.',items:[['territory','camo'],['border','neon'],['trail','toxic'],['blast','toxic']]},
 {id:'ghost',name:'Ghost Fleet',off:.3,desc:'Matte black and a void blast.',items:[['territory','carbon'],['border','white'],['boat','stealth'],['blast','void']]},
];
const SHOP_CATS=[...SKIN_CATS,['color','Colours']];
function lsGet(k,d){try{const v=localStorage.getItem(k);return v===null?d:v}catch(_){return d}}
function lsSet(k,v){try{localStorage.setItem(k,v)}catch(_){}}
function ownLoad(){let o={};try{o=JSON.parse(lsGet('mf_owned','{}'))||{}}catch(_){}return o}
function ownAdd(cat,id){const o=ownLoad();o[cat]=o[cat]||[];if(!o[cat].includes(id))o[cat].push(id);lsSet('mf_owned',JSON.stringify(o))}
function itemOf(cat,id){return(SKINS[cat]||[]).find(s=>s.id===id)}
function xpGet(){return Math.max(0,+lsGet('mf_xp','0')||0)}
function passLevel(){return Math.min(PASS.tiers,Math.floor(xpGet()/PASS.xpPer))}
function passPremium(){return ownLoad().pass===PASS.season||isMember()}
function passTierOf(cat,id){for(const tr of ['free','prem'])for(const k in PASS[tr]){const r=PASS[tr][k];if(r[0]===cat&&r[1]===id)return{track:tr,tier:+k}}return null}
function isOwned(cat,id){const it=itemOf(cat,id);if(!it)return false;if(it.price===0)return true;const o=ownLoad();if((o[cat]||[]).includes(id))return true;
 const lv=passLevel(),pr=o.pass===PASS.season||isMember();for(const tr of ['free','prem']){if(tr==='prem'&&!pr)continue;for(const k in PASS[tr]){const r=PASS[tr][k];if(+k<=lv&&r[0]===cat&&r[1]===id)return true}}return false}
function balGet(){return Math.max(0,Math.round((+lsGet('mf_bal','0')||0)*1000)/1000)}
function balSet(v){lsSet('mf_bal',String(Math.round(v*1000)/1000))}
function weekNo(now){return Math.floor(((now||Date.now())/864e5+3)/7)}
function weekEnds(now){return((weekNo(now)+1)*7-3)*864e5}
function featured(now){let a=weekNo(now)*2654435761>>>0;const rnd=()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296};
 const pool=[];for(const[k]of SHOP_CATS)for(const s of SKINS[k])if(s.price>0)pool.push([k,s.id]);for(let i=pool.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[pool[i],pool[j]]=[pool[j],pool[i]]}
 const out=[],seen=new Set();for(const p of pool){if(seen.has(p[0])&&out.length<SHOP_CATS.length)continue;seen.add(p[0]);out.push(p);if(out.length===4)break}return out}
const FEATURE_OFF=.2;
function isFeatured(cat,id){return featured().some(f=>f[0]===cat&&f[1]===id)}
function priceOf(cat,id){const it=itemOf(cat,id);if(!it||it.price==null)return null;return isFeatured(cat,id)?Math.round(it.price*(1-FEATURE_OFF)*1000)/1000:it.price}
function bundleBase(b){let s=0;for(const[c,i]of b.items)if(!isOwned(c,i))s+=itemOf(c,i).price;return s}
function bundlePrice(b){return Math.round(bundleBase(b)*(1-b.off)*100)/100}
function bundleFull(b){return b.items.reduce((a,[c,i])=>a+itemOf(c,i).price,0)}
// ---- Credits: the earned currency. Made by your hideout and by playing matches; never bought. ----
// SOL is the premium currency. Cheaper cosmetics can be bought with either; the rest are SOL only.
const CR_PER_SOL=50000,CR_MAX_SOL=.05;
// Steam edition: no SOL anywhere. Everything is bought with Credits earned by playing.
const STEAM_ED=typeof window!=='undefined'&&(window.MF_EDITION||'web')!=='web'; // true on every edition without SOL (the free web site and Steam)
function crGet(){return Math.max(0,Math.floor(+lsGet('mf_cr','0')||0))}
function crSet(v){lsSet('mf_cr',String(Math.max(0,Math.floor(v))))}
function crPrice(cat,id){const it=itemOf(cat,id);if(!it||!it.price||(!STEAM_ED&&it.price>CR_MAX_SOL))return null;return Math.round(priceOf(cat,id)*CR_PER_SOL/50)*50}
const FARM={
 mint:{name:'Miners',what:'Racks of mining rigs that make Credits around the clock, even while you are away.',max:10,val:[0,20,32,46,62,80,100,125,155,190,230],unit:l=>FARM.mint.val[l]+' / hour',cost:l=>Math.round(300*Math.pow(1.7,l-1)/50)*50},
 vault:{name:'Vault',what:'Holds what the miners make until you collect. When it is full, the miners stop.',max:10,val:[0,8,10,12,16,20,24,30,36,42,48],unit:l=>FARM.vault.val[l]+' hours of output',cost:l=>Math.round(200*Math.pow(1.6,l-1)/50)*50},
 relay:{name:'Relay',what:'The radio that reports your matches. Pays Credits for every match you finish; each level adds 20% or more, up to triple at the top.',max:10,val:[0,0,20,40,60,80,100,125,150,175,200],unit:l=>'+'+FARM.relay.val[l]+'% match Credits',cost:l=>Math.round(250*Math.pow(1.65,l-1)/50)*50},
};
const BOOST={price:.05,hours:24,mult:2};
function farmLoad(){let f=null;try{f=JSON.parse(lsGet('mf_farm','null'))}catch(_){}
 if(!f||typeof f!=='object'){f={mint:1,vault:1,relay:1,last:Date.now(),boost:0};lsSet('mf_farm',JSON.stringify(f))}
 for(const k in FARM)f[k]=Math.max(1,Math.min(FARM[k].max,f[k]|0));f.last=Math.min(Date.now(),+f.last||Date.now());f.boost=+f.boost||0;return f}
function farmSave(f){lsSet('mf_farm',JSON.stringify(f))}
function farmRate(f){return FARM.mint.val[f.mint]}
function farmCap(f){return FARM.mint.val[f.mint]*FARM.vault.val[f.vault]}
function farmPending(f,now){now=now||Date.now();const h=Math.max(0,now-f.last)/36e5,bh=Math.max(0,Math.min(now,f.boost)-f.last)/36e5;return Math.min(farmCap(f),Math.floor(farmRate(f)*(h+bh*(BOOST.mult-1))))}
function farmCollect(){const f=farmLoad(),n=farmPending(f);if(n<1)return 0;crSet(crGet()+n);f.last=Date.now();farmSave(f);return n}
function farmUpgrade(k){const f=farmLoad(),m=FARM[k];if(!m)return'Unknown room.';if(f[k]>=m.max)return m.name+' is at its top level.';const c=m.cost(f[k]),have=crGet();if(have<c)return'You need '+c.toLocaleString()+' Credits and have '+have.toLocaleString()+'.';
 const pend=farmPending(f);crSet(have-c+pend);f.last=Date.now();f[k]++;farmSave(f);return''}
function farmBoost(){if(STEAM_ED)return'Not available.';const f=farmLoad(),bal=balGet();if(f.boost>Date.now())return'A boost is already running.';if(bal+1e-9<BOOST.price)return'Not enough SOL: a boost costs '+BOOST.price+' SOL.';
 const pend=farmPending(f);crSet(crGet()+pend);f.last=Date.now();f.boost=Date.now()+BOOST.hours*36e5;farmSave(f);balSet(bal-BOOST.price);return''}
function matchCredits(xp){const f=farmLoad();return Math.round(xp*.5*(1+FARM.relay.val[f.relay]/100)*(isMember()?MEMBER.credits:1))}
function crCost(kind,cat,id){if(kind==='item')return crPrice(cat,id);if(!STEAM_ED)return null;if(kind==='bundle'){const b=BUNDLES.find(x=>x.id===id);return b?Math.round(bundlePrice(b)*CR_PER_SOL/50)*50:null}return kind==='pass'?Math.round(PASS.price*CR_PER_SOL):null}
function buy(kind,cat,id,cur){if(STEAM_ED)cur='cr';// returns '' on success or a reason. cur 'cr' pays with Credits (items only)
 let cost,give;
 if(kind==='item'){if(isOwned(cat,id))return 'You already own this.';cost=priceOf(cat,id);if(cost==null)return 'Season pass reward: not for sale.';give=()=>ownAdd(cat,id)}
 else if(kind==='bundle'){const b=BUNDLES.find(x=>x.id===id);if(!b)return 'Unknown bundle.';cost=bundlePrice(b);if(cost<=0)return 'You already own everything in this bundle.';give=()=>{for(const[c,i]of b.items)ownAdd(c,i)}}
 else if(kind==='pass'){if(passPremium())return 'You already have the premium pass.';cost=PASS.price;give=()=>{const o=ownLoad();o.pass=PASS.season;lsSet('mf_owned',JSON.stringify(o))}}
 else return 'Unknown purchase.';
 if(cur==='cr'){const c=crCost(kind,cat,id);if(c==null)return 'This one is SOL only.';const have=crGet();if(have<c)return 'Not enough Credits: you need '+c.toLocaleString()+' and have '+have.toLocaleString()+'.';crSet(have-c);cost=c}
 else{const bal=balGet();if(bal+1e-9<cost)return 'Not enough SOL: you need '+cost+' SOL and have '+bal+'.';balSet(bal-cost)}
 give();
 let log=[];try{log=JSON.parse(lsGet('mf_purchases','[]'))}catch(_){}log.unshift({kind,cat,id,cost,cur:cur==='cr'?'cr':'sol',t:Date.now()});lsSet('mf_purchases',JSON.stringify(log.slice(0,100)));
 return '';
}
// ---- Membership and money prices (the free web site). Money buys looks and time, never strength. ----
// A membership runs for MEMBER.days and stacks if bought again. The server is the only thing that sets mf_member.
const MEMBER={name:'Command Pass',usd:4.99,days:30,credits:1.5,
 perks:['The premium season track: 10 extra cosmetics as you level up','50% more Credits from every match','No ads','A gold star by your name on your profile and the leaderboard']};
function memberUntil(){return Math.max(0,+lsGet('mf_member','0')||0)}
function isMember(now){return memberUntil()>(now||Date.now())}
// what a cosmetic costs in money: a shortcut past earning it with Credits. Null when it is not for sale (pass rewards, things already owned).
function usdOf(kind,cat,id){let sol=null;if(kind==='member')return MEMBER.usd;if(kind==='item'){if(isOwned(cat,id))return null;sol=priceOf(cat,id)}else if(kind==='bundle'){const b=BUNDLES.find(x=>x.id===id);sol=b?bundlePrice(b):null}
 if(!sol||sol<=0)return null;return Math.max(.99,Math.ceil(sol*20)-.01)}
// hand over something that was paid for with money. Returns '' or a reason.
function grantPaid(kind,cat,id){
 if(kind==='member'){lsSet('mf_member',String(Math.max(Date.now(),memberUntil())+MEMBER.days*864e5));return''}
 if(kind==='item'){if(!itemOf(cat,id))return'Unknown item.';if(isOwned(cat,id))return'You already own this.';if(priceOf(cat,id)==null)return'Season pass reward: not for sale.';ownAdd(cat,id);return''}
 if(kind==='bundle'){const b=BUNDLES.find(x=>x.id===id);if(!b)return'Unknown bundle.';if(bundlePrice(b)<=0)return'You already own everything in this bundle.';for(const[c,i]of b.items)ownAdd(c,i);return''}
 return'Unknown purchase.'}
function skinLoad(){let e={};try{e=JSON.parse(localStorage.getItem('mf_equip')||'{}')}catch(_){}for(const[k]of SKIN_CATS)if(!SKINS[k].some(s=>s.id===e[k])||!isOwned(k,e[k]))e[k]='classic';return e}
function colorLoad(){const c=lsGet('mf_color','#00a2ff');return isOwned('color',c)?c:'#00a2ff'}
function skinSave(e){try{localStorage.setItem('mf_equip',JSON.stringify(e))}catch(_){}}
function skinHash(x,y){let h=(x*374761393+y*668265263)|0;h=(h^(h>>>13))*1274126177|0;return((h^(h>>>16))>>>0)/4294967296}
// Fairness rule for every territory skin: it is a pattern in shades of the nation's own colour.
// It may lighten, darken, or add a small accent, but the land must still read as that nation at a glance,
// and no skin may look like terrain or like another nation. tools/check-cosmetics.js enforces this.
// brightness/colour for one territory cell; base = [r,g,b]; returns [r,g,b]
function skinCell(id,x,y,base,el){
 let [r,g,b]=base,k=1;
 const tint=(t,R,G,B)=>{r+=(R-r)*t;g+=(G-g)*t;b+=(B-b)*t};
 switch(id){
  case 'stripes':{const u=(x+Math.abs((y%16)-8))>>2;k=u&1?1.05:.74;if(((x+Math.abs((y%16)-8))&3)===0)k*=.9;break}
  case 'checker':{const row=y>>2,ox=(row&1)*3,bx=(x+ox)%6,by=y&3;k=(bx===0||by===0)?.66:.93+skinHash(((x+ox)/6)|0,row)*.2;break}
  case 'grid':{const M=x%12===0||y%12===0,m=x%4===0||y%4===0;k=M?.56:m?.86:1.03;if(x%12===0&&y%12===0){tint(.7,255,255,255);k=1}break}
  case 'carbon':{const a=((x+2*y)&7)<4;k=a?((x&1)?1.1:.95):((y&1)?.78:.66);break}
  case 'scales':{const ry=y%6,row=(y/6)|0,cx=((x+(row&1)*5)%10)-5,d=cx*cx+(ry-6)*(ry-6);k=d>=30&&d<43?.56:1.1-ry*.05;break}
  case 'camo':{const n=skinHash((x/3)|0,(y/3)|0)*.9+Math.sin(x*.07+Math.sin(y*.05)*2)*.5+Math.sin(y*.09)*.3;k=n>.95?1.16:n>.35?.9:.66;break}
  case 'topo':{const e=el===undefined?(Math.sin(x*.09)+Math.cos(y*.08))*.5:el,f=(e*36)%1;k=f<.14?.55:.9+Math.min(1,Math.max(0,e))*.2;break}
  case 'circuit':{const tr=(x%8===0&&y%3!==0)||(y%8===0&&x%3!==0),node=(x%8===0&&y%8===0)||(x%8===4&&y%8===4);if(node)tint(.85,255,255,255);else if(tr)tint(.42,255,255,255);else k=.8;break}
  case 'ripple':{const dx=(x%64)-32,dy=(y%64)-32,w=Math.sin(Math.hypot(dx,dy)*.55);k=w>.75?1.14:w<-.6?.7:.94;break}
  case 'stars':{const h=skinHash(x,y);k=.88+Math.sin(x*.05+y*.03)*.07;if(h>.992){tint(.95,255,255,255);k=1}else if(h>.975){tint(.45,255,255,255);k=1}break}
  case 'hazard':{const u=(x+y)&7;k=u<4?1.08:.72;if(u===0){tint(.5,250,210,40);k=1}break}
  case 'aurora':{const w=Math.sin(x*.12+Math.sin(y*.09)*2.2)*.5+.5,v=Math.sin(y*.05+x*.02)*.5+.5,R=r,G=g,B=b;tint(.2*w,G,B,R);tint(.14*v,255,255,255);k=.86+.24*w;break}
  case 'gold':{const vein=Math.abs(Math.sin(x*.19+Math.sin(y*.11)*2.4+y*.07))<.1,h=skinHash(x,y);if(h>.988){tint(.9,255,236,150);k=1}else if(vein){tint(.78,225,180,60);k=1.05}else k=.95+(h>.9?.08:0);break}
  case 'hex':{const sz=7,qy=y/(sz*.866),row=Math.floor(qy),qx=x/sz-(row&1)*.5,fx=qx-Math.floor(qx)-.5,fy=qy-row-.5,d=Math.max(Math.abs(fx),Math.abs(fx)*.5+Math.abs(fy)*.866);k=d>.43?.62:.93+skinHash(Math.floor(qx),row)*.16;break}
  case 'brick':{const row=(y/5)|0,sh=(row&1)*6,bx=(x+sh)%12,by=y%5;k=(bx===0||by===0)?.62:.92+skinHash(((x+sh)/12)|0,row)*.2;break}
  case 'pinstripe':{const u=x%6;k=u===0?1.22:u===1?.8:.95;break}
  case 'dots':{const dx=(x%8)-3.5,dy=(y%8)-3.5,rr=2.2+1.3*Math.sin(x*.05+y*.04);k=dx*dx+dy*dy<rr*rr?1.16:.84;break}
  case 'weave':{const over=((x>>2)^(y>>2))&1;k=over?(x%4===0?.7:1.08):(y%4===0?.7:.92);break}
  case 'hatch':{const p=(x+y)%6===0,q=(x-y+600)%6===0;k=p&&q?.56:p||q?.74:1.05;break}
  case 'plaid':{const u=x%16,v=y%16,p=u<5,q=v<5;k=p&&q?.66:p||q?.84:1.05;if(u===10||v===10)tint(.32,255,255,255);break}
  case 'herring':{const blk=((x>>3)+(y>>3))&1,u=blk?(x+y)&3:(x-y+64)&3;k=u===0?.64:blk?1.04:.94;break}
  case 'mosaic':{const gl=x%5===0||y%5===0;k=gl?.62:.86+skinHash((x/5)|0,(y/5)|0)*.34;break}
  case 'timber':{const pl=(x/14)|0,gr=Math.sin(y*.9+Math.sin(x*.07+pl*1.7)*3);k=x%14===0?.62:.94+gr*.1;break}
  case 'waves':{const v=Math.sin(y*.55+Math.sin(x*.16)*2.2);k=v>.55?1.15:v<-.6?.72:.95;break}
  case 'tiger':{const v=Math.sin(x*.32+Math.sin(y*.13)*2.6+Math.sin(y*.05+x*.02)*1.5);k=v>.5?.6:1.05;break}
  case 'leopard':{const row=(y/10)|0,sx=x+(row&1)*5,gx=(sx%10)-4.5,gy=(y%10)-4.5,d=gx*gx+gy*gy,h=skinHash((sx/10)|0,row);k=d<3?.88:d<8+h*5?.58:1.05;break}
  case 'blueprint':{const M=x%16===0||y%16===0,m=x%4===0||y%4===0,dg=(x+y)%16===0&&((x>>1)&1);k=.86;if(M){tint(.55,255,255,255);k=.98}else if(m){tint(.18,255,255,255);k=.94}else if(dg)tint(.3,255,255,255);break}
  case 'wire':{const u=x%12,v=y%12;k=.84;if(u===0&&v===0)tint(.95,255,255,255);else if(u===0||v===0||u===v)tint(.5,255,255,255);break}
  case 'frost':{const h=skinHash(x>>1,y>>1),v=Math.sin((x+y)*.35)*Math.sin((x-y)*.35);k=.93+v*.1;if(h>.965){tint(.8,255,255,255);k=1}else if(v>.8)tint(.25,220,240,255);break}
  case 'radar':{const dx=(x%96)-48,dy=(y%96)-48,d=Math.hypot(dx,dy),an=Math.atan2(dy,dx)+Math.PI;k=.86+(d<46?((an/(2*Math.PI)+.25)%1)*.22:0);if(d%12<1)tint(.42,255,255,255);else if(d>4&&d<46&&an%(Math.PI/4)<.04)tint(.28,255,255,255);break}
  case 'glitch':{const band=(y/3)|0,h=skinHash(7,band),sh=h>.7?((h*40)|0)-14:0,u=(((x+sh)%24)+24)%24;k=h>.86?1.16:.94;if(u<2)tint(.5,255,60,90);else if(u>=4&&u<6)tint(.5,60,230,255);break}
  case 'marble':{const n=Math.abs(Math.sin(x*.11+Math.sin(y*.07+x*.03)*3.1+Math.sin(y*.21)*1.2));if(n<.08){k=.56}else{k=.96+.12*Math.sin(x*.03+y*.05);tint(.1,255,255,255)}break}
  case 'magma':{const n=Math.abs(Math.sin(x*.13+Math.sin(y*.1)*2.4)+Math.sin(y*.15+Math.sin(x*.09)*2));if(n<.1){tint(.92,255,132,24);k=1.06}else k=.84+Math.min(.16,n*.09);break}
 }
 return[Math.max(0,Math.min(255,r*k)),Math.max(0,Math.min(255,g*k)),Math.max(0,Math.min(255,b*k))];
}
// Borders always stay a clear, unbroken outline in a colour that contrasts with the nation's fill.
function skinBorder(id,base){
 switch(id){case 'white':return[240,244,240];case 'frost':return[170,225,255];case 'gold':return[240,200,80];case 'ember':return[255,130,40];
  case 'neon':return[Math.min(255,base[0]*1.25+60),Math.min(255,base[1]*1.25+60),Math.min(255,base[2]*1.25+60)];
  default:return[base[0]*.55,base[1]*.55,base[2]*.55]}
}
// missile trail segment j (1 = nearest the head, 8 = oldest) -> rgba string
function skinTrail(id,j,t){
 const a=.9-j*.1;
 switch(id){case 'fire':return'rgba(255,'+(110-j*9)+',30,'+a+')';case 'plasma':return'rgba('+(80+j*6)+',200,255,'+a+')';case 'toxic':return'rgba(150,255,'+(90+j*5)+','+a+')';
  case 'royal':return'rgba(255,'+(220-j*6)+',90,'+a+')';case 'comet':return'rgba('+(235-j*10)+','+(245-j*6)+',255,'+a+')';case 'rainbow':return'hsla('+((t*400+j*40)%360)+',95%,62%,'+a+')';default:return'rgba(255,'+(180-j*12)+',80,'+a+')'}
}
// Missile designs: the paint on the missile and the way its trail is drawn. Purely looks: every missile flies and hits the same.
const MISSILES={
 classic:{body:'#f2f2ee',nose:'#e23b2e',style:'line'},fire:{body:'#3a2420',nose:'#ff5a1e',style:'line'},plasma:{body:'#dfe9f2',nose:'#3aa8ff',style:'line'},toxic:{body:'#2c3a22',nose:'#9dff4a',style:'line'},
 royal:{body:'#f4e3a0',nose:'#c9a227',style:'line'},rainbow:{body:'#ffffff',nose:'#ff4fa0',style:'line'},comet:{body:'#eaf4ff',nose:'#9fd0ff',style:'line'},
 stinger:{body:'#fbfbf7',nose:'#f2c230',band:'#f2c230',style:'smoke',c:[250,250,246]},
 shark:{body:'#9aa4ad',nose:'#6f7982',teeth:1,style:'smoke',c:[170,178,186]},
 pixel:{body:'#e8e8e8',nose:'#ff3b6b',blocky:1,style:'blocks',c:[255,90,130]},
 viper:{body:'#2f7d3a',nose:'#d9ff5a',band:'#16351b',style:'spiral',c:[150,255,90]},
 ember:{body:'#1b1b1d',nose:'#ff8a1e',style:'sparks',c:[255,150,40]},
 frostbite:{body:'#cfeaff',nose:'#5fb8ff',style:'snow',c:[190,230,255]},
 phantom:{body:'#6b6f78',nose:'#b07bff',style:'ghost',c:[176,123,255]},
 ion:{body:'#1c2530',nose:'#49e6ff',band:'#49e6ff',style:'beam',c:[73,230,255]},
 confetti:{body:'#ffffff',nose:'#ff4fa0',candy:1,style:'confetti',c:[255,255,255]},
 sunlance:{body:'#f6d86a',nose:'#fff6c8',dart:1,style:'blade',c:[255,214,90]},
};
function skinMissile(id){return MISSILES[id]||MISSILES.classic}
// The trail behind a missile. pos(q) gives the screen point at flight fraction q (0 launch, 1 impact); f is how far it has flown.
function drawTrail(c,pos,f,id,t,z){
 const M=skinMissile(id),st=M.style,C=M.c||[255,170,80],rgba=a=>'rgba('+C[0]+','+C[1]+','+C[2]+','+Math.min(1,a*1.25)+')';z=(z||1)*1.6;c.save();c.lineCap='round';
 const seg=(n,step,fn)=>{for(let j=n;j>0;j--){const a=Math.max(0,f-j*step),b=Math.max(0,f-(j-1)*step);if(b<=0)continue;const A=pos(a),B=pos(b);fn(j,A,B,j/n)}};
 const perp=(A,B)=>{const dx=B[0]-A[0],dy=B[1]-A[1],l=Math.hypot(dx,dy)||1;return[-dy/l,dx/l]};
 if(st==='line')seg(14,.02,(j,A,B)=>{const jj=j*8/14;c.strokeStyle=skinTrail(id,jj,t);c.lineWidth=(5.5-jj*.55)*z;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke()});
 else if(st==='smoke'){seg(18,.018,(j,A,B,u)=>{c.fillStyle=rgba(.5*(1-u));c.beginPath();c.arc(A[0]+Math.sin(j*2.1+t*3)*2*u*z,A[1]-u*7*z,(2.5+u*8)*z,0,7);c.fill()});seg(6,.012,(j,A,B,u)=>{c.strokeStyle='rgba(255,236,170,'+(.9*(1-u))+')';c.lineWidth=2.2*z;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke()})}
 else if(st==='spiral'){for(const ph of[0,Math.PI])seg(22,.014,(j,A,B,u)=>{const n=perp(A,B),o=Math.sin(j*.9-t*9+ph)*(1.5+u*6)*z;c.fillStyle=ph?rgba(.8*(1-u)):'rgba(40,120,50,'+(.8*(1-u))+')';c.beginPath();c.arc(A[0]+n[0]*o,A[1]+n[1]*o,(2.4-u*1.2)*z,0,7);c.fill()})}
 else if(st==='sparks'){seg(8,.02,(j,A,B,u)=>{c.strokeStyle='rgba(255,120,30,'+(.75*(1-u))+')';c.lineWidth=(3.6-u*2.4)*z;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke()});
  seg(26,.012,(j,A,B,u)=>{const h=skinHash(j*13,7),h2=skinHash(j*5,31);c.fillStyle=h>.5?rgba(1-u):'rgba(255,235,160,'+(1-u)+')';const s2=(1.9-u*1.2)*z;c.fillRect(A[0]+(h-.5)*14*u*z,A[1]+(h2*.9+.1)*16*u*z,s2,s2)})}
 else if(st==='snow'){seg(14,.02,(j,A,B,u)=>{c.strokeStyle=rgba(.75*(1-u));c.lineWidth=(4.5-u*3.4)*z;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke()});
  seg(16,.02,(j,A,B,u)=>{if(j%2)return;const h=skinHash(j*17,3),x=A[0]+(h-.5)*18*u*z,y=A[1]+(skinHash(j,91)-.3)*14*u*z,r=(2.6-u)*z,tw=.5+.5*Math.sin(t*8+j);c.strokeStyle='rgba(255,255,255,'+((1-u)*tw)+')';c.lineWidth=1*z;c.beginPath();c.moveTo(x-r,y);c.lineTo(x+r,y);c.moveTo(x,y-r);c.lineTo(x,y+r);c.moveTo(x-r*.6,y-r*.6);c.lineTo(x+r*.6,y+r*.6);c.moveTo(x-r*.6,y+r*.6);c.lineTo(x+r*.6,y-r*.6);c.stroke()})}
 else if(st==='ghost'){seg(12,.022,(j,A,B,u)=>{if(j%2)return;c.strokeStyle=rgba(.7*(1-u));c.lineWidth=(4-u*2)*z;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke()});
  for(let k=1;k<=3;k++){const q=f-k*.06;if(q<=0)break;const A=pos(q),B=pos(Math.min(1,q+.01)),an=Math.atan2(B[1]-A[1],B[0]-A[0]);c.save();c.translate(A[0],A[1]);c.rotate(an);c.scale(z*1.4,z*1.4);c.globalAlpha=.34-k*.09;c.fillStyle=rgba(1);c.beginPath();c.moveTo(7,0);c.lineTo(3,-2.6);c.lineTo(-6,-2.6);c.lineTo(-6,2.6);c.lineTo(3,2.6);c.closePath();c.fill();c.restore()}}
 else if(st==='beam'){const A=pos(Math.max(0,f-.3)),B=pos(f),mid=pos(Math.max(0,f-.15));for(const[w,a]of[[9,.12],[5,.25],[1.6,.95]]){c.strokeStyle=w<2?'rgba(235,255,255,'+a+')':rgba(a);c.lineWidth=w*z;c.beginPath();c.moveTo(A[0],A[1]);c.quadraticCurveTo(mid[0],mid[1],B[0],B[1]);c.stroke()}
  for(let k=0;k<3;k++){const ph=((t*1.6+k/3)%1),q=f-ph*.3;if(q<=0)continue;const P0=pos(q),P1=pos(Math.min(1,q+.01)),an=Math.atan2(P1[1]-P0[1],P1[0]-P0[0]);c.save();c.translate(P0[0],P0[1]);c.rotate(an);c.strokeStyle=rgba(.8*(1-ph));c.lineWidth=1.3*z;c.beginPath();c.ellipse(0,0,1.6*z,(3+ph*7)*z,0,0,7);c.stroke();c.restore()}}
 else if(st==='confetti'){const cols=['#ff4fa0','#ffd34d','#49e6ff','#b9f55c','#b07bff','#ff8a1e'];seg(30,.012,(j,A,B,u)=>{const h=skinHash(j*11,5),h2=skinHash(j*3,57);c.save();c.translate(A[0]+(h-.5)*22*u*z,A[1]+(h2-.2)*20*u*z);c.rotate(t*6+j);c.globalAlpha=1-u*.8;c.fillStyle=cols[j%6];c.fillRect(-1.8*z,-1*z,3.6*z,2*z);c.restore()})}
 else if(st==='blocks'){seg(12,.024,(j,A,B,u)=>{const s2=Math.max(2,Math.round((7-u*5)*z)),gx=Math.round(A[0]/s2)*s2,gy=Math.round(A[1]/s2)*s2;c.fillStyle=j%3===0?'rgba(255,255,255,'+(1-u)+')':j%3===1?rgba(1-u):'rgba(255,211,77,'+(1-u)+')';c.fillRect(gx-s2/2,gy-s2/2,s2,s2)})}
 else if(st==='blade'){const pts=[];for(let j=0;j<=20;j++){const q=f-j*.016;if(q<0)break;pts.push(pos(q))}if(pts.length>2){const L=[],Rr=[];for(let j=0;j<pts.length;j++){const A=pts[Math.min(pts.length-1,j+1)],B=pts[Math.max(0,j-1)],n=perp(A,B),w=(1-j/(pts.length-1))*4.2*z;L.push([pts[j][0]+n[0]*w,pts[j][1]+n[1]*w]);Rr.push([pts[j][0]-n[0]*w,pts[j][1]-n[1]*w])}
   const g=c.createLinearGradient(pts[0][0],pts[0][1],pts[pts.length-1][0],pts[pts.length-1][1]);g.addColorStop(0,'rgba(255,250,210,.95)');g.addColorStop(.35,rgba(.8));g.addColorStop(1,rgba(0));c.fillStyle=g;c.beginPath();c.moveTo(L[0][0],L[0][1]);for(const p of L)c.lineTo(p[0],p[1]);for(let j=Rr.length-1;j>=0;j--)c.lineTo(Rr[j][0],Rr[j][1]);c.closePath();c.fill()}}
 c.restore()}
// The missile itself, drawn at 0,0 pointing right. nat is the owner's colour (always on the fins, so the owner is never hidden); fl is the flame length.
function drawMissile(c,id,nat,fl){
 const M=skinMissile(id),C=M.c;fl=fl||8;
 c.fillStyle=C?'rgba('+C[0]+','+C[1]+','+C[2]+',.9)':'rgba(255,170,60,.9)';c.beginPath();c.moveTo(-6,-2.4);c.lineTo(-6-fl,0);c.lineTo(-6,2.4);c.closePath();c.fill();
 c.fillStyle='#fff3c4';c.beginPath();c.moveTo(-6,-1.3);c.lineTo(-6-fl*.55,0);c.lineTo(-6,1.3);c.closePath();c.fill();
 c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=1;c.lineJoin='round';c.fillStyle=M.body;c.beginPath();
 if(M.blocky){c.rect(-6,-3,11,6)}else if(M.dart){c.moveTo(9,0);c.lineTo(1,-2.2);c.lineTo(-6,-1.6);c.lineTo(-6,1.6);c.lineTo(1,2.2);c.closePath()}else{c.moveTo(7,0);c.lineTo(3,-2.6);c.lineTo(-6,-2.6);c.lineTo(-6,2.6);c.lineTo(3,2.6);c.closePath()}
 c.fill();c.stroke();
 if(M.candy){c.save();c.clip();c.fillStyle='#ff4fa0';for(let x=-6;x<4;x+=3.2)c.fillRect(x,-3,1.6,6);c.restore()}
 if(M.band){c.fillStyle=M.band;c.fillRect(-1.6,-2.6,1.8,5.2)}
 c.fillStyle=nat;for(const s of[-1,1]){c.beginPath();c.moveTo(-6,2.6*s);c.lineTo(-8.5,5*s);c.lineTo(-3.5,2.6*s);c.closePath();c.fill();c.stroke()}
 c.fillStyle=M.nose;c.beginPath();if(M.blocky)c.rect(5,-3,3,6);else if(M.dart){c.moveTo(9,0);c.lineTo(4.4,-1.3);c.lineTo(4.4,1.3);c.closePath()}else{c.moveTo(7,0);c.lineTo(3.6,-2.2);c.lineTo(3.6,2.2);c.closePath()}c.fill();
 if(M.teeth){c.fillStyle='#fff';c.beginPath();c.moveTo(3.4,.5);for(let k=0;k<4;k++){c.lineTo(2.9-k*1.1,2.3);c.lineTo(2.3-k*1.1,.5)}c.closePath();c.fill();c.fillStyle='#d4322c';c.fillRect(-1.2,-.1,4.8,.7);c.fillStyle='#fff';c.beginPath();c.arc(2.2,-1.3,.75,0,7);c.fill();c.fillStyle='#111';c.beginPath();c.arc(2.4,-1.3,.35,0,7);c.fill()}
}
// Hull paint patterns, drawn over the hull colour. Ships still keep their deck band in the nation colour.
function skinHullPat(id){return{dazzle:'dazzle',tiger:'tiger',hivis:'chevron'}[id]||null}
function drawHullPat(c,pat,L,Wd){
 if(pat==='dazzle'){c.fillStyle='#16181b';for(let k=-4;k<5;k++){c.beginPath();const x=k*L*.2;c.moveTo(x,-Wd);c.lineTo(x+L*.1,-Wd);c.lineTo(x+L*.22,0);c.lineTo(x+L*.06,Wd);c.lineTo(x-L*.04,Wd);c.lineTo(x+L*.1,0);c.closePath();c.fill()}}
 else if(pat==='tiger'){c.strokeStyle='#17120c';c.lineWidth=1.3;c.lineCap='round';for(let k=-4;k<5;k++){const x=k*L*.13;c.beginPath();c.moveTo(x,-Wd*.5);c.quadraticCurveTo(x+2.2,-Wd*.1,x+.6,Wd*.12);c.moveTo(x+1.6,Wd*.5);c.quadraticCurveTo(x-.4,Wd*.2,x+1.2,Wd*.02);c.stroke()}}
 else if(pat==='chevron'){c.strokeStyle='#17181a';c.lineWidth=1.6;for(let k=-3;k<4;k++){const x=k*L*.17;c.beginPath();c.moveTo(x-2.4,-Wd*.5);c.lineTo(x,0);c.lineTo(x-2.4,Wd*.5);c.stroke()}}
}
// Drone paint. The tail fin and a stripe at each wing root stay in the nation colour.
const DRONES={arctic:{w:'#eef2f5',e:'#9aa7b1'},raven:{w:'#1a1c20',e:'#000'},woodland:{w:'#5d6b38',e:'#2f3a1f',pat:'blotch'},hornet:{w:'#f2c81e',e:'#1a1a1a',pat:'bands'},sunset:{w:'#ff8a1e',w2:'#e0389a',e:'#7a2150'},chrome:{w:'#c9d2d9',e:'#5f6a73',pat:'shine'},redtail:{w:'#cfd6dc',e:'#6a747c',tip:'#d4322c'},gold:{w:'#e9c24a',e:'#5a430c'}};
function skinDrone(id){return DRONES[id]||null}
function drawDrone(c,nat,id,t,seed){
 const D=skinDrone(id),dk=h=>{const n=parseInt(h.slice(1),16);return'rgb('+((n>>16)*.5|0)+','+(((n>>8)&255)*.5|0)+','+((n&255)*.5|0)+')'};
 const natRgb=/^#/.test(nat)?nat:'#00a2ff',wing=D?D.w:natRgb,edge=D?D.e:dk(natRgb),st=()=>{c.lineWidth=1;c.lineJoin='round';c.strokeStyle='rgba(8,12,16,.85)';c.stroke()};
 c.fillStyle='rgba(4,16,12,.28)';c.beginPath();c.ellipse(-3,7,9,3.2,0,0,7);c.fill();
 const outer=()=>{c.beginPath();c.moveTo(3,0);c.lineTo(-5.5,-9.5);c.lineTo(-8,-9.5);c.lineTo(-4.6,0);c.lineTo(-8,9.5);c.lineTo(-5.5,9.5);c.closePath()},inner=()=>{c.beginPath();c.moveTo(1.4,0);c.lineTo(-5.4,-7.6);c.lineTo(-6.4,-7.6);c.lineTo(-3.4,0);c.lineTo(-6.4,7.6);c.lineTo(-5.4,7.6);c.closePath()};
 outer();c.fillStyle=edge;c.fill();st();inner();
 if(D&&D.w2){const g=c.createLinearGradient(0,-8,0,8);g.addColorStop(0,D.w2);g.addColorStop(.5,D.w);g.addColorStop(1,D.w2);c.fillStyle=g}else c.fillStyle=wing;c.fill();
 if(D&&(D.pat||D.tip)){c.save();inner();c.clip();
  if(D.pat==='bands'){c.fillStyle='#1a1a1a';for(const y of[-6.2,-3.4,3.4,6.2])c.fillRect(-9,y-.6,12,1.3)}
  else if(D.pat==='blotch'){c.fillStyle='#2f3a1f';for(const[x,y,r]of[[-4.6,-5,1.5],[-3,-2.2,1.2],[-5,3.2,1.6],[-2.6,5.4,1.1]]){c.beginPath();c.arc(x,y,r,0,7);c.fill()}}
  else if(D.pat==='shine'){c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.moveTo(-1,-1);c.lineTo(-5.6,-6.2);c.lineTo(-5,-6.8);c.lineTo(0,-1.4);c.closePath();c.fill();c.beginPath();c.moveTo(-1.6,1.6);c.lineTo(-5.8,6.4);c.lineTo(-5.3,6.9);c.lineTo(-.8,2);c.closePath();c.fill()}
  if(D.tip){c.fillStyle=D.tip;c.fillRect(-9,-9.6,6,2.6);c.fillRect(-9,7,6,2.6)}
  c.restore()}
 if(D){c.fillStyle=natRgb;c.fillRect(-3.3,-2.9,1.5,1.2);c.fillRect(-3.3,1.7,1.5,1.2)}
 c.beginPath();c.moveTo(9,0);c.quadraticCurveTo(7,-1.9,3,-1.9);c.lineTo(-7.5,-1.3);c.lineTo(-7.5,1.3);c.lineTo(3,1.9);c.quadraticCurveTo(7,1.9,9,0);c.closePath();c.fillStyle='#dfe5e9';c.fill();st();
 c.fillStyle='#27313a';c.beginPath();c.arc(6.6,0,1.05,0,7);c.fill();c.fillStyle='#e23b2e';c.fillRect(-1.2,-1.9,1.2,3.8);
 c.fillStyle=D&&D.tip?D.tip:natRgb;c.beginPath();c.moveTo(-6,0);c.lineTo(-9.4,-3);c.lineTo(-9.4,3);c.closePath();c.fill();st();
 const a=((t||0)/38+(seed||0)*9)%Math.PI;c.strokeStyle='rgba(255,255,255,.6)';c.lineWidth=.8;c.beginPath();c.moveTo(-9.9,Math.sin(a)*3.4);c.lineTo(-9.9,-Math.sin(a)*3.4);c.stroke();
 c.fillStyle='rgba(255,255,255,.14)';c.beginPath();c.ellipse(-9.9,0,.9,3.4,0,0,7);c.fill()}
function skinBlast(id){return{classic:[255,140,50,255,230,160],plasma:[90,190,255,200,240,255],toxic:[120,255,90,220,255,180],void:[150,80,255,220,190,255],gold:[255,210,80,255,245,190],nova:[255,120,200,255,240,250]}[id]||[255,140,50,255,230,160]}
// Hull paint. Ships always keep a deck band in the nation's own colour (drawn by the game), so nobody can hide whose ship it is.
function skinHull(id){return{ivory:'#e8e2d0',stealth:'#8a97a1',gold:'#c9a227',crimson:'#8b1e2d',tan:'#c8b07a',olive:'#6f7d3c',rescue:'#f07818',rust:'#9a4f30',hivis:'#e6f03c',flamingo:'#f08fb0',copper:'#c0733f',tiger:'#f08a1c',dazzle:'#eef0f0'}[id]||null}

// ---- Account sync. When the game server is reachable it owns all progress (Credits, SOL, items, hideout, XP);
// this browser only keeps a copy for drawing. With no server (a preview, or the static site alone) progress stays on this device.
const MF_SYNC={on:false,token:'',name:''};
function mfBase(){let s='';try{s=localStorage.getItem('mf_server')||''}catch(_){}return(s||(typeof window!=='undefined'&&window.MF_SERVER)||'').replace(/\/$/,'')}
function mfApply(st){if(!st)return;for(const k in st)lsSet(k,st[k]);try{dispatchEvent(new Event('mf-sync'))}catch(_){}}
async function mfApi(path,body){const h={};if(body!==undefined)h['Content-Type']='application/json';if(MF_SYNC.token)h.Authorization='Bearer '+MF_SYNC.token;
 const r=await fetch(mfBase()+'/api'+path,{method:body===undefined?'GET':'POST',headers:h,body:body===undefined?undefined:JSON.stringify(body)});
 let j={};try{j=await r.json()}catch(_){}
 if(j&&j.state)mfApply(j.state);
 if(!r.ok){const e=new Error((j&&(j.r||j.error))||('HTTP '+r.status));e.status=r.status;e.r=j&&(j.r||j.error);throw e}return j}
let mfReady=null;
function mfConnect(){if(mfReady)return mfReady;mfReady=(async()=>{
 if(typeof location==='undefined'||!/^https?:$/.test(location.protocol)||typeof fetch!=='function')return false;
 MF_SYNC.token=lsGet('mf_acct','');
 try{
  if(MF_SYNC.token){try{const j=await mfApi('/me');MF_SYNC.on=true;MF_SYNC.name=j.name;mfApply(j.state);return true}catch(e){if(e.status!==401)throw e;MF_SYNC.token=''}}
  const j=await mfApi('/auth/guest',{edition:window.MF_EDITION||'web'});MF_SYNC.token=j.token;lsSet('mf_acct',j.token);MF_SYNC.on=true;MF_SYNC.name=j.name;mfApply(j.state);return true
 }catch(_){MF_SYNC.on=false;return false}})();return mfReady}
// Every change to progress goes through here: to the server when connected, otherwise on this device.
async function mfDo(path,body,local){await mfConnect();
 if(MF_SYNC.on){try{const j=await mfApi(path,body);return Object.assign({},j,{r:''})}catch(e){return{r:e.r||'Couldn’t reach the server. Try again.'}}}
 return local()}
const doCollect=()=>mfDo('/hideout/collect',{},()=>({r:'',n:farmCollect()}));
const doUpgrade=room=>mfDo('/hideout/upgrade',{room},()=>({r:farmUpgrade(room)}));
const doBoost=()=>mfDo('/hideout/boost',{},()=>({r:farmBoost()}));
const doBuy=(kind,cat,id,cur)=>mfDo('/shop/buy',{kind,cat,id,cur},()=>({r:buy(kind,cat,id,cur)}));
const doStoreBuy=(kind,cat,id)=>mfDo('/store/buy',{kind,cat,id},()=>({r:'Purchases need the game server, which is not online yet.'}));
const doTopup=()=>mfDo('/shop/topup',{},()=>{balSet(balGet()+1);return{r:''}});
const doLoadout=()=>MF_SYNC.on?mfApi('/loadout',{equip:skinLoad(),color:colorLoad()}).catch(()=>{}):Promise.resolve();
// single-player rewards: the server pays them (with a daily cap); offline they are added on this device
const doSoloReward=(m,xp)=>mfDo('/match/solo',m,()=>{const cr=matchCredits(xp);lsSet('mf_xp',String(xpGet()+xp));crSet(crGet()+cr);return{r:'',xp,cr}});

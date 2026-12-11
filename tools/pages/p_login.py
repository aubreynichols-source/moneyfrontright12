from shell import page
SK = open('/tmp/claude-0/pages/skins.js').read()
css = r"""
.lg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px;align-items:start}
.lg .card{padding:22px}.lg h2{margin:0 0 4px;font:800 28px var(--display);text-transform:uppercase}
.lg p{color:var(--mut);margin:0 0 14px;font-size:13.5px}
.lg label{display:block;font:600 11px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin:12px 0 5px}
.lg input{width:100%;padding:11px 12px;background:var(--bg2);border:1px solid var(--bd);color:var(--fg);font:15px var(--body)}
.lg input:focus{outline:2px solid var(--lime);outline-offset:1px}
.lg .btn{margin-top:16px;width:100%;justify-content:center}
.err{min-height:22px;margin:12px 0 0!important;color:var(--red)!important;font-weight:600}
.ok2{color:var(--lime)}
@media(max-width:820px){.lg{grid-template-columns:minmax(0,1fr)}}
"""
body = r"""
<div class="head"><div><p class="eyebrow">Account</p><h1>Keep your <em>progress</em></h1><p class="lede">Make a login and your Credits, cosmetics and Hideout follow you to any device. You are already playing as a guest, and creating a login keeps everything you have earned so far.</p></div></div>
<div class="lg">
 <section class="card" aria-label="Create a login"><h2>Create a login</h2><p>Pick a name and a password. No email needed.</p>
  <form id="rf" autocomplete="on"><label for="rn">Name</label><input id="rn" name="username" autocomplete="username" maxlength="16" required><label for="rp">Password</label><input id="rp" name="new-password" type="password" autocomplete="new-password" minlength="8" maxlength="72" required>
  <button class="btn pri" type="submit">Create login</button><p class="err" id="re" role="alert"></p></form></section>
 <section class="card" aria-label="Sign in"><h2>Sign in</h2><p>Already made one? Signing in loads that account on this device. Progress from this device's guest account is not merged in.</p>
  <form id="lf" autocomplete="on"><label for="ln">Name</label><input id="ln" name="username" autocomplete="username" maxlength="16" required><label for="lp">Password</label><input id="lp" name="password" type="password" autocomplete="current-password" maxlength="72" required>
  <button class="btn" type="submit">Sign in</button><p class="err" id="le" role="alert"></p></form></section>
</div>
<p class="mut" style="margin-top:18px;font-size:13px">There is no password reset yet, so choose one you will remember.</p>
"""
script = SK + r"""
async function go(path,body,errEl){errEl.textContent='';try{await mfConnect();const j=await mfApi(path,Object.assign(body,{edition:window.MF_EDITION||'web'}));lsSet('mf_acct',j.token);location.href='/profile'}catch(e){errEl.textContent=e.r||e.message||'Could not reach the server.'}}
$('#rf').addEventListener('submit',e=>{e.preventDefault();go('/auth/register',{name:$('#rn').value,password:$('#rp').value},$('#re'))});
$('#lf').addEventListener('submit',e=>{e.preventDefault();go('/auth/login',{name:$('#ln').value,password:$('#lp').value},$('#le'))});
"""
page('moneyfront-login.html', 'Moneyfront Sign in', 'Profile', body, script, css)
print('login ok')

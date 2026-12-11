const path=require('path'),fs=require('fs'),os=require('os'),express=require('express');// Daily drop ladder test: node tests/daily.test.js

const R=path.join(__dirname,'..','server')+'/';const {openStore}=require(R+'store'),{makeApi}=require(R+'api');
(async()=>{const store=openStore(path.join(fs.mkdtempSync(path.join(os.tmpdir(),'d-')),'t.db'));let T=Date.UTC(2026,11,11,12);const api=makeApi({store,now:()=>T});
const app=express();app.use('/api',api.router);const s=app.listen(0),U='http://127.0.0.1:'+s.address().port;
const call=async(p,b,t)=>{const r=await fetch(U+'/api'+p,{method:'POST',headers:{'content-type':'application/json',...(t?{authorization:'Bearer '+t}:{})},body:JSON.stringify(b||{})});return [r.status,await r.json()]};
const [,g]=await call('/auth/guest',{edition:'free'});const t=g.token;const out=[];
for(const step of [0,0,1,1,2,2,3,4,5,6,7,9]){T=Date.UTC(2026,11,11+step,12);const [st,j]=await call('/daily',{},t);out.push(step+':'+st+':'+(j.got||j.r.slice(0,10))+':'+(j.streak||'')+':cr'+j.state.mf_cr)}
console.log(out.join('\n'));s.close();process.exit(0)})()

const {chromium}=require(require("child_process").execSync("npm root -g").toString().trim()+"/playwright");const http=require('http'),fs=require('fs'),path=require('path');
// Projected brackets (Dec 11) on the Playoff Simulator: renders at 3 widths, a tap re-runs, sums and seats are consistent, Playoff Strength title odds match.
// node checks/bracket.js sim [out]
const R=process.argv[2],O=process.argv[3]||R;
const srv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));if(fs.existsSync(f)){r.writeHead(200);r.end(fs.readFileSync(f));}else{r.writeHead(404);r.end();}}).listen(8797,async()=>{
 const b=await chromium.launch();
 for(const [w,scheme] of [[360,'light'],[390,'dark'],[768,'light']]){
  const c=await b.newContext({viewport:{width:w,height:844},colorScheme:scheme});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://localhost:8797/#land');await p.waitForTimeout(4000);
  const info=await p.evaluate(()=>({h2:[...document.querySelectorAll('main h2')].map(x=>x.textContent),brs:document.querySelectorAll('section.br').length,games:document.querySelectorAll('.br-g').length,ends:[...document.querySelectorAll('.br-end')].map(x=>x.textContent),ovf:document.documentElement.scrollWidth>innerWidth,lidcol:[...document.querySelectorAll('table.pl-tbl tbody tr')].map(r=>r.lastElementChild&&r.lastElementChild.textContent).slice(0,12).join(',')}));
  console.log(w,scheme,JSON.stringify(info),'errs',errs);
  if(w===390){ const e=await p.$('section.br');await e.scrollIntoViewIfNeeded();await p.screenshot({path:O+'/br390.png'});
    const el=await p.$$('section.br'); await el[0].screenshot({path:O+'/br-play-390.png'}); await el[1].screenshot({path:O+'/br-lid-390.png'});
    const t0=Date.now(); await p.click('button[data-lpre="fav"]'); await p.waitForFunction(()=>!document.getElementById('view').classList.contains('pl-busy')); await p.waitForTimeout(100); console.log('tap ms',Date.now()-t0, await p.evaluate(()=>document.querySelector('.br-end').textContent));
    await p.click('button[data-lpre="clear"]'); await p.waitForTimeout(1500);}
  if(w===768){const el=await p.$$('section.br'); await el[0].screenshot({path:O+'/br-play-768.png'}); await el[1].screenshot({path:O+'/br-lid-768.png'});}
  await c.close();}
 // consistency recheck on the raw bracket output
 const c=await b.newContext();const p=await c.newPage();await p.goto('http://localhost:8797/#land');await p.waitForTimeout(4000);
 const chk=await p.evaluate(()=>{const X=window.__exd();const B=X.br0;const sum=k=>Object.values(B.odds).reduce((a,o)=>a+o[k],0);
   const g=k=>Object.values(B.games[k]).reduce((a,t)=>a+t.n,0);
   const sim=X.rows.map(r=>[r.uid,r.sim&&r.sim.title,B.odds[r.uid].title]);
   return {n:B.n,title:sum('title'),lid:sum('lid'),fin:sum('fin'),lidg:sum('lidg'),semi:sum('semi'),tb:sum('tb'),games:['w1','w2','w3','w4','w6','l1','l2','l3','l4','l6'].map(k=>g(k)),toilet:B.toilet,match:sim.every(([u,a,b2])=>Math.abs((a||0)-b2)<1e-12),
     l3top:Object.values(B.games.l3).map(t=>t.a).filter((v,i,a)=>a.indexOf(v)===i), w3top:Object.values(B.games.w3).map(t=>t.a).filter((v,i,a)=>a.indexOf(v)===i), odds:B.odds};});
 fs.writeFileSync(O+'/br0.json',JSON.stringify(chk));console.log(JSON.stringify({...chk,odds:undefined}));
 const bad=[];const near=(x,y)=>Math.abs(x-y)<1e-9;if(!near(chk.title,1)||!near(chk.fin,2)||!near(chk.semi,4))bad.push('playoff sums');if(chk.toilet&&(!near(chk.lid,1)||!near(chk.lidg,2)||!near(chk.tb,6)))bad.push('toilet sums');if(!chk.match)bad.push('title odds differ from Playoff Strength');if(chk.games.some(n=>n!==chk.n))bad.push('game counts');console.log(bad.length?'bad '+bad.join(', '):'all bracket checks passed');
 await b.close();srv.close();});

// Revelation after the trade deadline: note shown, roster column from the Exodus engine (best = 100),
// Future recomputed from the shown columns, member page label, no errors or sideways scroll.
// Usage: node checks/revelation.js sim out-folder
const {chromium}=require(require("child_process").execSync("npm root -g").toString().trim()+"/playwright");const http=require('http'),fs=require('fs'),path=require('path');
const S=process.argv[2],O=process.argv[3]||S;
const srv=http.createServer((q,r)=>{const f=path.join(S,q.url.split('?')[0].replace(/^\/$/,'/index.html'));if(fs.existsSync(f)){r.writeHead(200);r.end(fs.readFileSync(f));}else{r.writeHead(404);r.end('{}');}}).listen(8804,async()=>{
 const b=await chromium.launch();let bad=0;const fail=m=>{bad++;console.log('FAIL',m);};let first=null;
 for(const scheme of ['light','dark'])for(const width of [360,390,768]){
  const c=await b.newContext({viewport:{width,height:844},colorScheme:scheme});const p=await c.newPage();p.on('pageerror',e=>fail('pageerror '+e.message));
  await p.goto('http://localhost:8804/#pews');await p.waitForTimeout(1500);
  await p.click('[data-prview="rev"]');await p.waitForTimeout(2500);
  const t=await p.evaluate(()=>document.getElementById('view').innerText);
  if(!/trade deadline has passed \(Week \d+\)/.test(t))fail('no deadline note');if(/from the trade values/.test(t.split("How Revelation works")[0]))fail('still mentions trade values above the fold');
  if(/undefined|\bNaN\b|Infinity/.test(t))fail('bad text');if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))fail('overflow');
  const rows=await p.$$eval('#view table.data tbody tr',tr=>tr.slice(0,12).map(r=>[...r.cells].map(c=>c.innerText.trim())));
  const R=rows.map(r=>({team:r[0],roster:+r[2],ppg:+r[3],recent:+r[4],fut:+r[5]}));
  if(R.length!==12)fail('rows '+R.length);
  const mx=Math.max(...R.map(r=>r.roster));if(Math.abs(mx-100)>0.05)fail('roster max '+mx);
  const mm=k=>{const v=R.map(r=>r[k]),lo=Math.min(...v),hi=Math.max(...v);return x=>(x-lo)/(hi-lo);};const nR=mm('roster'),nP=mm('ppg'),nL=mm('recent');
  R.forEach(r=>{const f=100*(0.6*nR(r.roster)+0.25*nP(r.ppg)+0.15*nL(r.recent));if(Math.abs(f-r.fut)>0.35)fail(`future ${r.team} ${r.fut} vs ${f.toFixed(1)}`);});
  for(let i=1;i<R.length;i++)if(R[i].fut>R[i-1].fut+0.05)fail('order');
  const key=R.map(r=>r.team.replace(/\s+/g,' ')+':'+r.roster).join('|');if(first===null)first=key;else if(key!==first)fail('not the same across runs');
  if(width===390&&scheme==='light'){fs.writeFileSync(`${O}/revelation.txt`,t);await p.screenshot({path:`${O}/revelation.png`,fullPage:true});}
  console.log(scheme,width,'top',R.slice(0,3).map(r=>r.team.replace(/\s+/g,' ')+' '+r.roster+'/'+r.fut).join(' ; '));await c.close();}
 console.log(bad?`${bad} failures`:'all revelation checks passed');await b.close();srv.close();});

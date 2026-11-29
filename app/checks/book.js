// Book of Numbers: app numbers vs. checks/book_recheck.py, bars add to records, tap a team, member page, no errors or sideways scroll.
// Usage: node checks/book.js sim out-folder recheck.json
const {chromium}=require(require("child_process").execSync("npm root -g").toString().trim()+"/playwright");const http=require('http'),fs=require('fs'),path=require('path');
const S=process.argv[2],O=process.argv[3]||S,RE=JSON.parse(fs.readFileSync(process.argv[4]));
const raw=JSON.parse(fs.readFileSync(path.join(S,'data.json')));const s26=raw.seasons.find(x=>x.league.season==='2026');
const nick={};s26.users.forEach(u=>{nick[u.user_id]=u.display_name;});
const srv=http.createServer((q,r)=>{const f=path.join(S,q.url.split('?')[0].replace(/^\/$/,'/index.html'));if(fs.existsSync(f)){r.writeHead(200);r.end(fs.readFileSync(f));}else{r.writeHead(404);r.end('{}');}}).listen(8806,async()=>{
 const b=await chromium.launch();let bad=0;const fail=m=>{bad++;console.log('FAIL',m);};
 for(const scheme of ['light','dark'])for(const width of [360,390,768]){
  const c=await b.newContext({viewport:{width,height:844},colorScheme:scheme});const p=await c.newPage();p.on('pageerror',e=>fail('pageerror '+e.message));
  await p.goto('http://localhost:8806/#pews');await p.waitForTimeout(2500);await p.evaluate(()=>document.querySelectorAll('details.fold').forEach(d=>d.open=true));
  const ok=await p.$('.bk-league');if(!ok){fail('no Book of Numbers');await c.close();continue;}
  const t=await p.evaluate(()=>document.getElementById('view').innerText);if(/undefined|\bNaN\b|Infinity/.test(t))fail('bad text');
  if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))fail(`overflow ${scheme} ${width}`);
  // full table vs recheck (app rounds to 2 places)
  const rows=await p.$$eval('.bk-tab tbody tr',tr=>tr.map(r=>[...r.cells].map(c=>c.textContent.trim())));
  const num=x=>+x.replace('−','-');
  const ids=await p.$$eval('.bk-row',x=>x.map(e=>e.dataset.bkteam));
  if(rows.length!==12||ids.length!==12)fail('rows '+rows.length+' '+ids.length);
  rows.forEach((r,i)=>{const uid=ids[i],R=RE.rows[uid];if(!R){fail('no recheck for '+uid);return;}
    const app={draft:num(r[2]),moves:num(r[3]),lineup:num(r[4]),absence:num(r[6]),boom:num(r[7]),sched:num(r[8])};
    for(const k in app)if(Math.abs(app[k]-R[k])>0.006)fail(`${nick[uid]} ${k} app ${app[k]} recheck ${R[k].toFixed(3)}`);
    const [w,l]=r[1].split('-').map(Number);const sum=6*0+Object.values(app).reduce((a,v)=>a+v,0)+(w+l)/2;if(Math.abs(sum-w)>0.04)fail(`${nick[uid]} adds to ${sum.toFixed(2)} not ${w}`);
    if(Math.abs(num(r[5])-(app.draft+app.moves+app.lineup))>0.02||Math.abs(num(r[9])-(app.absence+app.boom+app.sched))>0.02)fail('subtotals '+nick[uid]);});
  // tap the last team, waterfall follows
  await p.click('.bk-row:last-child');await p.waitForTimeout(500);
  const on=await p.$eval('.bk-row.on',e=>e.dataset.bkteam);if(on!==ids[11])fail('tap did not select');
  const wfRec=await p.$eval('.bk-wf .bk-v:last-child',e=>e.textContent.trim());if(wfRec!==rows[11][1])fail('waterfall record '+wfRec+' vs '+rows[11][1]);
  if(width===390){const el=await p.$('.bk-league');await p.evaluate(()=>{const h=[...document.querySelectorAll('#view h2')].find(x=>/Book of Numbers/.test(x.textContent));h&&h.scrollIntoView();});await p.screenshot({path:`${O}/book-${scheme}.png`,fullPage:false});}
  // member page
  await p.evaluate(u=>{location.hash='#members';},ids[0]);await p.waitForTimeout(800);await p.evaluate(()=>document.querySelectorAll('details.fold').forEach(d=>d.open=true));
  const has=await p.$('.bk-wf');if(!has)fail('member page has no waterfall');else if(width===390&&scheme==='light'){await has.screenshot({path:`${O}/book-member.png`});}
  console.log(scheme,width,'ok rows',rows.length);await c.close();}
 console.log(bad?`${bad} failures`:'all book checks passed');await b.close();srv.close();});

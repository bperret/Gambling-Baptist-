// Navigation: five tabs reach every page in two taps; every link lands on a real section (h2 or h3) of its page;
// manager names open member pages; folds open on a link; tap targets; no sideways scroll; no old More sheet.
// Usage: node checks/nav.js sim out-folder
const {chromium}=require(require("child_process").execSync("npm root -g").toString().trim()+"/playwright");const http=require('http'),fs=require('fs'),path=require('path');
const S=process.argv[2],O=process.argv[3]||S;
const VIEWS=["home","standings","pews","land","week","prophets","advisor","chart","gifts","work","glean","members","rivals","history","trades","moves","draft"];
const srv=http.createServer((q,r)=>{const f=path.join(S,q.url.split('?')[0].replace(/^\/$/,'/index.html'));if(fs.existsSync(f)){r.writeHead(200);r.end(fs.readFileSync(f));}else{r.writeHead(404);r.end('{}');}}).listen(8807,async()=>{
 const b=await chromium.launch();let bad=0;const fail=m=>{bad++;console.log('FAIL',m);};
 for(const me of [null,'732454374621724672'])for(const scheme of ['light','dark'])for(const width of [360,390,768]){
  if(me===null&&(scheme==='dark'||width!==390))continue;
  const c=await b.newContext({viewport:{width,height:844},colorScheme:scheme});const p=await c.newPage();p.on('pageerror',e=>fail('pageerror '+e.message));
  await p.addInitScript(u=>{if(u)localStorage.setItem('gb-me',u);else localStorage.removeItem('gb-me');},me);
  await p.goto('http://localhost:8807/#home');await p.waitForTimeout(1500);
  if(await p.$('.sheet, #moreBtn'))fail('old More sheet still present');
  // Two taps: tab, then page bar
  const reach=new Set();
  const tabs=await p.$$eval(width>=720?'nav.tabs a[data-hub]':'nav.bottom a[data-hub]',a=>a.map(x=>x.getAttribute('href')));
  if(tabs.length!==5)fail('tabs '+tabs.length);
  for(const t of tabs){await p.goto('http://localhost:8807/'+t);await p.waitForTimeout(500);reach.add(t.slice(1));(await p.$$eval('.hub a',a=>a.map(x=>x.getAttribute('href').slice(1)))).forEach(v=>reach.add(v));}
  // Trades closed (after the deadline): the Trade Advisor is hidden, Moves opens on Gleanings, and nothing links to it
  const closed=!reach.has('advisor'), PAGES=closed?VIEWS.filter(v=>v!=='advisor'):VIEWS;
  if(closed){const mv=tabs.find(t=>['#glean','#advisor','#chart','#gifts','#work'].includes(t));if(mv!=='#glean')fail('trades closed but Moves opens on '+mv);
   await p.goto('http://localhost:8807/#advisor');await p.waitForTimeout(700);const hh=await p.evaluate(()=>location.hash+' '+(document.querySelector('#view h2')||{}).textContent);if(!hh.endsWith(' Gleanings'))fail('#advisor did not show Gleanings: '+hh);}
  PAGES.forEach(v=>{if(!reach.has(v))fail(`${v} not reachable in two taps`);});
  // Collect every section link on every page and check its target
  const targets=new Map();
  for(const v of PAGES){
   await p.goto('http://localhost:8807/#'+v);await p.waitForTimeout(v==='land'?2500:900);
   if(closed){const tr=await p.$$eval('[data-go="advisor"], [data-pcshop], [data-tvadd], [data-gpartner], [data-idea], [data-shop]',a=>a.length);if(tr)fail(`${v}: ${tr} trade-builder links while trades are closed`);}
   if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))fail(`overflow ${v} ${scheme} ${width}`);
   const small=await p.$$eval('.hub a, .next .go, .jump button, details.fold > summary',a=>a.filter(x=>x.offsetParent&&x.getBoundingClientRect().height<43.5).map(x=>x.textContent.trim().slice(0,30)));
   if(small.length)fail(`${v}: small targets ${small.slice(0,4).join(' / ')}`);
   const links=await p.$$eval('[data-go]',a=>a.map(x=>[x.dataset.go,x.dataset.sec||'']));
   links.forEach(([g,sc])=>{const k=g+'|'+sc;if(!targets.has(k))targets.set(k,v);});
   if(v==='home'&&me){} 
  }
  for(const [k,from] of targets){const [g,sc]=k.split('|');if(!PAGES.includes(g)&&g!=='vigil'){fail(`${from}: link to unknown page ${g}`);continue;}
   if(!sc)continue;
   await p.goto('http://localhost:8807/#'+g);await p.waitForTimeout(g==='land'?2500:700);
   const ok=await p.evaluate(t=>[...document.querySelectorAll('#view h2, #view h3')].some(h=>h.textContent===t),sc);
   if(!ok)fail(`${from}: "${sc}" is not a section on ${g}`);}
  // A link into a folded section opens it
  await p.goto('http://localhost:8807/#home');await p.waitForTimeout(800);
  const t1=await p.$('[data-go="history"][data-sec="Elo Ratings"]');if(t1){await t1.click();await p.waitForTimeout(800);const open=await p.evaluate(()=>{const h=[...document.querySelectorAll('#view h2')].find(x=>x.textContent==='Elo Ratings');const d=h&&h.closest('details');return !d||d.open;});if(!open)fail('link did not open the folded section');}
  // Manager names open member pages
  await p.goto('http://localhost:8807/#standings');await p.waitForTimeout(900);
  const m=await p.$('#view [data-mem]');if(!m)fail('no manager links on Standings');else{const uid=await m.getAttribute('data-mem');await m.click();await p.waitForTimeout(800);const h=await p.evaluate(()=>location.hash);const sel=await p.$eval('#member',e=>e.value).catch(()=>null);if(h!=='#members'||sel!==uid)fail(`manager link went to ${h} ${sel}`);}
  if(width===390&&scheme==='light'&&me){await p.goto('http://localhost:8807/#standings');await p.waitForTimeout(900);await p.screenshot({path:`${O}/nav-standings.png`});await p.goto('http://localhost:8807/#members');await p.waitForTimeout(900);await p.screenshot({path:`${O}/nav-members.png`});await p.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));await p.waitForTimeout(300);await p.screenshot({path:`${O}/nav-next.png`});}
  console.log(me?'me':'no one',scheme,width,'links checked',targets.size);await c.close();}
 console.log(bad?`${bad} failures`:'all nav checks passed');await b.close();srv.close();});

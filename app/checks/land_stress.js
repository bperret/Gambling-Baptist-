const {chromium}=require(require("child_process").execSync("npm root -g").toString().trim()+"/playwright");const http=require('http'),fs=require('fs'),path=require('path');
// Playoff Simulator stress test (Dec 11): every quick path for every team, then every pick, as the commissioner. node checks/land_stress.js sim
const R=process.argv[2];
const srv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));if(fs.existsSync(f)){r.writeHead(200);r.end(fs.readFileSync(f));}else{r.writeHead(404);r.end();}}).listen(8794,async()=>{
 const b=await chromium.launch();const c=await b.newContext({viewport:{width:1063,height:600}});const p=await c.newPage();
 p.on('console',m=>{if(m.text().startsWith('STACK'))console.log(JSON.stringify(m.text()).slice(0,1500));});p.on('pageerror',e=>console.log('PE',e.message));
 await c.addInitScript(()=>{window.claude={use:k=>Promise.resolve(k==='user'?{canEdit:()=>Promise.resolve(true)}:null)};});
 await p.goto('http://localhost:8794/#land');await p.waitForTimeout(3500);
 const opts=await p.$$eval('#landTeam option',o=>o.map(x=>x.value));
 for(const pre of ['win','lose','rand','dog','fav','clear']){ for(const t of opts.slice(0,12)){ await p.selectOption('#landTeam',t).catch(()=>{});await p.waitForTimeout(300); await p.click(`button[data-lpre="${pre}"]`).catch(e=>console.log('noclick',pre));await p.waitForTimeout(900);
   const bad=await p.evaluate(()=>document.querySelector('#view').textContent.includes('did not load')); if(bad){console.log('FAIL at',pre,t);break;} } }
 // single picks
 const btns=await p.$$('button[data-lpick]'); console.log('pick buttons',btns.length);
 for(let i=0;i<btns.length;i++){const bs=await p.$$('button.pl-side');if(!bs[i])break;await bs[i].click();await p.waitForTimeout(900);const bad=await p.evaluate(()=>document.querySelector('#view').textContent.includes('did not load'));if(bad){console.log('FAIL pick',i);break;}}
 console.log('done');await b.close();srv.close();});

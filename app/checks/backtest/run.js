const {chromium}=require(require("child_process").execSync("npm root -g").toString().trim()+"/playwright");const http=require('http'),fs=require('fs'),path=require('path');
const R=path.join(__dirname,'..','..','sim','bt'),cuts=process.argv.slice(2);
const srv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]));if(fs.existsSync(f)&&fs.statSync(f).isFile()){r.writeHead(200);r.end(fs.readFileSync(f));}else{r.writeHead(404);r.end();}}).listen(8799,async()=>{
 const b=await chromium.launch();
 for(const W of cuts){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(`http://localhost:8799/w${W}/index.html#standings`);await p.waitForTimeout(4000);
  const out=await p.evaluate(()=>{const M=window.__stm();const s=M.latest;const eng=window.__exd(true);const pp=window.__ppOf(s);
   const games=pp.sched.map(g=>({w:g.w,a:g.a,b:g.b,lean:pp.lean?pp.lean[pp.gKey(g)]:null,ma:eng?eng.mean(g.a,g.w,null):null,mb:eng?eng.mean(g.b,g.w,null):null}));
   const sd={};Object.entries(pp.model).forEach(([u,m])=>{sd[u]={sd:m.sd,hist:m.mean};});
   return {lastW:s.regWeeks[s.regWeeks.length-1],scale:eng&&eng.scale,roster:pp.roster,games,sd,odds:pp.odds,uids:s.uids,ro:s.rosterOwner};});
  fs.writeFileSync(`${R}/out${W}.json`,JSON.stringify(out));console.log('cut',W,'lastW',out.lastW,'games',out.games.length,'roster',out.roster,'scale',out.scale,'errs',errs.slice(0,3));await p.close();}
 await b.close();srv.close();});

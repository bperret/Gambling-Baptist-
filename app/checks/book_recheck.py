# Independent recheck of the Book of Numbers (written from the spec, not the app code).
# Usage: python3 checks/book_recheck.py data.json hurt.json out.json
import json,sys,collections
d=json.load(open(sys.argv[1]));H=json.load(open(sys.argv[2]))
S=[s for s in d['seasons'] if s['league']['season']=='2026'][0]
P=d['players'];act=d['projections']['act'];U=d['projections']['usage']['weeks'];F=d['projections']['usage']['fields']
iS,iT,iG=F.index('snp'),F.index('tsnp'),F.index('gp')
pws=S['league']['settings'].get('playoff_week_start') or 15
weeks=sorted(int(w) for w in S['matchups'] if int(w)<pws and any(m.get('points') for m in S['matchups'][w]))
pos=lambda p:(P.get(p) or [None,None])[1];nflt=lambda p:(P.get(p) or [None,None,None])[2]
ro={r['roster_id']:r['owner_id'] for r in S['rosters']};rids=sorted(ro)
hurt={(int(w),p) for w,l in H['weeks'].items() for p in l}
nS=len(S['matchups'][str(weeks[0])][0]['starters'])
elig=[]
for i in range(nS):
  c=collections.Counter(pos(r['starters'][i]) for w in S['matchups'] for r in S['matchups'][w] if r.get('starters') and r['starters'][i] not in (None,'0') and pos(r['starters'][i]))
  n=sum(c.values());e={k for k,v in c.items() if v/n>=.02}
  if len(e&{'RB','WR','TE'})>=2:e|={'RB','WR','TE'}
  elig.append(e)
order=sorted(range(nS),key=lambda i:len(elig[i]))
def opt(roster,pts):
  av=sorted(roster,key=lambda p:-pts(p));used=set();t=0
  for i in order:
    for p in av:
      if p not in used and pos(p) in elig[i]: used.add(p);t+=pts(p);break
  return t
D={r:[] for r in rids}
for k in S['picks']: D[k['roster_id']].append(str(k['player_id']))
u=lambda w,p:U.get(str(w),{}).get(p)
played=lambda w,p:bool(u(w,p) and u(w,p)[iG])
tp={w:{v[0] for v in U.get(str(w),{}).values() if v and v[iG]} for w in weeks}
def missed(w,p):
  if w not in tp or pos(p) in (None,'DEF','K') or played(w,p): return False
  v=u(w,p); return bool((v and v[0] in tp[w]) or nflt(p) in tp[w])
ppg={}
def PPG(p):
  if p not in ppg:
    g=[act.get(str(w),{}).get(p,0) for w in weeks if played(w,p)];ppg[p]=sum(g)/len(g) if g else 0
  return ppg[p]
def share(w,p): v=u(w,p); return v[iS]/v[iT] if v and v[iG] and v[iT] else None
us={}
def usual(p):
  if p not in us:
    sh=sorted(x for x in (share(w,p) for w in weeks) if x is not None);us[p]=sh[len(sh)//2] if sh else 0
  return us[p]
def le(w,p):
  x=share(w,p)
  if x is None or pos(p) in ('DEF','K') or usual(p)<.4 or x>=.6*usual(p): return 0
  return 1-x/usual(p) if ((w,p) in hurt or (w+1,p) in hurt or missed(w+1,p)) else 0
def healthy(w,p,w0):
  a=act.get(str(w),{}).get(p,0)
  if w0<w and all(missed(x,p) for x in range(w0,w+1)): return a
  if w0==w and w>weeks[0] and missed(w,p) and missed(w-1,p): return a
  if missed(w,p) and PPG(p)>0: return PPG(p)
  e=le(w,p); return a+PPG(p)*e if e else a
J={r:{} for r in rids};prev={r:set() for r in rids};R={r:collections.Counter() for r in rids}
wins=collections.Counter();ap=collections.Counter()
for w in weeks:
  M=S['matchups'][str(w)];L={}
  for m in M:
    r=m['roster_id'];ros=[str(p) for p in m['players'] or []]
    for p in ros:
      if p not in prev[r]: J[r][p]=w
    prev[r]=set(ros)
    L[r]=dict(Dh=opt(D[r],lambda p:healthy(w,p,weeks[0])),Oh=opt(ros,lambda p:healthy(w,p,J[r].get(p,w))),O=opt(ros,lambda p:(m.get('players_points') or {}).get(p,0)),S=m['points'])
    opp=[o for o in M if o['matchup_id']==m['matchup_id'] and o is not m][0]
    wins[r]+=1 if m['points']>opp['points'] else .5 if m['points']==opp['points'] else 0
    ap[r]+=sum(1 if m['points']>o['points'] else .5 if m['points']==o['points'] else 0 for o in M if o is not m)/(len(M)-1)
  av={k:sum(x[k] for x in L.values())/len(L) for k in ['Dh','Oh','O','S']}
  for r,x in L.items():
    R[r]['draft']+=x['Dh']-av['Dh'];R[r]['moves']+=(x['Oh']-x['Dh'])-(av['Oh']-av['Dh']);R[r]['absence']+=(x['O']-x['Oh'])-(av['O']-av['Oh']);R[r]['lineup']+=(x['S']-x['O'])-(av['S']-av['O']);R[r]['pts']+=x['S']-av['S']
n=len(weeks);k=sum(R[r]['pts']*(ap[r]-n/2) for r in rids)/sum(R[r]['pts']**2 for r in rids)
out={}
for r in rids:
  f={q:R[r][q]*k for q in ['draft','moves','lineup','absence']};f['boom']=(ap[r]-n/2)-sum(f.values());f['sched']=wins[r]-ap[r]
  out[ro[r]]=dict(wins=wins[r],**{q:round(v,4) for q,v in f.items()})
json.dump({'ppw':1/k,'weeks':weeks,'rows':out},open(sys.argv[3],'w'),indent=1)
print('recheck ppw',round(1/k,1),'weeks',weeks[0],'-',weeks[-1])

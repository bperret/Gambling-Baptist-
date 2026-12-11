import json,math,statistics as st,os
APP=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); os.chdir(os.path.join(APP,'sim','bt'))
D=json.load(open(os.path.join(APP,'data.json')));s=[x for x in D['seasons'] if x['league']['season']=='2026'][0]
ro={r['roster_id']:r['owner_id'] for r in s['rosters']}
act={}
for w,ms in s['matchups'].items():
    for m in ms: act[(int(w),ro[m['roster_id']])]=m['points']
Phi=lambda z:0.5*(1+math.erf(z/math.sqrt(2)))
def rows(cuts,latest=False):
    R=[]
    for W in cuts:
        o=json.load(open(f'out{W}.json'))
        for g in o['games']:
            w=g['w']
            if w>13: continue
            if latest and w>W+2: continue
            a,b=act.get((w,g['a'])),act.get((w,g['b']))
            if a is None or b is None: continue
            R.append(dict(W=W,w=w,lean=g['lean'],ma=g['ma'],mb=g['mb'],a=a,b=b,y=1 if a>b else 0,sda=o['sd'][g['a']]['sd'],sdb=o['sd'][g['b']]['sd'],ha=o['sd'][g['a']]['hist'],hb=o['sd'][g['b']]['hist']))
    return R
def report(R,label):
    n=len(R); y=[r['y'] for r in R]
    cl=lambda p:min(max(p,0.01),0.99)
    brier=lambda P:sum((p-t)**2 for p,t in zip(P,y))/n
    ll=lambda P:-sum(math.log(cl(p)) if t else math.log(1-cl(p)) for p,t in zip(P,y))/n
    P=[r['lean'] for r in R]
    Ph=[Phi((r['ha']-r['hb'])/math.sqrt(r['sda']**2+r['sdb']**2)) for r in R]
    print(f'\n== {label}: {n} games')
    print(f' engine odds:      Brier {brier(P):.3f}  log loss {ll(P):.3f}  favorite won {sum((p>.5)==t for p,t in zip(P,y))}/{n}')
    print(f' points-to-date:   Brier {brier(Ph):.3f}  log loss {ll(Ph):.3f}')
    print(f' coin flip:        Brier 0.250  log loss 0.693')
    # calibration slope: P' = sigmoid(k*logit(P)); find k minimizing log loss
    lg=lambda p:math.log(cl(p)/(1-cl(p)))
    ks=[x/100 for x in range(5,301)]
    kb=min(ks,key=lambda k:ll([1/(1+math.exp(-k*lg(p))) for p in P])); print(f' best stretch factor on engine odds: {kb:.2f} (1.00 = right, under 1 = too confident)')
    # profile 80% range
    base=ll([1/(1+math.exp(-kb*lg(p))) for p in P])*n
    rng=[k for k in ks if ll([1/(1+math.exp(-k*lg(p))) for p in P])*n-base<=1.35]; print(f'   likely range {rng[0]:.2f} to {rng[-1]:.2f}')
    for lo,hi in [(.5,.6),(.6,.7),(.7,.8),(.8,1.01)]:
        sel=[(max(p,1-p),t if p>=.5 else 1-t) for p,t in zip(P,y) if lo<=max(p,1-p)<hi]
        if sel: print(f'   favorite at {int(lo*100)}-{int(min(hi,1)*100)}%: n {len(sel)}, said {100*st.mean(x for x,_ in sel):.0f}%, won {100*st.mean(t for _,t in sel):.0f}%')
    res=[r['a']-r['ma'] for r in R]+[r['b']-r['mb'] for r in R]
    print(f' team score minus engine mean: bias {st.mean(res):+.1f}, SD {st.pstdev(res):.1f}; engine uses team SD avg {st.mean([r["sda"] for r in R]+[r["sdb"] for r in R]):.1f}')
    m=[r['ma'] for r in R]+[r['mb'] for r in R]; a=[r['a'] for r in R]+[r['b'] for r in R]
    mm,am=st.mean(m),st.mean(a); cov=sum((x-mm)*(z-am) for x,z in zip(m,a))/len(m); slope=cov/st.pvariance(m); corr=cov/st.pstdev(m)/st.pstdev(a)
    print(f' actual on engine mean: slope {slope:.2f} (1.00 = gaps right size), correlation {corr:.2f}; SD of engine means {st.pstdev(m):.1f}')
    # implied best SD of the difference from engine means
    def nll(sd): return -sum(math.log(cl(Phi((r['ma']-r['mb'])/sd))) if r['y'] else math.log(cl(1-Phi((r['ma']-r['mb'])/sd))) for r in R)
    b=min(range(10,300),key=nll); print(f' best-fit per-team SD around engine means: {b/math.sqrt(2):.0f}')
for W in (5,7,9,11): report(rows([W]),f'cut after Week {W}, all later weeks through 13')
report(rows([5,7,9,11],latest=True),'each week from the latest cut (1 to 2 weeks ahead, no overlap)')
report(rows([5,7,9,11]),'all cuts pooled (weeks overlap)')
print('\n== per team, latest-cut rows: actual minus engine mean')
R=rows([5,7,9,11],latest=True); names={u['user_id']:u['display_name'] for u in s['users']}
acc={}
for r in R:
    o=json.load(open(f"out{r['W']}.json"))
for W in (5,7,9,11):
    o=json.load(open(f'out{W}.json'))
    for g in o['games']:
        if g['w']>13 or g['w']>W+2: continue
        for u,m in ((g['a'],g['ma']),(g['b'],g['mb'])): acc.setdefault(u,[]).append(act[(g['w'],u)]-m)
for u,v in sorted(acc.items(),key=lambda kv:st.mean(kv[1])): print(f' {names[u][:15]:15} {st.mean(v):+6.1f} over {len(v)} weeks (SE {st.pstdev(v)/math.sqrt(len(v)):.1f})')

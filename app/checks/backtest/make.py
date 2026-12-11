# Odds backtest (Dec 11, 2026). From app/: build, make sim/ with checks/hook.py, then
#   python3 checks/backtest/make.py 5 7 9 11 && node checks/backtest/run.js 5 7 9 11 && python3 checks/backtest/eval.py
# Cuts the 2026 data after each week given (scores, trades, projections, trade values; calls removed; players who missed
# the cut week count as Out), reruns the real engine, and scores its game odds on later weeks.
import json,sys,os,copy,re
import os
APP=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); OUT=os.path.join(APP,'sim','bt')
html=open(f'{APP}/sim/index.html').read()
# empty the 2026 commissioner's calls in the executable script (the JSON copy is escaped, so it does not match)
k='const EX_CALLS = { "2026": {'; i=html.find(k); assert i>0 and html.count(k)==1
j=i+len(k)-1; dep=0
for p in range(j,len(html)):
    c=html[p]
    if c=='{': dep+=1
    elif c=='}':
        dep-=1
        if dep==0: end=p; break
html=html[:j]+'{}'+html[end+1:]
h='window.__gbExodus=()=>{'; assert h in html
html=html.replace(h,'window.__ppOf=x=>ppOf(x);window.__stm=()=>st.model;'+h,1)
D=json.load(open(f'{APP}/data.json')); V=json.load(open(f'{APP}/values.json')); H=json.load(open(f'{APP}/hurt.json'))
for W in map(int,sys.argv[1:]):
    d=copy.deepcopy(D); s=[x for x in d['seasons'] if x['league']['season']=='2026'][0]
    full=s['matchups']
    s['schedule']={str(w):[{'roster_id':m['roster_id'],'matchup_id':m['matchup_id']} for m in full[str(w)]] for w in range(W+1,15) if str(w) in full}
    s['schedule'].update({k2:v for k2,v in D['seasons'][[x['league']['season'] for x in D['seasons']].index('2026')]['schedule'].items() if int(k2)>13})
    s['matchups']={k2:v for k2,v in full.items() if int(k2)<=W}
    s['league']['settings']['last_scored_leg']=W
    s['transactions']={k2:v for k2,v in s['transactions'].items() if int(k2)<=W}
    s['league']['status']='in_season'
    p=d['projections']; p['week']=W+1
    p['weeks']={k2:v for k2,v in p['weeks'].items() if int(k2)<=W+1}
    p['act']={k2:v for k2,v in p['act'].items() if int(k2)<=W}
    p['usage']['weeks']={k2:v for k2,v in p['usage']['weeks'].items() if int(k2)<=W}
    p['pts']=p['weeks'].get(str(W+1),{}); p['future']={}
    p['games']={}
    d['state']['week']=W+1; d['live']={}
    # injuries known at the cut: players who missed week W count as Out
    d['injuries']={pid:{'s':'Out','pr':None} for pid in H['weeks'].get(str(W),[])}
    v=copy.deepcopy(V); v['weeks']=[x for x in v['weeks'] if not (str(x['season'])=='2026' and int(x['week'])>W)]
    h2=copy.deepcopy(H); h2['weeks']={k2:x for k2,x in H['weeks'].items() if int(k2)<=W}; h2['through']=W
    o=f'{OUT}/w{W}'; os.makedirs(o,exist_ok=True)
    open(f'{o}/index.html','w').write(html)
    for n,x in (('data.json',d),('values.json',v),('hurt.json',h2)): json.dump(x,open(f'{o}/{n}','w'))
    json.dump(json.load(open(f'{APP}/notes.json')),open(f'{o}/notes.json','w'))
    print('built',W,len(s['schedule']),'sched weeks',len(d['injuries']),'out')

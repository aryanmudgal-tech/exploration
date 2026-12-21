#!/usr/bin/env python3
"""Controls. (1) zeros removed from the state-versus-EPA comparison; (2) shifted-date placebo for the match rate;
(3) independent recount of the headline number in SQL.  Counts only.
Usage: python3 -I 14_controls.py EPA_CURRENT_DIR NPDES_DIR STATE_JSON..."""
import sys, csv, re, json, collections, datetime as dt, random, sqlite3
csv.field_size_limit(10**9); C,N,files=sys.argv[1],sys.argv[2],sys.argv[3:]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
def anyd(s):
    s=str(s or '').strip(); m=re.match(r'(\d{1,2})/(\d{1,2})/(\d{4})',s)
    if m: return dt.date(int(m[3]),int(m[1]),int(m[2]))
    m=re.match(r'(\d{4})-(\d\d)-(\d\d)',s); return dt.date(int(m[1]),int(m[2]),int(m[3])) if m else None
num=lambda s:(lambda m: float(m[0].replace(',','')) if m else None)(re.search(r'\d[\d,]*(?:\.\d+)?',str(s or '')))
AM=re.compile(r'(?:QUANTITY\s*:\s*(\d[\d,]*(?:\.\d+)?))|(?:(\d[\d,]*(?:\.\d+)?)\s*(?:gal|gallons?)\b)',re.I)
pat=re.compile(r'overflow|sso|cso|bypass|spill|unauthorized discharge|unpermitted discharge|sewage',re.I)
V=collections.defaultdict(list); con=sqlite3.connect(':memory:'); con.execute('create table v(p,d,q)'); con.execute('create table e(p,d)')
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    if r['NPDES_ID'][:2]=='GA' and pat.search(r['VIOLATION_DESC'] or ''):
        d=anyd(r['SINGLE_EVENT_VIOLATION_DATE']); m=AM.search(r['SINGLE_EVENT_VIOLATION_COMMENT'] or '')
        if d and m: q=num(m[1] or m[2]); V[(r['NPDES_ID'],d)].append(q); con.execute('insert into v values(?,?,?)',(r['NPDES_ID'],d.isoformat(),q))
E=collections.Counter()
for r in rows(C+'/sewer_overflow_bypass_report_events.csv'):
    if r['permit_identifier'].startswith('GA'): k=(r['permit_identifier'],dt.date.fromisoformat(r['sewer_overflow_bypass_start_datetime'][:10])); E[k]+=1; con.execute('insert into e values(?,?)',(k[0],k[1].isoformat()))
S={}
for f in files:
    D=json.load(open(f))['data']; print(f.split('/')[-1],'rows',len(D),'number given',sum(num(r.get('F')) is not None for r in D),'zero',sum(num(r.get('F'))==0 for r in D))
    for r in D:
        p=(r.get('H') or '').strip().upper(); d=anyd(r.get('B'))
        if p and d: S[(p,d,(r.get('E') or '').strip().lower())]=num(r.get('F'))
K=collections.defaultdict(list)
for (p,d,_),q in S.items():
    if q: K[(p,d)].append(q)
P=[k for k in K if any(V.get(k,()))]; same=lambda a,b:abs(a-b)<=.5
hit=sum(any(same(a,b) for a in K[k] for b in V[k] if b) for k in P); T=[k for k in P if k in E]; ht=sum(any(same(a,b) for a in K[k] for b in V[k] if b) for k in T)
print('(1) zeros removed: state permit-days with an amount above zero',len(K),'; EPA comment amount above zero too',len(P),'; identical',hit,'; also in the overflow file',len(T),'identical',ht)
random.seed(3); w=[V[k] for k in P]; z=[]
for _ in range(500): random.shuffle(w); z.append(sum(any(same(a,b) for a in K[k] for b in v if b) for k,v in zip(P,w)))
print('    shuffle control: mean',round(sum(z)/len(z),2),'max',max(z),'of',len(P))
print('(2) permit-days in the overflow file with a comment amount on the same permit, by date shift')
big=collections.Counter()
for (p,d),n in E.items(): big[p]+=n
for s in (0,7,14,28,-7,-14,-28):
    a=sum((p,d+dt.timedelta(days=s)) in V for p,d in E); sm=[k for k in E if big[k[0]]<20]; b=sum((p,d+dt.timedelta(days=s)) in V for p,d in sm)
    print('    shift %+3d days: %4d of %d (%.0f%%); permits with under 20 events: %d of %d (%.0f%%)'%(s,a,len(E),100*a/len(E),b,len(sm),100*b/len(sm)))
q='''with a as (select p,d,count(*) n from e group by p,d), b as (select p,d,count(*) m from v group by p,d)
select count(*), sum(n), sum(case when m>0 then 1 else 0 end), sum(min(n,coalesce(m,0))) from a left join b using(p,d)'''
print('(3) SQL recount: permit-days, events, permit-days with an amount, events that can take an amount =',con.execute(q).fetchone())
print('    largest permit holds',max(big.values()),'events; excluding it, events that can take an amount:',(lambda t:'%d of %d'%t)((sum(min(n,len(V.get(k,()))) for k,n in E.items() if k[0]!=big.most_common(1)[0][0]),sum(n for k,n in E.items() if k[0]!=big.most_common(1)[0][0]))))

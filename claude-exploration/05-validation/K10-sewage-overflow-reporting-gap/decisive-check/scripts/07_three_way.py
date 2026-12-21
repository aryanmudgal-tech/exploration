#!/usr/bin/env python3
"""Three-way test on Georgia: the state's own published lists (saved snapshots), EPA's overflow file, and
the comment field of single-event violations in EPA's ICIS-NPDES national data set.
Does the EPA comment hold the same quantity as the state list for the same permit and date?
Prints counts only.  Usage: python3 -I 07_three_way.py EPA_CURRENT_DIR NPDES_DIR STATE_JSON..."""
import sys, csv, re, json, collections, datetime as dt, random
csv.field_size_limit(10**9)
C,N,files=sys.argv[1],sys.argv[2],sys.argv[3:]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
def num(s):
    m=re.search(r'\d[\d,]*(?:\.\d+)?',str(s) if s is not None else ''); return float(m[0].replace(',','')) if m else None
def anyd(s):
    s=str(s or '').strip()
    m=re.match(r'(\d{1,2})/(\d{1,2})/(\d{4})',s)
    if m: return dt.date(int(m[3]),int(m[1]),int(m[2]))
    m=re.match(r'(\d{4})-(\d\d)-(\d\d)',s)
    if m: return dt.date(int(m[1]),int(m[2]),int(m[3]))
    if re.match(r'^\d{5}(\.\d+)?$',s): return dt.date(1899,12,30)+dt.timedelta(days=int(float(s)))
    return None
# state lists: one record per distinct (permit, date, location) across snapshots; latest snapshot wins
S={}
for f in files:
    D=json.load(open(f))['data']; n=len(D); wq=sum(num(r.get('F')) is not None for r in D); wt=[r for r in D if (r.get('G') or '').strip()]
    print(f.split('/')[-1],'rows',n,'with a quantity',wq,'; rows with an overflow type (full report in)',len(wt),'of which with a quantity',sum(num(r.get('F')) is not None for r in wt))
    for r in D:
        p=(r.get('H') or '').strip().upper(); d=anyd(r.get('B'))
        if p and d: S[(p,d,(r.get('E') or '').strip().lower())]=num(r.get('F'))
K=collections.defaultdict(list)
for (p,d,_),q in S.items(): K[(p,d)].append(q)
print('distinct state rows over all snapshots',len(S),'with a quantity',sum(q is not None for q in S.values()),'permit-days',len(K))
E=collections.Counter()
for r in rows(C+'/sewer_overflow_bypass_report_events.csv'):
    if r['permit_identifier'][:2]=='GA': E[(r['permit_identifier'],dt.date.fromisoformat(r['sewer_overflow_bypass_start_datetime'][:10]))]+=1
V=collections.defaultdict(list); T=re.compile(r'QUANTITY\s*:\s*([^;]*)',re.I); G=re.compile(r'(\d[\d,]*(?:\.\d+)?)\s*(?:gal|gallons?)\b',re.I)
pat=re.compile(r'overflow|sso|bypass|spill|unauthorized discharge',re.I)
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    if r['NPDES_ID'][:2]=='GA' and pat.search(r['VIOLATION_DESC'] or ''):
        d=anyd(r['SINGLE_EVENT_VIOLATION_DATE']); c=r['SINGLE_EVENT_VIOLATION_COMMENT'] or ''; t=T.search(c); g=G.search(c)
        if d: V[(r['NPDES_ID'],d)].append(num(t[1]) if t else (num(g[1]) if g else None))
sq={k:v for k,v in K.items() if any(q is not None for q in v)}
print('state permit-days with a quantity',len(sq))
print('  also in EPA overflow file',sum(k in E for k in sq),'; also in EPA violations file',sum(k in V for k in sq),'; in both EPA files',sum(k in E and k in V for k in sq))
def same(a,b): return a is not None and b is not None and abs(a-b)<=max(0.5,0.001*a)
both=[k for k in sq if k in V and any(q is not None for q in V[k])]
hit=[k for k in both if any(same(a,b) for a in sq[k] for b in V[k])]
print('state permit-days with a quantity that also have an EPA violation quantity',len(both),'; at least one identical number',len(hit))
b1=[k for k in both if len([q for q in sq[k]])==1 and len(V[k])==1]; print('  one row on each side',len(b1),'; identical number',sum(same(sq[k][0],V[k][0]) for k in b1))
be=[k for k in both if k in E]; print('  of those, also in the overflow file (volume column blank there)',len(be),'; identical number',sum(k in hit for k in be))
# chance control: shuffle the EPA quantities between permit-days
random.seed(1); vals=[V[k] for k in both]; r=[]
for _ in range(200): random.shuffle(vals); r.append(sum(any(same(a,b) for a in sq[k] for b in v) for k,v in zip(both,vals)))
if r: print('  chance control (200 shuffles): mean identical',round(sum(r)/len(r),2),'max',max(r))

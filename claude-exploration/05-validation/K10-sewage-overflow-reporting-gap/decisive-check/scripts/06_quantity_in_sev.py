#!/usr/bin/env python3
"""Record-level test. For each Georgia event in EPA's overflow file, is there a single-event violation in
EPA's ICIS-NPDES national data set for the same permit and date, and does its comment state a quantity?
Prints counts only (no comment text, no locations).
Usage: python3 -I 06_quantity_in_sev.py EPA_CURRENT_DIR NPDES_DIR"""
import sys, csv, re, collections, datetime as dt
csv.field_size_limit(10**9)
C,N=sys.argv[1],sys.argv[2]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
def d(s):
    m=re.match(r'(\d\d)/(\d\d)/(\d{4})',s or ''); return dt.date(int(m[3]),int(m[1]),int(m[2])) if m else None
pat=re.compile(r'overflow|sso|bypass|spill|unauthorized discharge|unpermitted discharge|sewage',re.I)
TPL=re.compile(r'QUANTITY\s*:\s*([^;]*)',re.I)
GAL=re.compile(r'(\d[\d,]*(?:\.\d+)?)\s*(?:gal|gallons?)\b',re.I)
def num(s):
    m=re.search(r'\d[\d,]*(?:\.\d+)?',s or ''); return float(m[0].replace(',','')) if m else None
sev=[]
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    if r['NPDES_ID'][:2]!='GA' or not pat.search(r['VIOLATION_DESC'] or ''): continue
    x=d(r['SINGLE_EVENT_VIOLATION_DATE'])
    if not x: continue
    c=r['SINGLE_EVENT_VIOLATION_COMMENT'] or ''
    t=TPL.search(c); kind='none'; q=None
    if t:
        q=num(t[1]); kind='template' if q is not None else 'template-empty'
    elif GAL.search(c): q=num(GAL.search(c)[1]); kind='gallons-text'
    elif c.strip(): kind='text-no-amount'
    sev.append(dict(p=r['NPDES_ID'],d=x,q=q,kind=kind,id=r['NPDES_VIOLATION_ID'],code=r['VIOLATION_CODE'],ag=r['SINGLE_EVENT_AGENCY_TYPE_CODE'],end=d(r['SINGLE_EVENT_END_DATE'])))
cut=dt.date(2025,4,1)
late=[s for s in sev if s['d']>=cut]
print('Georgia overflow-type single-event violations dated from 2025-04-01:',len(late),'permits',len({s['p'] for s in late}))
print('  comment form',collections.Counter(s['kind'] for s in late))
f=[s['d'] for s in sev if s['kind'].startswith('template')]; print('  "QUANTITY:" template first and last date',min(f),max(f),'rows',len(f))
print('  with a number',sum(s['q'] is not None for s in late),'of',len(late),'; greater than zero',sum((s['q'] or 0)>0 for s in late))
print('  agency codes',collections.Counter(s['ag'] for s in late))
ev=[r for r in rows(C+'/sewer_overflow_bypass_report_events.csv') if r['permit_identifier'][:2]=='GA']
E=[dict(p=r['permit_identifier'],d=dt.date.fromisoformat(r['sewer_overflow_bypass_start_datetime'][:10])) for r in ev]
print('Georgia events in the overflow file',len(E),'permits',len({e['p'] for e in E}))
def match(tol):
    """one-to-one: exact dates first, then nearest within tol days"""
    pool=collections.defaultdict(list)
    for i,s in enumerate(sev): pool[(s['p'],s['d'])].append(i)
    for k in pool: pool[k].sort(key=lambda i:(sev[i]['q'] is None))
    used=set(); out={}
    for t in range(0,tol+1):
        for i,e in enumerate(E):
            if i in out: continue
            for k in ([0] if t==0 else [t,-t]):
                for j in pool.get((e['p'],e['d']+dt.timedelta(days=k)),()):
                    if j not in used: used.add(j); out[i]=j; break
                if i in out: break
    return out
for tol in (0,1):
    m=match(tol); q=[sev[j]['q'] for j in m.values()]
    print('one-to-one match, tolerance',tol,'day(s):',len(m),'of',len(E),'; with a quantity number',sum(x is not None for x in q),'; above zero',sum((x or 0)>0 for x in q))
m=match(1)
# strict view: keys where counts agree, so pairing is unambiguous
ce=collections.Counter((e['p'],e['d']) for e in E); cs=collections.defaultdict(list)
for s in sev: cs[(s['p'],s['d'])].append(s)
u=[k for k,v in ce.items() if v==1 and len(cs[k])==1]; 
print('unambiguous permit-day keys (one event, one violation):',len(u),'; with a quantity number',sum(cs[k][0]['q'] is not None for k in u))
eq=sum(1 for k,v in ce.items() if v==len(cs[k])); print('permit-day keys in overflow file',len(ce),'; keys with the same number of rows in both files',eq)
allq=[k for k in ce if cs[k] and all(s['q'] is not None for s in cs[k])]; print('permit-day keys where every matching violation has a quantity',len(allq),'of',len(ce))
v=sorted(sev[j]['q'] for j in m.values() if sev[j]['q'] is not None)
print('quantities: n',len(v),'median',v[len(v)//2],'(amounts as entered, not validated)')
for y in (2025,2026):
    idx=[i for i,e in enumerate(E) if e['d'].year==y]; print('  start year',y,'events',len(idx),'matched',sum(i in m for i in idx),'with quantity',sum(i in m and sev[m[i]]['q'] is not None for i in idx))
print('permits with at least one matched quantity',len({E[i]['p'] for i,j in m.items() if sev[j]['q'] is not None}),'of',len({e['p'] for e in E}))
extra=[s for i,s in enumerate(sev) if s['d']>=cut and i not in set(m.values())]; print('violations from 2025-04-01 not paired with an overflow event',len(extra),collections.Counter(s['kind'] for s in extra))

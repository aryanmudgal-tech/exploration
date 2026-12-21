#!/usr/bin/env python3
"""(a) Why some Georgia overflow events have no partner violation; (b) the same test for Arizona and Kentucky;
(c) how many overflow-type violations nationally state an amount in the comment. Counts only.
Usage: python3 -I 08_residual_and_other_states.py EPA_CURRENT_DIR NPDES_DIR"""
import sys, csv, re, collections, datetime as dt, statistics as st
csv.field_size_limit(10**9)
C,N=sys.argv[1],sys.argv[2]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
def d(s):
    m=re.match(r'(\d\d)/(\d\d)/(\d{4})',s or ''); return dt.date(int(m[3]),int(m[1]),int(m[2])) if m else None
pat=re.compile(r'overflow|sso|cso|bypass|spill|unauthorized discharge|unpermitted discharge|sewage',re.I)
AMT=re.compile(r'QUANTITY\s*:\s*\d|\d[\d,\.]*\s*(?:gal|gallons?|mg\b|million gal)',re.I)
LL=re.compile(r'LATLONG\s*:\s*(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)',re.I)
sev=collections.defaultdict(list); nat=collections.defaultdict(lambda:[0,0,0]); allsev=collections.Counter()
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    x=d(r['SINGLE_EVENT_VIOLATION_DATE']); s=r['NPDES_ID'][:2]; c=r['SINGLE_EVENT_VIOLATION_COMMENT'] or ''
    if x and x>=dt.date(2019,1,1): allsev[(s,'all')]+=1
    if not x or not pat.search(r['VIOLATION_DESC'] or ''): continue
    m=LL.search(c); sev[s].append((r['NPDES_ID'],x,r['VIOLATION_CODE'],bool(AMT.search(c)),(float(m[1]),float(m[2])) if m else None))
    if x>=dt.date(2025,4,1): v=nat[s]; v[0]+=1; v[1]+=bool(c.strip()); v[2]+=bool(AMT.search(c))
ev=list(rows(C+'/sewer_overflow_bypass_report_events.csv'))
def E(s): return [(r['permit_identifier'],dt.date.fromisoformat(r['sewer_overflow_bypass_start_datetime'][:10]),r) for r in ev if r['permit_identifier'][:2]==s and r['sewer_overflow_bypass_start_datetime']]
G=E('GA'); late=[s for s in sev['GA'] if s[1]>=dt.date(2025,4,1)]
k3=collections.Counter((p,x,c) for p,x,c,a,l in late); print('(a) Georgia violations from 2025-04-01:',len(late),'distinct permit+date+code keys',len(k3),'max rows per key',max(k3.values()))
ce=collections.Counter((p,x) for p,x,_ in G); cs=collections.Counter((p,x) for p,x,c,a,l in late); amt=collections.Counter((p,x) for p,x,c,a,l in late if a)
print('  permit-days in overflow file',len(ce),'with one event',sum(v==1 for v in ce.values()),'with several',sum(v>1 for v in ce.values()),'holding',sum(v for v in ce.values() if v>1),'events')
one=[k for k,v in ce.items() if v==1]; many=[k for k,v in ce.items() if v>1]
print('  single-event permit-days with a violation the same day',sum(cs[k]>0 for k in one),'with an amount',sum(amt[k]>0 for k in one),'of',len(one))
print('  several-event permit-days with a violation the same day',sum(cs[k]>0 for k in many),'with an amount',sum(amt[k]>0 for k in many),'of',len(many),'; events there',sum(ce[k] for k in many),'violations there',sum(cs[k] for k in many),'amounts there',sum(amt[k] for k in many))
print('  upper bound of events that can have their own amount: sum over permit-days of min(events, amounts) =',sum(min(ce[k],amt[k]) for k in ce),'of',sum(ce.values()))
near=lambda k:[(k[0],k[1]+dt.timedelta(days=j)) for j in (-1,0,1)]
print('  permit-days with an amount within one day',sum(any(amt[q] for q in near(k)) for k in ce),'of',len(ce),'; with any violation within one day',sum(any(cs[q] for q in near(k)) for k in ce))
nov=[k for k in ce if not any(cs[q] for q in near(k))]; print('  permit-days with no violation within one day',len(nov))
# does the overflow file carry the event's own position?
o=collections.defaultdict(set); s2=collections.defaultdict(set)
for p,x,r in G:
    if r.get('latitude') or r.get('latitude_measure'): o[p].add((r.get('latitude') or r.get('latitude_measure'),r.get('longitude') or r.get('longitude_measure')))
for p,x,c,a,l in late:
    if l: s2[p].add(l)
mp=[p for p,n in collections.Counter(p for p,_,_ in G).items() if n>=5]
print('  permits with 5+ events',len(mp),': median distinct coordinates in overflow file',st.median(len(o[p]) for p in mp),', in violation comments',st.median(len(s2[p]) for p in mp))
for s in ('AZ','KY'):
    X=E(s); ks=collections.Counter((p,x) for p,x,_ in X); cs2=collections.Counter((p,x) for p,x,c,a,l in sev[s]); a2=collections.Counter((p,x) for p,x,c,a,l in sev[s] if a)
    print('(b)',s,'events',len(X),'permit-days',len(ks),'with a violation within one day',sum(any(cs2[q] for q in near(k)) for k in ks),'with an amount in the comment',sum(any(a2[q] for q in near(k)) for k in ks),'; overflow-type violations since 2019-09',sum(x>=dt.date(2019,9,1) for p,x,c,a,l in sev[s]))
print('(c) overflow-type violations dated from 2025-04-01 by state: rows, with comment, comment states an amount')
for s,v in sorted(nat.items(),key=lambda t:-t[1][2])[:14]: print('   ',s,v)
T=[sum(v[i] for v in nat.values()) for i in range(3)]; print('    all',T)

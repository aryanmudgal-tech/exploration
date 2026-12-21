#!/usr/bin/env python3
"""Second EPA holding: ICIS-NPDES national data set, single-event violations and data groups.
Do Georgia's overflow events of 2025-26 appear there, and does any text field carry a quantity?
Usage: python3 -I 05_icis_second_source.py EPA_CURRENT_DIR NPDES_DIR"""
import sys, csv, collections, re, datetime as dt
csv.field_size_limit(10**9)
C,N=sys.argv[1],sys.argv[2]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
cur=list(rows(C+'/sewer_overflow_bypass_report_events.csv'))
def d(s):
    m=re.match(r'(\d\d)/(\d\d)/(\d{4})',s or ''); return dt.date(int(m[3]),int(m[1]),int(m[2])) if m else None
pat=re.compile(r'overflow|sso|bypass|spill|unauthorized discharge|unpermitted discharge|sewage',re.I)
by=collections.defaultdict(collections.Counter); ga=[]; tot=collections.Counter()
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    s=r['NPDES_ID'][:2]; tot[s]+=1
    if pat.search(r['VIOLATION_DESC'] or ''):
        x=d(r['SINGLE_EVENT_VIOLATION_DATE'])
        by[s][x.year if x else 'none']+=1
        if s=='GA': ga.append((r,x))
print('single-event violation rows, all states',sum(tot.values()),'Georgia',tot['GA'])
print('Georgia overflow/bypass/spill-type rows',len(ga)); print('  by year',sorted(by['GA'].items(),key=lambda t:str(t[0]))[-14:])
print('  codes',collections.Counter((r['VIOLATION_CODE'],r['VIOLATION_DESC'][:70]) for r,x in ga).most_common(12))
q=re.compile(r'\d[\d,\.]*\s*(gal|mg\b|mgd|million)',re.I)
rec=[(r,x) for r,x in ga if x and x>=dt.date(2025,4,1)]
print('  dated 2025-04-01 or later',len(rec),'with a comment',sum(bool((r['SINGLE_EVENT_VIOLATION_COMMENT'] or '').strip()) for r,x in rec),'comment with a gallon amount',sum(bool(q.search(r['SINGLE_EVENT_VIOLATION_COMMENT'] or '')) for r,x in rec))
allga=[(r['SINGLE_EVENT_VIOLATION_COMMENT'] or '') for r,x in ga]; print('  all years: with comment',sum(bool(c.strip()) for c in allga),'gallon amount',sum(bool(q.search(c)) for c in allga))
ev=[(r['permit_identifier'],dt.date.fromisoformat(r['sewer_overflow_bypass_start_datetime'][:10])) for r in cur if r['permit_identifier'][:2]=='GA']
S=collections.defaultdict(set)
for r,x in ga:
    if x: S[r['NPDES_ID']].add(x)
hit=sum(any((p2+dt.timedelta(days=k)) in S.get(p,()) for k in (-1,0,1)) for p,p2 in ev)
print('Georgia events in the overflow file with a single-event violation on the same permit within one day:',hit,'of',len(ev))
print('other states, overflow-type single-event violations dated 2025-26:',{s:by[s][2025]+by[s][2026] for s in ('AZ','KY','IL','MS','TX','NC','FL','OH') })
g=collections.defaultdict(set)
for r in rows(N+'/NPDES_DATA_GROUPS.csv'):
    c=r['NPDES_DATA_GROUP_CODE']
    if c.startswith('G9'): g[(r['EXTERNAL_PERMIT_NMBR'][:2],c,r['NPDES_DATA_GROUP_DESC'][:80])].add(r['EXTERNAL_PERMIT_NMBR'])
for st in ('GA','AZ','KY','IL','MS'):
    print('permits flagged for overflow report data groups',st,{k[1]+' '+k[2]:len(v) for k,v in g.items() if k[0]==st})

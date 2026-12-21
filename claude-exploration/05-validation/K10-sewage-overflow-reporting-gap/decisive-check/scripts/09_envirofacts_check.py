#!/usr/bin/env python3
"""Does EPA's documented Envirofacts data service (data.epa.gov/dmapservice) serve the same violation rows and
quantities as the bulk file?  Small fixed-seed sample, 4 s between requests, replies cached in CACHE_DIR.
Prints totals only: no comment text, no record ids, no account names.
Usage: python3 -I 09_envirofacts_check.py EPA_CURRENT_DIR NPDES_DIR CACHE_DIR [N]"""
import sys, csv, re, json, os, random, subprocess, time, collections, datetime as dt
csv.field_size_limit(10**9); C,N,K=sys.argv[1:4]; n=int(sys.argv[4]) if len(sys.argv)>4 else 12; os.makedirs(K,exist_ok=True)
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
def d(s):
    m=re.match(r'(\d\d)/(\d\d)/(\d{4})',s or ''); return dt.date(int(m[3]),int(m[1]),int(m[2])) if m else None
T=re.compile(r'QUANTITY\s*:\s*(\d[\d,]*(?:\.\d+)?)',re.I)
E={(r['permit_identifier'],r['sewer_overflow_bypass_start_datetime'][:10]) for r in rows(C+'/sewer_overflow_bypass_report_events.csv') if r['permit_identifier'][:2]=='GA'}
S=[]
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    x=d(r['SINGLE_EVENT_VIOLATION_DATE']); t=T.search(r['SINGLE_EVENT_VIOLATION_COMMENT'] or '')
    if r['NPDES_ID'][:2]=='GA' and x and t and (r['NPDES_ID'],x.isoformat()) in E: S.append((r['NPDES_VIOLATION_ID'],t[1],x))
random.seed(20261221); S=random.sample(sorted(S),min(n,len(S))); served=same=0; who=collections.Counter(); lag=[]
for vid,q,x in S:
    f=os.path.join(K,vid+'.json')
    if not os.path.exists(f):
        subprocess.run(['curl','-sS','-m','120','-o',f,'https://data.epa.gov/dmapservice/icis.icis_npdes_violation/npdes_violation_id/equals/%s/json'%vid]); time.sleep(4)
    try: J=json.load(open(f))
    except Exception: continue
    if not isinstance(J,list) or not J: continue
    r=J[0]; served+=1; t=T.search(r.get('single_event_violation_comment') or ''); same+=bool(t) and t[1]==q; who[r.get('created_by')]+=1
    if r.get('created_date'): lag.append((dt.date.fromisoformat(r['created_date'][:10])-x).days)
print('sampled violation rows',len(S),'; served by the API',served,'; quantity identical to the bulk file',same)
print('days from spill date to creation of the violation row: min',min(lag),'median',sorted(lag)[len(lag)//2],'max',max(lag))
print('rows entered by the most common account',who.most_common(1)[0][1],'of',served)

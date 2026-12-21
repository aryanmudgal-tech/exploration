#!/usr/bin/env python3
"""On permit-days where Georgia's own list shows several spills, which amount does EPA's violation comment hold:
one spill's amount, the total, or neither?  Counts only.
Usage: python3 -I 11_multispill_days.py NPDES_DIR STATE_JSON..."""
import sys, csv, re, json, collections, datetime as dt
csv.field_size_limit(10**9)
N,files=sys.argv[1],sys.argv[2:]
num=lambda s:(lambda m: float(m[0].replace(',','')) if m else None)(re.search(r'\d[\d,]*(?:\.\d+)?',str(s or '')))
def anyd(s):
    s=str(s or '').strip(); m=re.match(r'(\d{1,2})/(\d{1,2})/(\d{4})',s)
    if m: return dt.date(int(m[3]),int(m[1]),int(m[2]))
    m=re.match(r'(\d{4})-(\d\d)-(\d\d)',s); return dt.date(int(m[1]),int(m[2]),int(m[3])) if m else None
S={}
for f in files:
    for r in json.load(open(f))['data']:
        p=(r.get('H') or '').strip().upper(); d=anyd(r.get('B'))
        if p and d: S[(p,d,(r.get('E') or '').strip().lower())]=num(r.get('F'))
K=collections.defaultdict(list)
for (p,d,_),q in S.items(): K[(p,d)].append(q)
V=collections.defaultdict(list); T=re.compile(r'QUANTITY\s*:\s*(\d[\d,]*(?:\.\d+)?)',re.I)
for r in csv.DictReader(open(N+'/NPDES_SE_VIOLATIONS.csv',encoding='utf-8',errors='replace',newline='')):
    if r['NPDES_ID'][:2]=='GA':
        d=anyd(r['SINGLE_EVENT_VIOLATION_DATE']); m=T.search(r['SINGLE_EVENT_VIOLATION_COMMENT'] or '')
        if d and m: V[(r['NPDES_ID'],d)].append(num(m[1]))
c=collections.Counter(); st=ep=0
for k,q in K.items():
    if len(q)<2 or any(x is None for x in q) or k not in V: continue
    v=V[k]; c['permit-days tested']+=1; st+=len(q); ep+=len(v)
    one=any(abs(a-b)<=.5 for a in q for b in v); tot=any(abs(sum(q)-b)<=.5 for b in v)
    c['EPA amount equals the total of the day' if tot and not one else 'EPA amount equals one spill of the day' if one and not tot else 'equals both' if one else 'neither']+=1
print(dict(c),'; state spills on those days',st,'EPA amounts on those days',ep)

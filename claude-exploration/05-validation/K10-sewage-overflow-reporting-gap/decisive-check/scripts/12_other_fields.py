#!/usr/bin/env python3
"""Other Georgia fields worth testing: wet-weather flag against cause codes, and position per event.
Counts only.  Usage: python3 -I 12_other_fields.py EPA_CURRENT_DIR"""
import sys, csv, collections
csv.field_size_limit(10**9); C=sys.argv[1]
R=lambda f:list(csv.DictReader(open(C+'/'+f,encoding='utf-8',errors='replace',newline='')))
ev={r['sewer_overflow_bypass_event_key']:r for r in R('sewer_overflow_bypass_report_events.csv')}
ca=R('sewer_overflow_bypass_causes.csv'); print('cause columns',list(ca[0]))
kc=[c for c in ca[0] if c.endswith('cause_code')][0]; kd=[c for c in ca[0] if 'cause' in c and 'desc' in c][0]; ko=[c for c in ca[0] if 'other' in c]
def grp(r): return ('GA' if r['permit_identifier'][:2]=='GA' else 'AZ' if r['permit_identifier'][:2]=='AZ' else 'KY') if r['electronic_submission_type_code']=='ES2' else 'EPA tool'
W=collections.defaultdict(set); D={}
for r in ca:
    e=ev.get(r['sewer_overflow_bypass_event_key'])
    if e is None: continue
    D[r[kc]]=r[kd]
    if any(w in (r[kd] or '').lower() for w in ('wet weather','rain','infiltration','inflow','storm','weather')): W[grp(e)].add(r['sewer_overflow_bypass_event_key'])
print('codes counted as weather-related',{k:v for k,v in D.items() if any(w in (v or '').lower() for w in ('wet weather','rain','infiltration','inflow','storm','weather'))})
for g in ('GA','AZ','KY','EPA tool'):
    E=[r for r in ev.values() if grp(r)==g]; f=collections.Counter(r['wet_weather_occurance_indicator'] or 'blank' for r in E)
    x=collections.Counter(ev[k]['wet_weather_occurance_indicator'] or 'blank' for k in W[g]); print(g,'events',len(E),'wet-weather flag',dict(f),'; events with a weather-related cause',len(W[g]),'flag on those',dict(x))

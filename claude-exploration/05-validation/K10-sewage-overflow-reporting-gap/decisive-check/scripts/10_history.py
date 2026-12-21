#!/usr/bin/env python3
"""Volume and rate fill for state-system (ES2) events in dated copies of EPA's current overflow file.
Usage: python3 -I 10_history.py LABEL=DIR ..."""
import sys, csv, os, collections
csv.field_size_limit(10**9)
print('%-14s %7s | %s'%('copy','events','ES2 events with volume or rate / events, by state prefix; EPA tool (ES1)'))
for a in sys.argv[1:]:
    lab,dr=a.split('=',1); fn=[f for f in os.listdir(dr) if f.startswith('sewer_overflow_bypass_report_event')][0]
    R=list(csv.DictReader(open(os.path.join(dr,fn),encoding='utf-8',errors='replace',newline='')))
    v=lambda r:bool((r.get('sewer_overflow_bypass_discharge_volume_gallons') or '').strip() or (r.get('sewer_overflow_bypass_discharge_rate_gph') or '').strip())
    g=collections.defaultdict(lambda:[0,0])
    for r in R:
        k=r['permit_identifier'][:2] if r['electronic_submission_type_code']=='ES2' else 'ES1' if r['electronic_submission_type_code']=='ES1' else 'other'
        g[k][1]+=1; g[k][0]+=v(r)
    print('%-14s %7d | %s'%(lab,len(R),'  '.join('%s %d/%d'%(k,*x) for k,x in sorted(g.items(),key=lambda t:-t[1][1]))))

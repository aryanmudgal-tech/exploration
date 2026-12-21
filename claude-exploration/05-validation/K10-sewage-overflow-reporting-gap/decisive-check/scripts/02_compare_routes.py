#!/usr/bin/env python3
"""Column fill rates side by side: EPA-tool states against the three jurisdictions on the state-system route.
Usage: python3 -I 02_compare_routes.py EPA_CURRENT_DIR"""
import sys, csv, collections
csv.field_size_limit(10**9)
C = sys.argv[1]
def rows(p):
    with open(p, encoding='utf-8', errors='replace', newline='') as f:
        yield from csv.DictReader(f)
cur = list(rows(C+'/sewer_overflow_bypass_report_events.csv'))
key='sewer_overflow_bypass_event_key'
child={}
for name,fn,code in (('type','sewer_overflow_bypass_types.csv','sewer_overflow_bypass_type_code'),
                ('cause','sewer_overflow_bypass_causes.csv','sewer_overflow_bypass_cause_code'),
                ('action','sewer_overflow_bypass_corrective_actions.csv','sewer_overflow_bypass_corrective_action_code'),
                ('impact','sewer_overflow_bypass_impacts.csv','sewer_overflow_bypass_impact_code'),
                ('water','sewer_overflow_bypass_receiving_waters.csv','name_receiving_water'),
                ('treatment','sewer_overflow_treatment_codes.csv','')):
    d=collections.defaultdict(list)
    rr=list(rows(C+'/'+fn)); print(name, len(rr), 'rows; columns', list(rr[0].keys()))
    for r in rr: d[r[key]].append(r)
    child[name]=(d,code)
def grp(r):
    j=r['permit_identifier'][:2]; e=r['electronic_submission_type_code']
    return 'EPA tool (ES1)' if e=='ES1' else j+' (ES2)'
G=collections.defaultdict(list)
for r in cur: G[grp(r)].append(r)
order=sorted(G,key=lambda g:-len(G[g]))
print('\ngroups',{g:len(G[g]) for g in order})
skip={key,'permit_identifier','program_report_form_set_id','payload_id'}
print('\n%-58s'%'column'+''.join('%18s'%g for g in order))
for k in cur[0]:
    if k in skip: continue
    print('%-58s'%k+''.join('%18s'%('%d/%d'%(sum(bool((r[k] or '').strip()) for r in G[g]),len(G[g]))) for g in order))
for n,(d,code) in child.items():
    print('%-58s'%('[child] '+n+' present')+''.join('%18s'%('%d/%d'%(sum(r[key] in d for r in G[g]),len(G[g]))) for g in order))
print()
for col in ('sewer_overflow_bypass_reporting_requirement_code','sewer_overflow_reporting_requirement_desc','wet_weather_occurance_indicator','sewer_overflow_structure_type_code','discharge_quantification_method_code','transaction_type','program_report_form_id','program_report_npdes_data_group_number_code'):
    print(col)
    for g in order: print('   ',g,dict(collections.Counter((r[col] or 'blank') for r in G[g]).most_common(8)))
for n in ('type','cause','action','impact'):
    d,code=child[n]; print('child',n)
    for g in order:
        c=collections.Counter()
        for r in G[g]:
            for x in d.get(r[key],[]): c[x[code]+':'+x.get(code.replace('_code','_desc'),'')[:45]]+=1
        print('   ',g,c.most_common(12))

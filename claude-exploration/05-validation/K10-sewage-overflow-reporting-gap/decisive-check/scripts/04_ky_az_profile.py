#!/usr/bin/env python3
"""Arizona and Kentucky on the state-system route: what is filled, in all versions, and are unmatched codes kept?
Usage: python3 -I 04_ky_az_profile.py EPA_ALL_DIR EPA_CURRENT_DIR"""
import sys, csv, collections, statistics
csv.field_size_limit(10**9)
A,C=sys.argv[1],sys.argv[2]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
V='sewer_overflow_bypass_discharge_volume_gallons';R='sewer_overflow_bypass_discharge_rate_gph'
cur=list(rows(C+'/sewer_overflow_bypass_report_events.csv')); ev=list(rows(A+'/sewer_overflow_bypass_event.csv')); rep=list(rows(A+'/sewer_overflow_bypass_report.csv'))
b=lambda r,k: bool((r.get(k) or '').strip())
ri={}
for r in rep: ri[(r['permit_identifier'],r['program_report_form_set_id'],r['program_report_form_id'],r['payload_id'])]=r
def route(e):
    r=ri.get((e['permit_identifier'],e['program_report_form_set_id'],e['program_report_form_id'],e['payload_id'])); return r['electronic_submission_type_code'] if r else '?'
print('all-versions rows by state on ES2: n, volume, rate, method; by current flag')
c=collections.OrderedDict()
for e in ev:
    if route(e)!='ES2': continue
    x=c.setdefault((e['permit_identifier'][:2],e['current_report_form_flag']),[0,0,0,0]); x[0]+=1;x[1]+=b(e,V);x[2]+=b(e,R);x[3]+=b(e,'discharge_quantification_method_code')
for k,v in sorted(c.items()): print('  ',k,v)
print('unjoined',sum(route(e)=='?' for e in ev))
for st in ('KY','AZ'):
    s=[r for r in cur if r['permit_identifier'][:2]==st and r['electronic_submission_type_code']=='ES2']
    print('\n',st,len(s),'permits',len({r['permit_identifier'] for r in s}),'received',min(r['program_report_received_date'][:10] for r in s),max(r['program_report_received_date'][:10] for r in s),'start',min(r['sewer_overflow_bypass_start_datetime'][:10] for r in s),max(r['sewer_overflow_bypass_start_datetime'][:10] for r in s))
    y=collections.OrderedDict()
    for r in sorted(s,key=lambda r:r['program_report_received_date']):
        x=y.setdefault(r['program_report_received_date'][:7],[0,0]); x[0]+=1; x[1]+=b(r,V)
    print('  by month received: n, volume',dict(y))
    vv=sorted(float(r[V]) for r in s if b(r,V)); print('  volumes: n',len(vv),('min %g median %g max %g'%(vv[0],statistics.median(vv),vv[-1])) if vv else '')
    print('  requirement x type', collections.Counter((r['sewer_overflow_bypass_reporting_requirement_code'],r['program_report_npdes_data_group_number_code']) for r in s))
    print('  description mentions a gallon amount:', sum('gal' in (r['sewer_overflow_bypass_description_text'] or '').lower() for r in s),'of',len(s))
    print('  form ids', len({r['program_report_form_id'] for r in s}),'form set id pattern sample lengths',collections.Counter(len(r['program_report_form_set_id']) for r in s).most_common(5))
print('\nchild tables: rows whose code has no description (unmatched codes kept?)')
for fn,cc,cd in (('sewer_overflow_bypass_causes.csv','sewer_overflow_bypass_cause_code','sewer_overflow_bypass_cause_desc'),('sewer_overflow_bypass_corrective_actions.csv','sewer_overflow_bypass_corrective_action_code','sewer_overflow_bypass_corrective_action_desc'),('sewer_overflow_bypass_impacts.csv','sewer_overflow_bypass_impact_code','sewer_overflow_bypass_impact_desc'),('sewer_overflow_bypass_types.csv','sewer_overflow_bypass_type_code','sewer_overflow_bypass_type_desc'),('sewer_overflow_treatment_codes.csv','sewer_overflow_treatment_code','sewer_overflow_treatment_desc')):
    k=collections.Counter()
    for r in rows(C+'/'+fn):
        if b(r,cc) and not b(r,cd): k[(r['permit_identifier'][:2],r[cc])]+=1
        if not b(r,cc) and not (fn.startswith('sewer_overflow_treat') and b(r,'bypass_treatment_plant_equipment_code')): k[(r['permit_identifier'][:2],'<blank code>')]+=1
    print('  ',fn,dict(k.most_common(12)))
tc=collections.defaultdict(collections.Counter)
for r in rows(C+'/sewer_overflow_treatment_codes.csv'): tc[r['permit_identifier'][:2]][(r['sewer_overflow_treatment_code'],r['sewer_overflow_treatment_desc'],r['bypass_treatment_plant_equipment_code'])]+=1
for s in ('GA','AZ','IL','MS'): print('  treatment',s,tc[s].most_common(6))

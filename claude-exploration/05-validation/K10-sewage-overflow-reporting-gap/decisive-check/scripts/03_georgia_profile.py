#!/usr/bin/env python3
"""Is the Georgia volume blank everywhere? By start year, receipt quarter, permittee, event type, version.
Usage: python3 -I 03_georgia_profile.py EPA_ALL_DIR EPA_CURRENT_DIR
Prints aggregates only."""
import sys, csv, collections, re, statistics, datetime as dt
csv.field_size_limit(10**9)
A,C=sys.argv[1],sys.argv[2]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
V='sewer_overflow_bypass_discharge_volume_gallons';R='sewer_overflow_bypass_discharge_rate_gph'
cur=list(rows(C+'/sewer_overflow_bypass_report_events.csv')); ev=list(rows(A+'/sewer_overflow_bypass_event.csv')); rep=list(rows(A+'/sewer_overflow_bypass_report.csv'))
b=lambda r,k: bool((r.get(k) or '').strip())
def q(d): return d[:4]+'Q'+str((int(d[5:7])-1)//3+1) if d else 'none'
ga=[r for r in cur if r['permit_identifier'][:2]=='GA']
print('GA current events',len(ga),'permits',len({r['permit_identifier'] for r in ga}))
for lab,fn in (('start year',lambda r:r['sewer_overflow_bypass_start_datetime'][:4]),('receipt quarter',lambda r:q(r['program_report_received_date']))):
    c=collections.OrderedDict()
    for r in sorted(ga,key=fn):
        x=c.setdefault(fn(r),[0,0,0,0,0]); x[0]+=1; x[1]+=b(r,V); x[2]+=b(r,R); x[3]+=b(r,'sewer_overflow_bypass_duration_hours'); x[4]+=b(r,'discharge_quantification_method_code')
    print(lab,'| n, volume, rate, duration, method'); [print('  ',k,v) for k,v in c.items()]
pp=collections.defaultdict(lambda:[0,0])
for r in ga: pp[r['permit_identifier']][0]+=1; pp[r['permit_identifier']][1]+=b(r,V) or b(r,R)
print('GA permits with at least one volume or rate:',sum(v[1]>0 for v in pp.values()),'of',len(pp),'; events per permit median',statistics.median(v[0] for v in pp.values()),'max',max(v[0] for v in pp.values()))
gaall=[r for r in ev if r['permit_identifier'][:2]=='GA']
print('GA rows in all-versions file',len(gaall),'flags',collections.Counter(r['current_report_form_flag'] for r in gaall),'volume',sum(b(r,V) for r in gaall),'rate',sum(b(r,R) for r in gaall),'method',sum(b(r,'discharge_quantification_method_code') for r in gaall),'desc text',sum(b(r,'sewer_overflow_bypass_description_text') for r in gaall),'tx',collections.Counter(r['transaction_type'] for r in gaall))
gr=[r for r in rep if r['permit_identifier'][:2]=='GA']
print('GA report rows',len(gr),collections.Counter((r['electronic_submission_type_code'],r['transaction_type'],r['current_report_form_flag'],r['program_report_npdes_data_group_number_code']) for r in gr))
d=sorted(r['program_report_received_date'][:10] for r in gr); print('GA received dates',d[0],'to',d[-1])
s=sorted(r['sewer_overflow_bypass_start_datetime'][:10] for r in ga); print('GA start dates',s[0],'to',s[-1])
# internal check of durations
ok=diff=0; big=[]
for r in ga:
    try:
        a=dt.datetime.fromisoformat(r['sewer_overflow_bypass_start_datetime'][:19]); z=dt.datetime.fromisoformat(r['sewer_overflow_bypass_end_datetime'][:19]); h=(z-a).total_seconds()/3600; dd=float(r['sewer_overflow_bypass_duration_hours'])
        if abs(h-dd)<=1: ok+=1
        else: diff+=1; big.append((round(h,2),dd))
    except Exception as e: pass
print('duration hours agrees with end minus start within 1 h:',ok,'differs:',diff)
print('GA duration top values',collections.Counter(r['sewer_overflow_bypass_duration_hours'] for r in ga).most_common(12))
# structure other text: categories only
t=collections.Counter((r['sewer_overflow_structure_type_code_other_text'] or '').strip().lower() for r in ga if b(r,'sewer_overflow_structure_type_code_other_text'))
print('structure other text: filled',sum(t.values()),'distinct',len(t))
print('other text with a digit+gal:',sum(n for k,n in t.items() if re.search(r'\d.*gal',k)))
# coordinates per permit
co=collections.defaultdict(set)
for r in ga:
    if b(r,'latitude_measure'): co[r['permit_identifier']].add((r['latitude_measure'],r['longitude_measure']))
print('GA permits with coordinates',len(co),'permits with exactly one coordinate pair',sum(len(v)==1 for v in co.values()))
print('collection_system_identifier equals permit id:',sum(r['collection_system_identifier'].strip()==r['permit_identifier'].strip() for r in ga),'of',len(ga), 'pattern', collections.Counter(re.sub(r'\d','9',r['collection_system_identifier']) for r in ga).most_common(5))
print('form set id pattern', collections.Counter(re.sub(r'\d','9',r['program_report_form_set_id']) for r in ga).most_common(8))

#!/usr/bin/env python3
"""Event-level tally: is a size given in EPA's overflow file, in the event's own description, or in the comment of a
single-event violation in EPA's ICIS-NPDES data set (same permit, same start date, each violation used once)?
Only extreme-event reports (G9B) are set apart: EPA's guide omits the volume there, while its example for an
anticipated-bypass notice (G9C) includes one.
Usage: python3 -I 13_event_level_summary.py EPA_CURRENT_DIR NPDES_DIR OUT_DIR"""
import sys, csv, re, os, collections, datetime as dt
csv.field_size_limit(10**9); C,N,O=sys.argv[1:4]; os.makedirs(O,exist_ok=True)
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
def d(s):
    m=re.match(r'(\d\d)/(\d\d)/(\d{4})',s or ''); return dt.date(int(m[3]),int(m[1]),int(m[2])) if m else None
T=re.compile(r'QUANTITY\s*:\s*(\d[\d,]*(?:\.\d+)?)',re.I); G=re.compile(r'(\d[\d,]*(?:\.\d+)?)\s*(?:gal|gallons?)\b',re.I)
pat=re.compile(r'overflow|sso|cso|bypass|spill|unauthorized discharge|unpermitted discharge|sewage',re.I)
V=collections.defaultdict(list)
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    if r['NPDES_ID'][:2] in ('GA','AZ','KY') and pat.search(r['VIOLATION_DESC'] or ''):
        x=d(r['SINGLE_EVENT_VIOLATION_DATE']); c=r['SINGLE_EVENT_VIOLATION_COMMENT'] or ''; m=T.search(c) or G.search(c)
        if x: V[(r['NPDES_ID'],x)].append(float(m[1].replace(',','')) if m else None)
E=list(rows(C+'/sewer_overflow_bypass_report_events.csv'))
key=lambda r:(r['permit_identifier'],dt.date.fromisoformat(r['sewer_overflow_bypass_start_datetime'][:10]))
own=lambda r:bool(r['sewer_overflow_bypass_discharge_volume_gallons'].strip() or r['sewer_overflow_bypass_discharge_rate_gph'].strip())
exempt=lambda r:r['program_report_npdes_data_group_number_code']=='G9B'
out=[]; per=collections.defaultdict(lambda:[0,0,0])
for s in ('Georgia','Arizona','Kentucky','EPA tool, all jurisdictions'):
    ab={'Georgia':'GA','Arizona':'AZ','Kentucky':'KY'}.get(s)
    X=[r for r in E if (r['electronic_submission_type_code']=='ES2' and r['permit_identifier'][:2]==ab) or (ab is None and r['electronic_submission_type_code']=='ES1')]
    U=[r for r in X if not exempt(r)]; o=dict(source=s,events=len(X),permits=len({r['permit_identifier'] for r in X}),extreme_event_reports=len(X)-len(U),events_where_a_volume_is_expected=len(U),of_those_with_volume_or_rate=sum(map(own,U)))
    if ab:
        K=collections.defaultdict(list)
        for r in U: K[key(r)].append(r)
        got=0
        for k,R in K.items():
            need=[r for r in R if not own(r)]; n=min(len(need),sum(q is not None for q in V.get(k,()))); got+=n
            z=per[(s,'%d-Q%d'%(k[1].year,(k[1].month-1)//3+1))]; z[0]+=len(R); z[1]+=len(R)-len(need); z[2]+=n
        desc=sum(1 for r in U if not own(r) and G.search(r['sewer_overflow_bypass_description_text'] or ''))
        o.update(permit_days=len(K),permit_days_with_an_amount_in_a_violation_comment=sum(any(q is not None for q in V.get(k,())) for k in K),events_that_can_take_an_amount_from_a_violation_comment=got,events_with_an_amount_only_in_their_description=desc,events_with_no_size_found_in_either_file=len(U)-o['of_those_with_volume_or_rate']-got-desc)
    out.append(o)
def w(f,rs,k):
    with open(os.path.join(O,f),'w',newline='') as g: x=csv.DictWriter(g,k); x.writeheader(); x.writerows(rs)
w('size_by_source.csv',out,list(out[0])); w('size_by_start_quarter.csv',[dict(source=s,start_quarter=q,events_where_a_volume_is_expected=v[0],with_volume_or_rate_in_overflow_file=v[1],can_take_an_amount_from_a_violation_comment=v[2]) for (s,q),v in sorted(per.items())],['source','start_quarter','events_where_a_volume_is_expected','with_volume_or_rate_in_overflow_file','can_take_an_amount_from_a_violation_comment'])
for r in out: print(r)

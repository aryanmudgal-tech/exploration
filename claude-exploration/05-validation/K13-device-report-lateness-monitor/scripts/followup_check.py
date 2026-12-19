"""Record-level check of how follow-up (supplemental) reports carry dates, on the slim table made by slim_bulk.py.
Usage: python3 -I followup_check.py SLIM.tsv OUT.json"""
import sys, csv, json, collections, datetime as dt, re
rows = [r for r in csv.DictReader(open(sys.argv[1]), delimiter='\t') if r['report_source_code'] == 'Manufacturer report']
def pd(s):
    try: return dt.datetime.strptime(s, '%Y%m%d').date()
    except Exception: return None
def ps(s):
    out = []
    for x in s.split(';'):
        try: out.append(dt.datetime.strptime(x.strip(), '%m/%d/%Y').date())
        except Exception: pass
    return out
def bucket(r):
    a = pd(r['date_manufacturer_received']); rc = pd(r['date_received'])
    if not a: return 'missing'
    l = (rc - a).days
    return 'negative' if l < 0 else 'lag_0_30' if l <= 30 else 'lag_31_180' if l <= 180 else 'lag_181_plus'
res = {}
for part in sorted({r['part'] for r in rows}):
    R = [r for r in rows if r['part'] == part]
    F = [r for r in R if r['suppl_dates_mfr_received'].strip()]
    NF = [r for r in R if not r['suppl_dates_mfr_received'].strip()]
    d = {'manufacturer_records': len(R),
         'type_of_report_has_initial': sum('Initial' in r['type_of_report'] for r in R),
         'type_of_report_has_followup': sum('Followup' in r['type_of_report'] for r in R),
         'records_with_supplement_dates': len(F),
         'date_added_equals_date_received': sum(r['date_added'] == r['date_received'] for r in R),
         'followup_records_base_awareness_equals_last_supplement_mfr_date': sum(1 for r in F if pd(r['date_manufacturer_received']) and ps(r['suppl_dates_mfr_received']) and pd(r['date_manufacturer_received']) == ps(r['suppl_dates_mfr_received'])[-1]),
         'followup_records_base_awareness_after_fda_receipt': sum(1 for r in F if bucket(r) == 'negative'),
         'followup_records_date_report_after_fda_receipt': sum(1 for r in F if pd(r['date_report']) and pd(r['date_report']) > pd(r['date_received'])),
         'buckets_with_followup': dict(collections.Counter(bucket(r) for r in F)),
         'buckets_without_followup': dict(collections.Counter(bucket(r) for r in NF)),
         'summary_report_flag_Y': sum(r['summary_report_flag'] == 'Y' for r in R),
         'exemption_number_nonblank': sum(1 for r in R if r['exemption_number'].strip()),
         'exemption_number_values_top': collections.Counter(r['exemption_number'] for r in R if r['exemption_number'].strip()).most_common(6),
         'noe_summarized_gt1': sum(1 for r in R if r['noe_summarized'] not in ('', '0', '1')),
         'mdr_report_key_min': min(int(r['mdr_report_key']) for r in R), 'mdr_report_key_max': max(int(r['mdr_report_key']) for r in R)}
    late = [r for r in R if bucket(r) == 'lag_181_plus']
    d['lag_181_plus_report_number_year'] = collections.Counter((re.match(r'^[^-]+-(\d{4})-', r['report_number']) or [None, '?'])[1] for r in late).most_common(4)
    if part == '2026q3':
        new = [r for r in R if int(r['mdr_report_key']) >= 40000000]
        old = [r for r in R if int(r['mdr_report_key']) < 40000000]
        d['key_regime'] = {'first_receipt_day_with_key_ge_50M': min(r['date_received'] for r in new), 'min_new_key': min(int(r['mdr_report_key']) for r in new),
                           'last_receipt_day_with_old_key': max(r['date_received'] for r in old), 'max_old_key': max(int(r['mdr_report_key']) for r in old)}
        for day in ('20260820', '20260904', '20260908'):
            S = [r for r in R if r['date_received'] == day]
            d['day_' + day] = {'records': len(S), 'buckets': dict(collections.Counter(bucket(r) for r in S)), 'distinct_product_code_sets': len({r['product_codes'] for r in S})}
    res[part] = d
json.dump(res, open(sys.argv[2], 'w'), indent=1)
print(json.dumps(res, indent=1)[:1500])

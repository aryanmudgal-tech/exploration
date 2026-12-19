"""Breakdowns of manufacturer reports whose lag (FDA receipt minus supplied awareness date) exceeds 180 days.
Product-code level only. Usage: python3 -I breakdown.py OUTDIR
"""
import sys, json, csv, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fdaq import q, total
from lagq import span_bucket, quarter_days, month_days, E
OUT = sys.argv[1]
M = 'report_source_code:"Manufacturer report"'
LAST = '20261130'
PC = 'device.device_report_product_code.exact'

def spans(y):
    for qn in (1, 2, 3, 4):
        d = [x for x in quarter_days(y, qn) if x.strftime('%Y%m%d') <= LAST]
        if d: yield d

def by_term(y, bucket, field, base=M):
    c = collections.Counter()
    for d in spans(y):
        for x in span_bucket(d, bucket, base, count=field): c[x['term']] += x['count']
    return c

def tot(y, bucket, base=M):
    return sum(x['count'] for d in spans(y) for x in span_bucket(d, bucket, base))

res = {}
# (d) concentration by product code, each year (top-100 terms per quarter are returned; top five are exact
#     provided each is inside the top 100 of every quarter in which it has material volume)
conc = []
for y in range(2019, 2027):
    c = by_term(y, 'gt180', PC); t = tot(y, 'gt180')
    top = c.most_common(5)
    conc.append({'year': y, 'lag_181_plus_reports': t, 'top5_codes': [k for k, _ in top], 'top5_counts': [v for _, v in top],
                 'top5_share_pct': round(100 * sum(v for _, v in top) / t, 1), 'top1_share_pct': round(100 * top[0][1] / t, 1)})
    if y == 2026: c2026 = c; t2026 = t
    print(y, 'conc done', file=sys.stderr, flush=True)
res['concentration_by_year'] = conc
# 2026 detail
R26 = 'date_received:[20260101 TO %s]' % LAST
n_by_code = {x['term']: x['count'] for x in q(E, search='%s AND %s' % (M, R26), count=PC)['results']}
miss_by_code = {x['term']: x['count'] for x in q(E, search='%s AND %s AND _missing_:date_manufacturer_received' % (M, R26), count=PC)['results']}
res['2026_top_codes_181_plus'] = [{'product_code': k, 'lag_181_plus': v, 'share_of_all_181_plus_pct': round(100 * v / t2026, 1),
                                   'all_mfr_reports_2026': n_by_code.get(k), 'missing_awareness_2026': miss_by_code.get(k)} for k, v in c2026.most_common(15)]
res['2026_top_codes_missing_awareness'] = sorted(miss_by_code.items(), key=lambda kv: -kv[1])[:10]
res['2026_missing_total'] = total(E, '%s AND %s AND _missing_:date_manufacturer_received' % (M, R26))
for fld in ('event_type.exact', 'remedial_action.exact', 'reporter_occupation_code.exact', 'source_type.exact'):
    res['2026_181_plus_by_' + fld.split('.')[0]] = by_term(2026, 'gt180', fld).most_common(12)
# legitimately delayed channels, as far as public fields allow
flags = {'summary_report_flag_Y': 'summary_report_flag:Y', 'exemption_number_nonblank': 'exemption_number:[0 TO zzzz]',
         'narrative_report_summarizes': 'mdr_text.text:"report summarizes"'}
anyflag = '(summary_report_flag:Y OR exemption_number:[0 TO zzzz] OR mdr_text.text:"report summarizes")'
res['2026_flag_counts_all_mfr'] = {k: total(E, '%s AND %s AND %s' % (M, R26, v)) for k, v in flags.items()}
res['2026_flag_counts_all_mfr']['any_flag'] = total(E, '%s AND %s AND %s' % (M, R26, anyflag))
res['2026_lag_buckets_any_flag'] = {b: tot(2026, b, M + ' AND ' + anyflag) for b in ('gt30', 'gt180')}
# threshold sensitivity 2026
res['2026_threshold_sensitivity'] = {b: tot(2026, b) for b in ('gt30', 'gt33', 'gt122', 'gt180', 'gt365', 'gt730')}
# event-type specific: deaths
D = M + ' AND event_type:Death'
res['2026_deaths'] = {'n': total(E, '%s AND %s' % (D, R26)), 'gt30': tot(2026, 'gt30', D), 'gt180': tot(2026, 'gt180', D),
                      'missing': total(E, '%s AND %s AND _missing_:date_manufacturer_received' % (D, R26))}
# monthly 181+ for the five largest 2026 codes
top5 = [k for k, _ in c2026.most_common(5)]
monthly = collections.defaultdict(collections.Counter)
for code in top5:
    base = M + ' AND device.device_report_product_code:' + code
    for d in spans(2026):
        for x in span_bucket(d, 'gt180', base): monthly[x['time'][:6]][code] += x['count']
with open(OUT + '/top5_codes_monthly_2026.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['receipt_month'] + top5)
    for m in sorted(monthly): w.writerow([m] + [monthly[m][c] for c in top5])
json.dump(res, open(OUT + '/breakdown_2026.json', 'w'), indent=1)
print(json.dumps(res, indent=1))

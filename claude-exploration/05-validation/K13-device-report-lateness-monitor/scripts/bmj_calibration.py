"""Calibration against Everhart et al., BMJ 2025 (doi 10.1136/bmj-2024-081518).
Window: FDA receipt 2019-09-01..2022-12-31. Three bases are compared:
  all_mfr            : all manufacturer-source records
  no_followup_nonsumm: manufacturer records with NO follow-up attached today and summary_report_flag N
                       (closest public-field analogue of the paper's 'initial reports' sample)
Usage: python3 -I bmj_calibration.py OUTDIR
"""
import sys, json, collections, datetime as dt
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fdaq import q
from lagq import span_bucket, quarter_days, E
OUT = sys.argv[1]
base = 'report_source_code:"Manufacturer report" AND NOT type_of_report:"Followup" AND summary_report_flag:N'
LO, HI = '20190901', '20221231'
c = collections.Counter(); by_event = {}
for y in range(2019, 2023):
    rng = 'date_received:[%s TO %d1231]' % (max('%d0101' % y, LO), y)
    for x in q(E, search='%s AND %s' % (base, rng), count='date_received').get('results', []): c['n'] += x['count']
    for x in q(E, search='%s AND %s AND _missing_:date_manufacturer_received' % (base, rng), count='date_received').get('results', []): c['missing'] += x['count']
    for qn in (1, 2, 3, 4):
        days = [d for d in quarter_days(y, qn) if LO <= d.strftime('%Y%m%d') <= HI]
        if not days: continue
        for b in ('gt30', 'gt180', 'neg'):
            for x in span_bucket(days, b, base): c[b] += x['count']
    print(y, 'done', file=sys.stderr, flush=True)
n = c['n']
res = {'window': [LO, HI], 'base': base, 'n': n, 'missing': c['missing'], 'negative': c['neg'],
       'lag_0_30': n - c['missing'] - c['neg'] - c['gt30'], 'lag_31_180': c['gt30'] - c['gt180'], 'lag_181_plus': c['gt180']}
for k in ('missing', 'negative', 'lag_0_30', 'lag_31_180', 'lag_181_plus'): res['pct_' + k] = round(100 * res[k] / n, 2)
res['bmj_published'] = {'n': 4432548, 'pct_lag_0_30': 71.0, 'pct_lag_31_180': 4.5, 'pct_lag_181_plus': 9.1, 'pct_missing_or_invalid': 15.5,
                        'n_initial_before_exclusions': 4528153, 'n_summary_excluded': 57779}
json.dump(res, open(OUT + '/bmj_calibration.json', 'w'), indent=1)
print(json.dumps(res, indent=1))

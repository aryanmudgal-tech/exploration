"""Monthly lateness series 2019-01..2026-11 from the openFDA device-event count endpoint.
Lag = date_received (FDA receipt of the initial report) minus date_manufacturer_received
(awareness date supplied by the manufacturer). Exact per-record buckets via day-level OR clauses.
Usage: python3 -I series.py OUTDIR
"""
import sys, json, csv, collections, datetime as dt
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fdaq import q
from lagq import span_bucket, quarter_days, E

OUT = sys.argv[1]
BASES = {
  'all_mfr': 'report_source_code:"Manufacturer report"',
  'init_nonsumm': 'report_source_code:"Manufacturer report" AND type_of_report:"Initial submission" AND summary_report_flag:N',
}
YEARS = range(2019, 2027)
LAST = '20261130'
rows = collections.defaultdict(lambda: collections.Counter())
daily = collections.defaultdict(lambda: collections.Counter())

def add(base, key, results):
    for x in results:
        t = x['time']
        if t > LAST: continue
        rows[(base, t[:6])][key] += x['count']
        daily[(base, t)][key] += x['count']

for bname, base in BASES.items():
    for y in YEARS:
        rng = 'date_received:[%d0101 TO %s]' % (y, min('%d1231' % y, LAST))
        add(bname, 'n', q(E, search='%s AND %s' % (base, rng), count='date_received').get('results', []))
        add(bname, 'missing', q(E, search='%s AND %s AND _missing_:date_manufacturer_received' % (base, rng), count='date_received').get('results', []))
    for y in YEARS:
        for qn in (1, 2, 3, 4):
            days = [d for d in quarter_days(y, qn) if d.strftime('%Y%m%d') <= LAST]
            if not days: continue
            for b in ('gt30', 'gt180', 'neg'):
                add(bname, b, span_bucket(days, b, base))
        print(bname, y, 'done', file=sys.stderr, flush=True)

with open(OUT + '/monthly_series.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['base', 'receipt_month', 'n_reports', 'missing_awareness', 'negative_lag', 'lag_0_30', 'lag_31_180', 'lag_181_plus',
                'pct_missing', 'pct_31_180', 'pct_181_plus'])
    for (b, m) in sorted(rows):
        c = rows[(b, m)]; n = c['n']
        on = n - c['missing'] - c['neg'] - c['gt30']
        mid = c['gt30'] - c['gt180']
        w.writerow([b, m, n, c['missing'], c['neg'], on, mid, c['gt180'],
                    round(100 * c['missing'] / n, 2) if n else '', round(100 * mid / n, 2) if n else '', round(100 * c['gt180'] / n, 2) if n else ''])
with open(OUT + '/daily_all_mfr.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['receipt_day', 'n_reports', 'missing_awareness', 'lag_31_plus', 'lag_181_plus', 'negative_lag'])
    for (b, d) in sorted(daily):
        if b != 'all_mfr': continue
        c = daily[(b, d)]
        w.writerow([d, c['n'], c['missing'], c['gt30'], c['gt180'], c['neg']])
print('ok')

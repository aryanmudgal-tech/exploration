"""Offline post-processing of monthly_series.csv and daily_all_mfr.csv:
 (1) flag 'feed artifact' days: >=1000 manufacturer reports and >=90% with no awareness date;
 (2) simple burst rule on monthly 181+ counts: count > median + 3 * 1.4826 * MAD of the previous 12 months
     and count >= 2 * median.
Usage: python3 -I bursts.py OUTDIR"""
import sys, csv, json, statistics as st
OUT = sys.argv[1]
D = list(csv.DictReader(open(OUT + '/daily_all_mfr.csv')))
art = [r for r in D if int(r['n_reports']) >= 1000 and int(r['missing_awareness']) >= 0.9 * int(r['n_reports'])]
M = [r for r in csv.DictReader(open(OUT + '/monthly_series.csv')) if r['base'] == 'all_mfr']
bursts = []
for i in range(12, len(M)):
    prev = [int(r['lag_181_plus']) for r in M[i - 12:i]]
    med = st.median(prev); mad = st.median([abs(x - med) for x in prev])
    v = int(M[i]['lag_181_plus'])
    if v > med + 3 * 1.4826 * mad and v >= 2 * med:
        bursts.append({'receipt_month': M[i]['receipt_month'], 'lag_181_plus': v, 'trailing_12m_median': med,
                       'ratio_to_median': round(v / med, 1) if med else None, 'pct_of_month_reports': float(M[i]['pct_181_plus'])})
res = {'artifact_days': [{'receipt_day': r['receipt_day'], 'n_reports': int(r['n_reports']), 'missing_awareness': int(r['missing_awareness'])} for r in art],
       'artifact_days_total_reports': sum(int(r['n_reports']) for r in art),
       'artifact_days_total_missing': sum(int(r['missing_awareness']) for r in art),
       'burst_months': bursts}
# 2026 Jan-Nov with artifact days removed
y = [r for r in D if r['receipt_day'].startswith('2026')]
artset = {r['receipt_day'] for r in art}
def tot(rows, k): return sum(int(r[k]) for r in rows)
for name, rows in (('2026_all_days', y), ('2026_excl_artifact_days', [r for r in y if r['receipt_day'] not in artset])):
    n = tot(rows, 'n_reports')
    res[name] = {'n_reports': n, 'missing_awareness': tot(rows, 'missing_awareness'), 'lag_31_plus': tot(rows, 'lag_31_plus'),
                 'lag_181_plus': tot(rows, 'lag_181_plus'), 'pct_missing': round(100 * tot(rows, 'missing_awareness') / n, 2),
                 'pct_181_plus': round(100 * tot(rows, 'lag_181_plus') / n, 2),
                 'pct_181_plus_of_dated': round(100 * tot(rows, 'lag_181_plus') / (n - tot(rows, 'missing_awareness')), 2)}
# day concentration of 2026 181+ reports
s = sorted((int(r['lag_181_plus']) for r in y), reverse=True)
res['2026_181_plus_share_in_top10_days_pct'] = round(100 * sum(s[:10]) / sum(s), 1)
res['2026_181_plus_share_in_top30_days_pct'] = round(100 * sum(s[:30]) / sum(s), 1)
# missing share before/after 2026-10-01
for name, lo, hi in (('missing_2026_jan_jul', '20260101', '20260731'), ('missing_2026_oct_nov', '20261001', '20261130')):
    rows = [r for r in D if lo <= r['receipt_day'] <= hi]
    res[name] = {'n_reports': tot(rows, 'n_reports'), 'missing_awareness': tot(rows, 'missing_awareness'),
                 'pct': round(100 * tot(rows, 'missing_awareness') / tot(rows, 'n_reports'), 2)}
json.dump(res, open(OUT + '/bursts_and_artifacts.json', 'w'), indent=1)
print(json.dumps(res, indent=1))

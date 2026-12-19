"""Replicates the first analyst's headline counts with their definitions, then with per-record lag.
Usage: python3 -I replicate_claims.py OUTDIR  (run after series.py so monthly_series.csv exists)"""
import sys, json, csv
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fdaq import q, total
E = 'device/event'; M = 'report_source_code:"Manufacturer report"'; R = 'date_received:[20260101 TO 20261130]'
OUT = sys.argv[1]
meta = q(E, limit=1)['meta']
res = {'device_event_total_records': meta['results']['total'], 'device_event_last_updated': meta['last_updated'],
       'mfr_reports_2026_jan_nov': total(E, '%s AND %s' % (M, R)),
       'missing_awareness': total(E, '%s AND %s AND _missing_:date_manufacturer_received' % (M, R)),
       'fixed_cutoff_awareness_le_20250630': total(E, '%s AND %s AND date_manufacturer_received:[19000101 TO 20250630]' % (M, R)),
       'fixed_cutoff_awareness_20000101_to_20250630': total(E, '%s AND %s AND date_manufacturer_received:[20000101 TO 20250630]' % (M, R)),
       'fixed_cutoff_september': total(E, '%s AND date_received:[20260901 TO 20260930] AND date_manufacturer_received:[19000101 TO 20250630]' % M),
       'fixed_cutoff_january': total(E, '%s AND date_received:[20260101 TO 20260131] AND date_manufacturer_received:[19000101 TO 20250630]' % M),
       'fixed_cutoff_august': total(E, '%s AND date_received:[20260801 TO 20260831] AND date_manufacturer_received:[19000101 TO 20250630]' % M),
       'received_december_2026': total(E, 'date_received:[20261201 TO 20261231]')}
rows = [r for r in csv.DictReader(open(OUT + '/monthly_series.csv')) if r['base'] == 'all_mfr' and r['receipt_month'].startswith('2026')]
res['per_record_lag_181_plus_2026'] = sum(int(r['lag_181_plus']) for r in rows)
res['per_record_lag_181_plus_by_month'] = {r['receipt_month']: int(r['lag_181_plus']) for r in rows}
n = res['mfr_reports_2026_jan_nov']
res['pct'] = {k: round(100 * res[k] / n, 2) for k in ('missing_awareness', 'fixed_cutoff_awareness_le_20250630', 'per_record_lag_181_plus_2026')}
json.dump(res, open(OUT + '/replication_first_analyst.json', 'w'), indent=1); print(json.dumps(res, indent=1))

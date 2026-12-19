"""openFDA device recall endpoint: replication of the recall-ageing counts and product-code join feasibility.
Usage: python3 -I recall_checks.py OUTDIR"""
import sys, json, collections, time, urllib.request
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fdaq import q, total
E = 'device/recall'; OUT = sys.argv[1]
OLD = 'recall_status:"Open, Classified" AND event_date_initiated:[* TO 2021-12-31]'
meta = q(E, limit=1)['meta']
out = {'recall_total': meta['results']['total'], 'recall_last_updated': meta['last_updated'],
       'status_counts': {x['term']: x['count'] for x in q(E, count='recall_status')['results']},
       'open_classified': total(E, 'recall_status:"Open, Classified"'),
       'open_classified_initiated_before_2022': total(E, OLD),
       'missing_product_code': total(E, '_missing_:product_code')}
by_year = collections.Counter()
for x in q(E, search='recall_status:"Open, Classified"', count='event_date_initiated')['results']: by_year[x['time'][:4]] += x['count']
out['open_classified_by_initiation_year'] = dict(sorted(by_year.items()))
# records are product-level; count distinct recall events among the long-open ones (4 pages of 500)
ev = set(); n = 0
for skip in range(0, 2000, 500):
    d = q(E, search=OLD, limit=500, skip=skip)
    for x in d.get('results', []): ev.add(x.get('res_event_number')); n += 1
out['open_classified_initiated_before_2022_records_paged'] = n
out['open_classified_initiated_before_2022_distinct_events'] = len(ev)
out['recall_records_initiated_2025_2026_by_code'] = {}
for c in ('QBJ', 'OSR', 'QLG', 'PZE', 'QFG'):
    m = collections.Counter()
    for x in q(E, search='product_code:%s AND event_date_initiated:[2025-01-01 TO 2026-12-31]' % c, count='event_date_initiated')['results']: m[x['time'][:6]] += x['count']
    out['recall_records_initiated_2025_2026_by_code'][c] = dict(sorted(m.items()))
json.dump(out, open(OUT + '/recall_checks.json', 'w'), indent=1); print(json.dumps(out, indent=1))

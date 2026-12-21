#!/usr/bin/env python3
"""Fill rates of every column in EPA's sewer overflow files, by jurisdiction, route, year, permit and version.
Usage: python3 -I 01_fill_rates.py EPA_ALL_DIR EPA_CURRENT_DIR
Standard library only. Prints aggregates; no permit identifiers are printed."""
import sys, csv, collections, json
csv.field_size_limit(10**9)
A, C = sys.argv[1], sys.argv[2]
def rows(p):
    with open(p, encoding='utf-8', errors='replace', newline='') as f:
        yield from csv.DictReader(f)
ev = list(rows(A+'/sewer_overflow_bypass_event.csv'))
rep = list(rows(A+'/sewer_overflow_bypass_report.csv'))
cur = list(rows(C+'/sewer_overflow_bypass_report_events.csv'))
print('all-versions events', len(ev), 'reports', len(rep), 'current file events', len(cur))
print('event columns', list(ev[0].keys()))
print('current columns', list(cur[0].keys()))
print('report columns', list(rep[0].keys()))
J = lambda r: r['permit_identifier'][:2]
VOL='sewer_overflow_bypass_discharge_volume_gallons'; RATE='sewer_overflow_bypass_discharge_rate_gph'
f = lambda r,k: bool((r.get(k) or '').strip())
print('\nROUTE by jurisdiction, current file')
rt = collections.defaultdict(collections.Counter)
for r in cur: rt[J(r)][(r['electronic_submission_type_code'] or 'blank')] += 1
for j,c in sorted(rt.items(), key=lambda x:-sum(x[1].values())): print(j, dict(c))
print('\nGA fill rate for every event column, current file')
ga = [r for r in cur if J(r)=='GA']
for k in cur[0].keys():
    n = sum(f(r,k) for r in ga); vals = collections.Counter((r[k] or '').strip() for r in ga)
    top = vals.most_common(4) if len(vals)<=12 else '%d distinct'%len(vals)
    print('  %-60s %5d of %d   %s' % (k, n, len(ga), top if k not in ('permit_identifier',) else ''))

#!/usr/bin/env python3
"""Look for allegation tables that repeat, cell for cell or nearly, in reports on two different facilities.

Usage: python3 -I 05_repeated_tables.py PARSED[,PARSED...] DIRECTORY_CSV_DIR OUT_JSON PRIVATE_LIST_JSON

First pass: the 24 cells of the two overview tables (sexual abuse and sexual harassment; three rows by four columns).
A pair of reports is reported when the facilities differ, each table set holds at least 10 allegations and 6 non-zero
cells, and at least 20 of the 24 cells are equal. Second pass, on those pairs only: the 54 cells of the four outcome
tables. Equal zeros prove little, so equal non-zero cells are counted separately. Only counts go to OUT_JSON; audit
numbers go to a private list for reading by eye. A repeat says nothing about its cause.
"""
import csv, glob, itertools, json, os, sys

rec = {}
for p in sys.argv[1].split(','):
    for l in open(p):
        r = json.loads(l)
        rec[r['audit_number']] = r
name = {}
for f in glob.glob(os.path.join(sys.argv[2], '*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        name[r['Audit Number']] = (r['Facility Name'], r['Facility State'], r['Onsite Start Date'], r['Agency Name'])


def flat(r, keys, width):
    v = []
    for k in keys:
        t = r.get(k) or {}
        rows = (t.get('rows') or []) + [t.get('total')]
        if len(rows) != 3 or any(x is None or len(x) != width[k] or any(c is None for c in x) for x in rows):
            return None
        for x in rows:
            v += x
    return v


OV = ('sa_overview', 'sh_overview')
OU = ('sa_criminal_outcomes', 'sa_admin_outcomes', 'sh_criminal_outcomes', 'sh_admin_outcomes')
W = dict(sa_overview=4, sh_overview=4, sa_criminal_outcomes=5, sa_admin_outcomes=4, sh_criminal_outcomes=5, sh_admin_outcomes=4)
C = {a: flat(r, OV, W) for a, r in rec.items() if a in name}
C = {a: v for a, v in C.items() if v is not None}
elig = {a: v for a, v in C.items() if v[8] + v[20] >= 10 and sum(1 for x in v if x) >= 6}
hits = []
for a, b in itertools.combinations(sorted(elig), 2):
    if name[a][0] == name[b][0]:
        continue
    eq = sum(x == y for x, y in zip(elig[a], elig[b]))
    if eq >= 20:
        nz = sum(1 for x, y in zip(elig[a], elig[b]) if x == y and x)
        oa, ob = flat(rec[a], OU, W), flat(rec[b], OU, W)
        o = None if oa is None or ob is None else (sum(x == y for x, y in zip(oa, ob)), sum(1 for x, y in zip(oa, ob) if x == y and x), max(sum(1 for x in oa if x), sum(1 for x in ob if x)))
        hits.append((eq, nz, a, b, o))
hits.sort(key=lambda h: (-h[0], -h[1]))
res = dict(reports_with_full_overview_tables=len(C), reports_large_enough_to_test=len(elig), pairs_with_20_or_more_equal_cells=len(hits),
           pairs=[dict(overview_cells_equal='%d of 24' % h[0], of_which_nonzero=h[1], outcome_cells_equal=None if h[4] is None else '%d of 54' % h[4][0], outcome_nonzero_equal=None if h[4] is None else h[4][1], outcome_nonzero_cells=None if h[4] is None else h[4][2]) for h in hits])
json.dump(res, open(sys.argv[3], 'w'), indent=1)
json.dump([(h, name[h[2]], name[h[3]], elig[h[2]], elig[h[3]]) for h in hits], open(sys.argv[4], 'w'), indent=1)
print({k: v for k, v in res.items() if k != 'pairs'})
for p in res['pairs']:
    print('  ', p)

#!/usr/bin/env python3
"""Join each audit report to its agency's by-facility table and classify the join.

Usage: python3 -I 02_build_pairs.py PARSED_JSONL[,PARSED_JSONL...] AGENCY_JSON CROSSWALK_CSV OUT_JSON

PARSED_JSONL   output of 04_parse_reports.py (one record per audit report)
AGENCY_JSON    output of 01_agency_tables.py
CROSSWALK_CSV  audit number -> row name(s) in the agency table, joined with "+" when one audit covers two rows.
               It contains facility names, so it is NOT in the repository; anyone can rebuild it from the audit
               directory's own CSV export (Audit Number, Facility Name) and the agency tables.

The audit window is taken as the 12 months ending the day before the first onsite day.
"fair"  = at least 274 days (nine months) of that window fall in one calendar year the agency has published by facility.
"range" = no year reaches 274 days, but every year the window touches is published.
"""
import csv, datetime as dt, json, sys

parsed = {}
for p in sys.argv[1].split(','):
    for l in open(p):
        r = json.loads(l)
        parsed[r['audit_number']] = r
agency = json.load(open(sys.argv[2]))
cross = list(csv.DictReader(open(sys.argv[3])))


def year_back(d):
    try:
        return d.replace(year=d.year - 1)
    except ValueError:
        return d.replace(year=d.year - 1, day=28)


def overlap(end_excl, year):
    a, b = year_back(end_excl), end_excl - dt.timedelta(1)
    lo, hi = max(a, dt.date(year, 1, 1)), min(b, dt.date(year, 12, 31))
    return max(0, (hi - lo).days + 1)


def agency_counts(st, year, keys):
    t = agency.get('%s_%d' % (st, year))
    if t is None:
        return None
    got = [t[k] for k in keys.split('+') if k in t]
    if not got:
        return None
    out = {}
    for g in got:
        for k, v in g.items():
            if isinstance(v, int):
                out[k] = out.get(k, 0) + v
    return out


def audit_counts(r):
    sa, sh = r.get('sa_overview') or {}, r.get('sh_overview') or {}
    f = lambda o, i: (o.get('rows') or [[None], [None]])[i][0]
    t = lambda o: (o.get('total') or [None])[0]
    return dict(ii_abuse=f(sa, 0), si_abuse=f(sa, 1), abuse_typed=t(sa), ii_harass=f(sh, 0), si_harass=f(sh, 1), harass_typed=t(sh))


def outcomes(r, t):
    """sum of the administrative-outcome cells (ongoing, unfounded, unsubstantiated, substantiated) for abuse or harassment"""
    rows = (r.get(t + '_admin_outcomes') or {}).get('rows') or []
    v = [c for x in rows for c in x]
    return sum(v) if v and all(c is not None for c in v) else None


pairs, skipped = [], []
for c in cross:
    r = parsed.get(c['audit_number'])
    if r is None:
        skipped.append((c['state'], 'report not on disk'))
        continue
    s, e = dt.date.fromisoformat(r['onsite_start']), dt.date.fromisoformat(r['onsite_end'])
    fixed = ''
    if (e - s).days > 200:   # a year typed wrongly in the start date; the interim report date confirms the end date
        s, fixed = dt.date(e.year, s.month, s.day), 'start year corrected'
    ov = {y: overlap(s, y) for y in range(s.year - 1, s.year + 1)}
    best = max(ov, key=lambda y: ov[y])
    ag = {y: agency_counts(c['state'], y, c['agency_keys']) for y in range(s.year - 2, s.year + 1)}
    touched = [y for y in ov if ov[y] > 0]
    if ov[best] >= 274 and ag.get(best) is not None:
        kind = 'fair'
    elif ov[best] < 274 and all(ag.get(y) is not None for y in touched):
        kind = 'range'
    else:
        kind = 'none'
    pairs.append(dict(state=c['state'], audit_number=c['audit_number'], facility=c['facility_name'], agency_keys=c['agency_keys'],
                      operator=c['operator'], onsite_start=s.isoformat(), date_note=fixed, template=r['template'], kind=kind, year=best,
                      overlap_days=ov, agency={y: v for y, v in ag.items() if v is not None}, audit=audit_counts(r),
                      flags=[r['flags']['sa_overview'], r['flags']['sh_overview']], files_sampled=r.get('sa_files_reviewed'),
                      abuse_outcomes=outcomes(r, 'sa'), harass_outcomes=outcomes(r, 'sh'), pop=r['pop_day_one'], adp=r['adp_12m'],
                      interim=r['interim_date'], final=r['final_date']))
json.dump(pairs, open(sys.argv[4], 'w'), indent=1)
import collections
print(collections.Counter((p['state'], p['operator'], p['kind']) for p in pairs))
print(collections.Counter((p['state'], p['kind'], p['year']) for p in pairs if p['kind'] == 'fair'))
print('skipped', collections.Counter(skipped))

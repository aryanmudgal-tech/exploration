#!/usr/bin/env python3
"""Compute directory-level statistics from the state CSV exports.
Usage: python3 -I 02_directory_stats.py CSV_DIR OUT_JSON
No auditor or facility names are written to the output."""
import csv, glob, json, os, sys, collections, datetime as dt
src, out = sys.argv[1], sys.argv[2]
rows = []
for f in sorted(glob.glob(os.path.join(src, '*.csv'))):
    if os.path.getsize(f) == 0: continue
    with open(f, newline='', encoding='utf-8-sig') as fh:
        for r in csv.DictReader(fh):
            r['_file_state'] = os.path.basename(f)[:2]
            rows.append(r)
cols = list(rows[0].keys())
print('columns', cols, file=sys.stderr)
def col(name):
    for c in cols:
        if name.lower() in c.lower(): return c
    raise KeyError(name)
C_NUM, C_AUD, C_STAT = col('audit number'), col('auditor'), col('completion')
C_TYPE, C_S, C_E = col('facility type'), col('start'), col('end')
C_FAC, C_AG, C_TP, C_ST = col('facility name'), col('agency'), col('third'), col('state')
C_VAL = col('validation')
res = {'rows': len(rows), 'unique_audit_numbers': len({r[C_NUM] for r in rows}), 'columns': cols}
res['status'] = dict(collections.Counter(r[C_STAT] for r in rows))
res['validation'] = dict(collections.Counter(r[C_VAL] for r in rows))
done = [r for r in rows if r[C_STAT].strip().lower() == 'completed']
res['completed'] = len(done)
def pd(s):
    s = s.strip()
    for fmt in ('%Y-%m-%d', '%m/%d/%Y', '%m/%d/%y', '%B %d, %Y'):
        try: return dt.datetime.strptime(s[:len(s)], fmt).date()
        except ValueError: pass
    return None
ends = [pd(r[C_E]) for r in done]; ends_ok = [e for e in ends if e]
res['completed_onsite_end_min'] = str(min(ends_ok)); res['completed_onsite_end_max'] = str(max(ends_ok))
res['completed_missing_end_date'] = len(ends) - len(ends_ok)
starts_all = [pd(r[C_S]) for r in rows if pd(r[C_S])]
res['all_onsite_start_min'] = str(min(starts_all)); res['all_onsite_start_max'] = str(max(starts_all))
res['completed_by_facility_type'] = dict(collections.Counter(r[C_TYPE] for r in done))
res['completed_by_end_year'] = dict(sorted(collections.Counter(str(e.year) for e in ends_ok).items()))
# auditors: exact string and normalised string
def norm(s): return ' '.join(s.lower().replace('.', '').replace(',', ' ').split())
aud = collections.Counter(r[C_AUD].strip() for r in done)
audn = collections.Counter(norm(r[C_AUD]) for r in done)
res['auditor_field_blank_completed'] = aud.get('', 0)
res['auditor_field_multi_name_completed'] = sum(v for k, v in aud.items() if ';' in k or ' and ' in k.lower() or '&' in k or '|' in k)
res['distinct_auditors_exact'] = len([k for k in aud if k]); res['distinct_auditors_normalised'] = len([k for k in audn if k])
cnt = sorted(aud.values(), reverse=True); n = sum(cnt)
res['top_share'] = {str(k): round(100 * sum(cnt[:k]) / n, 2) for k in (1, 5, 10, 25, 50)}
res['top_counts'] = {str(k): sum(cnt[:k]) for k in (1, 5, 10, 25, 50)}
res['max_audits_one_auditor'] = cnt[0]
res['median_audits_per_auditor'] = sorted(cnt)[len(cnt) // 2]
res['auditors_with_1_to_5'] = sum(1 for c in cnt if c <= 5)
res['hhi_auditors'] = round(sum((c / n) ** 2 for c in cnt) * 10000, 1)
# per auditor per calendar year max
ay = collections.Counter((r[C_AUD].strip(), e.year) for r, e in zip(done, ends) if e)
res['max_completed_by_one_auditor_in_one_year'] = max(ay.values())
# auditor workload distribution per year (count of auditor-years above thresholds)
res['auditor_years_ge_30'] = sum(1 for v in ay.values() if v >= 30)
res['auditor_years_total'] = len(ay)
# onsite span
span = collections.Counter(); bad = 0; spans = []
for r in done:
    s, e = pd(r[C_S]), pd(r[C_E])
    if not s or not e: span['missing'] += 1; continue
    d = (e - s).days + 1
    spans.append((d, r[C_TYPE]))
    if d < 1 or d > 14: span['implausible(<1 or >14)'] += 1
    elif d >= 4: span['4+'] += 1
    else: span[str(d)] += 1
res['onsite_span_days_completed'] = dict(span)
res['one_day_by_type'] = dict(collections.Counter(t for d, t in spans if d == 1))
res['span_by_type_median'] = {t: sorted(d for d, tt in spans if tt == t and 1 <= d <= 14)[len([1 for d, tt in spans if tt == t and 1 <= d <= 14]) // 2] for t in set(t for _, t in spans)}
res['distinct_facilities_completed(name+city+state)'] = len({(norm(r[C_FAC]), norm(r.get(col('city'), '')), r[C_ST]) for r in done})
res['distinct_agencies_completed'] = len({norm(r[C_AG]) for r in done})
res['third_party_blank_completed'] = sum(1 for r in done if not r[C_TP].strip())
res['distinct_third_party_completed'] = len({norm(r[C_TP]) for r in done if r[C_TP].strip()})
res['completed_by_state'] = dict(sorted(collections.Counter(r['_file_state'] for r in done).items(), key=lambda x: -x[1]))
res['audit_type'] = dict(collections.Counter(r[col('audit type')] for r in rows))
# concentration within state: share of completed audits in each state done by that state's busiest auditor
bs = collections.defaultdict(collections.Counter)
for r in done: bs[r['_file_state']][r[C_AUD].strip()] += 1
tops = sorted(100 * max(c.values()) / sum(c.values()) for c in bs.values() if sum(c.values()) >= 20)
res['within_state_top_auditor_share_pct(states>=20 audits)'] = {'n_states': len(tops), 'min': round(tops[0], 1), 'median': round(tops[len(tops) // 2], 1), 'max': round(tops[-1], 1)}
# repeat audits of same facility
fc = collections.Counter((norm(r[C_FAC]), r[C_ST]) for r in done)
res['facilities_with_2plus_completed'] = sum(1 for v in fc.values() if v >= 2)
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps(res, indent=1))

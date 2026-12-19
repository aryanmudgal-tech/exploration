#!/usr/bin/env python3
"""Extra checks: layout versions, confounding of 'standards exceeded' by auditor and agency,
where 'ongoing' investigations concentrate, and directory 'Completed' rows without a report in the ZIP.
Usage: python3 -I 07_extras.py PARSED_JSONL CSV_DIR TXT_DIR OUT_JSON   (aggregate output only)"""
import json, csv, glob, os, sys, re, collections
parsed, csvdir, txtdir, outp = sys.argv[1:5]
R = [json.loads(l) for l in open(parsed)]
D = {}
for f in glob.glob(os.path.join(csvdir, '*.csv')):
    if os.path.getsize(f) == 0: continue
    for row in csv.DictReader(open(f, newline='', encoding='utf-8-sig')): D[row['Audit Number']] = row
out = {}
# 1. layout versions: the question number carried by the same question, by year of final report
ver = collections.Counter(); 
for r in R:
    t = open(os.path.join(txtdir, '%s__%s.txt' % (r['stratum'], r['audit_number'])), encoding='utf-8', errors='replace').read()
    m = re.search(r'(\d{1,3})\.\s+Total number of SEXUAL ABUSE allegations', t)
    r['qnum'] = m.group(1) if m else 'none'
    ver[(r['template'], r['qnum'], (r['final_date'] or '')[:4])] += 1
out['question_number_of_sexual_abuse_allegation_table_by_template_and_final_year'] = {'%s|q%s|%s' % k: v for k, v in sorted(ver.items())}
out['distinct_layout_versions'] = len({(r['template'], r['qnum']) for r in R})
out['pages_per_report'] = {'min': min(r['n_pages'] for r in R), 'median': sorted(r['n_pages'] for r in R)[len(R) // 2], 'max': max(r['n_pages'] for r in R)}
# 2. eta-squared (share of variance between groups) for standards exceeded
def eta2(rows, key, val):
    rows = [r for r in rows if val(r) is not None]
    g = collections.defaultdict(list)
    for r in rows: g[key(r)].append(val(r))
    allv = [v for vs in g.values() for v in vs]; m = sum(allv) / len(allv)
    sst = sum((v - m) ** 2 for v in allv); ssb = sum(len(vs) * (sum(vs) / len(vs) - m) ** 2 for vs in g.values())
    return {'groups': len(g), 'n': len(allv), 'eta_squared': round(ssb / sst, 3) if sst else None}
aud = lambda r: D[r['audit_number']]['Auditor']; ag = lambda r: D[r['audit_number']]['Agency Name']
ex = lambda r: r['n_exceeded']
out['standards_exceeded_variance_between'] = {'stratum': eta2(R, lambda r: r['stratum'], ex), 'agency': eta2(R, ag, ex), 'auditor': eta2(R, aud, ex)}
# auditors who appear in 2+ agencies, and agencies with 2+ auditors (is the design crossed enough to separate them?)
a2g = collections.defaultdict(set); g2a = collections.defaultdict(set)
for r in R: a2g[aud(r)].add(ag(r)); g2a[ag(r)].add(aud(r))
out['crossing'] = {'auditors': len(a2g), 'auditors_seen_in_2plus_agencies': sum(1 for v in a2g.values() if len(v) > 1), 'agencies': len(g2a), 'agencies_with_2plus_auditors': sum(1 for v in g2a.values() if len(v) > 1),
                   'reports_in_agencies_with_single_auditor': sum(1 for r in R if len(g2a[ag(r)]) == 1)}
# within the largest single-agency block: how many auditors, and range of auditor medians (no names)
big = collections.Counter(ag(r) for r in R).most_common(2)
blocks = []
for name, n in big:
    sub = [r for r in R if ag(r) == name and r['n_exceeded'] is not None]
    per = collections.defaultdict(list)
    for r in sub: per[aud(r)].append(r['n_exceeded'])
    meds = sorted(sorted(v)[len(v) // 2] for v in per.values() if len(v) >= 3)
    blocks.append({'reports': len(sub), 'auditors': len(per), 'auditors_with_3plus_reports': len(meds), 'auditor_median_exceeded_min': meds[0] if meds else None, 'auditor_median_exceeded_max': meds[-1] if meds else None, 'eta_squared_auditor_within_agency': eta2(sub, aud, ex)['eta_squared']})
out['two_largest_single_agency_blocks'] = blocks
# 3. where "ongoing" administrative sexual-abuse investigations concentrate
og = {}
for s in sorted({r['stratum'] for r in R}):
    sub = [r for r in R if r['stratum'] == s and r['sa_admin_outcomes'] and r['sa_admin_outcomes']['total'] and None not in r['sa_admin_outcomes']['total']]
    tot = [sum(r['sa_admin_outcomes']['total'][i] for r in sub) for i in range(4)]
    og[s] = {'ongoing': tot[0], 'unfounded': tot[1], 'unsubstantiated': tot[2], 'substantiated': tot[3], 'ongoing_pct': round(100 * tot[0] / sum(tot), 1) if sum(tot) else None, 'substantiated_pct_of_closed': round(100 * tot[3] / sum(tot[1:]), 1) if sum(tot[1:]) else None}
out['sa_admin_outcomes_by_stratum'] = og
# 4. directory rows marked Completed in the sampled strata without a report in the ZIP
strata = {'CA_Lockup': ('CA', 'Lockup'), 'CA_Prison': ('CA', 'Prison'), 'IL_Jail': ('IL', 'Jail'), 'NY_Prison': ('NY', 'Prison'), 'OH_JuvenileFacility': ('OH', 'Juvenile Facility'), 'OK_Prison': ('OK', 'Prison'), 'TX_Jail': ('TX', 'Jail'), 'WA_CommunityConfinement': ('WA', 'Community Confinement')}
have = {r['audit_number'] for r in R}; miss = []; tot = 0
for s, (st, ty) in strata.items():
    for k, row in D.items():
        if row['Facility State'] == st and row['Facility Type'] == ty and row['Completion Status'] == 'Completed':
            tot += 1
            if k not in have: miss.append(row['Onsite End Date'])
out['completed_rows_in_sampled_strata'] = tot; out['completed_rows_without_report_in_zip'] = len(miss)
out['onsite_end_dates_of_rows_without_report'] = sorted(miss)
lag = sorted(r['days_onsite_end_to_final'] for r in R if r.get('days_onsite_end_to_final') is not None)
out['share_final_within_90_days_of_onsite_end'] = round(100 * sum(1 for x in lag if x <= 90) / len(lag), 1)
json.dump(out, open(outp, 'w'), indent=1); print(json.dumps(out, indent=1))

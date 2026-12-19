#!/usr/bin/env python3
"""Aggregate analysis of parsed PREA final audit reports joined to the directory export.
Usage: python3 -I 06_analyze.py PARSED_JSONL CSV_DIR OUT_DIR
Writes aggregate JSON/CSV only: no auditor names, no facility names, no audit numbers."""
import json, csv, glob, os, sys, collections, statistics as st
parsed, csvdir, outdir = sys.argv[1:4]
os.makedirs(outdir, exist_ok=True)
R = [json.loads(l) for l in open(parsed)]
D = {}
for f in glob.glob(os.path.join(csvdir, '*.csv')):
    if os.path.getsize(f) == 0: continue
    for row in csv.DictReader(open(f, newline='', encoding='utf-8-sig')): D[row['Audit Number']] = row
for r in R: r['dir'] = D.get(r['audit_number'], {})
N = len(R)
def q(vals, ps=(0, .1, .25, .5, .75, .9, 1)):
    v = sorted(x for x in vals if x is not None)
    if not v: return {}
    return {'n': len(v), **{('p%d' % int(p * 100)): v[min(len(v) - 1, int(round(p * (len(v) - 1))))] for p in ps}, 'mean': round(sum(v) / len(v), 1), 'sum': sum(v)}
def share(k, n): return {'k': k, 'n': n, 'pct': round(100 * k / n, 1) if n else None}
def tot(r, t, col=0):
    x = r.get(t)
    if not x or x['total'] is None: return None
    return x['total'][col]
out = {'n_reports': N}
strata = sorted({r['stratum'] for r in R})
out['by_stratum_n'] = {s: sum(1 for r in R if r['stratum'] == s) for s in strata}
out['template'] = dict(collections.Counter(r['template'] for r in R))
out['oas_reports_with_agency_level_section'] = sum(1 for r in R if r['n_summary_blocks'] == 2)
out['final_report_year'] = dict(sorted(collections.Counter((r['final_date'] or 'none')[:4] for r in R).items()))
out['distinct_auditors_in_sample'] = len({r['dir'].get('Auditor') for r in R})
out['distinct_agencies_in_sample'] = len({r['dir'].get('Agency Name') for r in R})
out['directory_join_missing'] = sum(1 for r in R if not r['dir'])
out['standards_determined_per_report'] = dict(collections.Counter(str(r['n_standards_determined']) for r in R))
# --- standards
ok = [r for r in R if r['n_not_met'] is not None]
out['standards'] = {
 'parsed': share(len(ok), N),
 'zero_not_met': share(sum(1 for r in ok if r['n_not_met'] == 0), len(ok)),
 'not_met_distribution': dict(collections.Counter(r['n_not_met'] for r in ok)),
 'any_exceeded': share(sum(1 for r in ok if r['n_exceeded'] > 0), len(ok)),
 'five_plus_exceeded': share(sum(1 for r in ok if r['n_exceeded'] >= 5), len(ok)),
 'exceeded_quantiles': q([r['n_exceeded'] for r in ok]),
 'exceeded_hist': dict(sorted(collections.Counter(min(r['n_exceeded'], 20) for r in ok).items())),
 'summary_equals_determination_lines_oas': share(sum(1 for r in R if r['summary_matches_det_lines']), sum(1 for r in R if r['template'] == 'oas')),
}
# --- corrective action
out['corrective_action'] = {
 'interim_report_date_present': share(sum(1 for r in R if r['has_interim']), N),
 'by_stratum': {s: share(sum(1 for r in R if r['stratum'] == s and r['has_interim']), out['by_stratum_n'][s]) for s in strata},
 'narrative_has_verification_section_given_interim': share(sum(1 for r in R if r['has_interim'] and r['n_verif_corrective_sections'] > 0), sum(1 for r in R if r['has_interim'])),
 'narrative_has_verification_section_given_no_interim': share(sum(1 for r in R if not r['has_interim'] and r['n_verif_corrective_sections'] > 0), sum(1 for r in R if not r['has_interim'])),
 'days_onsite_end_to_final_quantiles': q([r.get('days_onsite_end_to_final') for r in R]),
 'days_onsite_end_to_final_with_interim': q([r.get('days_onsite_end_to_final') for r in R if r['has_interim']]),
 'days_onsite_end_to_final_without_interim': q([r.get('days_onsite_end_to_final') for r in R if not r['has_interim']]),
}
# --- population, days
out['population_day_one'] = {'all': q([r['pop_day_one'] for r in R]), 'zero_population_on_day_one': sum(1 for r in R if r['pop_day_one'] == 0),
 'by_stratum': {s: q([r['pop_day_one'] for r in R if r['stratum'] == s]) for s in strata}}
out['adp_12m'] = {'all': q([r['adp_12m'] for r in R])}
out['onsite_days_span'] = {'hist': dict(sorted(collections.Counter(r['onsite_days_span'] for r in R).items())),
 'by_stratum_median': {s: q([r['onsite_days_span'] for r in R if r['stratum'] == s]).get('p50') for s in strata},
 'report_dates_equal_directory_dates': share(sum(1 for r in R if r['dir'] and r['onsite_start'] == r['dir'].get('Onsite Start Date') and r['onsite_end'] == r['dir'].get('Onsite End Date')), N)}
# --- allegations
def alle(sub):
    n = len(sub)
    sa = [tot(r, 'sa_overview') for r in sub]; sh = [tot(r, 'sh_overview') for r in sub]
    d = {'n': n, 'sa_stated': sum(1 for x in sa if x is not None), 'sh_stated': sum(1 for x in sh if x is not None),
         'sa_zero': share(sum(1 for x in sa if x == 0), sum(1 for x in sa if x is not None)),
         'sh_zero': share(sum(1 for x in sh if x == 0), sum(1 for x in sh if x is not None)),
         'both_zero': share(sum(1 for a, b in zip(sa, sh) if a == 0 and b == 0), sum(1 for a, b in zip(sa, sh) if a is not None and b is not None)),
         'sa_quantiles': q(sa), 'sh_quantiles': q(sh)}
    return d
out['allegations_12m'] = {'all': alle(R), 'by_stratum': {s: alle([r for r in R if r['stratum'] == s]) for s in strata}}
bands = [(0, 0), (1, 50), (51, 250), (251, 1000), (1001, 10**9)]
out['allegations_12m']['by_population_band'] = {('%d-%s' % (a, b if b < 10**9 else 'up')): alle([r for r in R if r['pop_day_one'] is not None and a <= r['pop_day_one'] <= b]) for a, b in bands}
# who the alleged perpetrator is (row 0 = confined person on confined person, row 1 = staff on confined person)
def rowsum(t, i, col=0): return sum(r[t]['rows'][i][col] for r in R if r[t] and len(r[t]['rows']) == 2 and r[t]['rows'][i][col] is not None)
out['allegations_12m']['sa_inmate_on_inmate_sum'] = rowsum('sa_overview', 0); out['allegations_12m']['sa_staff_on_inmate_sum'] = rowsum('sa_overview', 1)
out['allegations_12m']['sh_inmate_on_inmate_sum'] = rowsum('sh_overview', 0); out['allegations_12m']['sh_staff_on_inmate_sum'] = rowsum('sh_overview', 1)
# investigations and outcomes (Total rows as stated)
def colsum(t, col): return sum(tot(r, t, col) or 0 for r in R)
out['investigations_sa'] = {'allegations': colsum('sa_overview', 0), 'criminal': colsum('sa_overview', 1), 'administrative': colsum('sa_overview', 2), 'both': colsum('sa_overview', 3)}
out['investigations_sh'] = {'allegations': colsum('sh_overview', 0), 'criminal': colsum('sh_overview', 1), 'administrative': colsum('sh_overview', 2), 'both': colsum('sh_overview', 3)}
for nm, t in (('sa', 'sa_admin_outcomes'), ('sh', 'sh_admin_outcomes')):
    c = [colsum(t, i) for i in range(4)]; s = sum(c)
    out['admin_outcomes_' + nm] = {k: {'n': v, 'pct': round(100 * v / s, 1) if s else None} for k, v in zip(['ongoing', 'unfounded', 'unsubstantiated', 'substantiated'], c)}
for nm, t in (('sa', 'sa_criminal_outcomes'), ('sh', 'sh_criminal_outcomes')):
    c = [colsum(t, i) for i in range(5)]
    out['criminal_outcomes_' + nm] = dict(zip(['ongoing', 'referred_for_prosecution', 'indicted_or_case_filed', 'convicted_or_adjudicated', 'acquitted'], c))
out['reports_with_any_substantiated_sa'] = share(sum(1 for r in R if (tot(r, 'sa_admin_outcomes', 3) or 0) > 0), N)
# --- internal consistency of the stated tables
fl = collections.Counter()
anybad = 0; anyx = 0
for r in R:
    b = False; x = False
    for t, v in r['flags'].items():
        if t.endswith('overview') or t.endswith('outcomes'):
            fl[(t, v)] += 1
            if v == 'ok_total_differs_from_row_sum': b = True
            if v == 'ok_with_unstated_cells': x = True
    anybad += b; anyx += x
out['table_consistency'] = {'cells_status': {'%s|%s' % k: v for k, v in sorted(fl.items())},
 'reports_with_a_total_row_that_differs_from_its_row_sum': share(anybad, N), 'reports_with_X_or_non_numeric_cells': share(anyx, N)}
def inv_gap(r):
    t = r['sa_overview']['total'] if r['sa_overview'] else None
    if not t or any(v is None for v in t): return None
    a, c, ad, both = t
    return a - (c + ad + both)   # form columns: criminal only? administrative only? both -> see README caveat
gaps = [inv_gap(r) for r in R]
out['table_consistency']['sa_allegations_exceed_criminal_plus_admin_plus_both'] = share(sum(1 for g in gaps if g is not None and g > 0), sum(1 for g in gaps if g is not None))
out['table_consistency']['sa_allegations_exceed_max_single_reading'] = share(sum(1 for r in R if r['sa_overview'] and r['sa_overview']['total'] and None not in r['sa_overview']['total'] and r['sa_overview']['total'][0] > sum(r['sa_overview']['total'][1:])), N)
def out_gap(r):
    a = tot(r, 'sa_overview', 0); o = r['sa_admin_outcomes']['total'] if r['sa_admin_outcomes'] else None; c = r['sa_criminal_outcomes']['total'] if r['sa_criminal_outcomes'] else None
    if a is None or not o or not c or None in o or None in c: return None
    return a - sum(o) - sum(c)
og = [out_gap(r) for r in R]
out['table_consistency']['sa_allegations_vs_sum_of_all_outcomes'] = {'comparable': sum(1 for g in og if g is not None), 'equal': sum(1 for g in og if g == 0), 'allegations_higher': sum(1 for g in og if g is not None and g > 0), 'outcomes_higher': sum(1 for g in og if g is not None and g < 0)}
# --- Handbook v2.1 interview minimums (tables 2-5) and Table 6 time estimate
def minimum(ftype, pop):
    pj = 'Prison' in ftype
    steps = [(50, 10), (100, 16), (250, 20), (500, 26), (1000, 30), (2500, 40), (10**9, 50)] if pj else [(50, 10), (100, 16), (250, 20), (500, 26), (10**9, 30)]
    for hi, m in steps:
        if pop <= hi: return m
def est_days(ftype, pop):
    if 'Prison' in ftype: tb = [(50, 2.0), (100, 2.2), (250, 2.4), (500, 2.6), (1000, 2.7), (2500, 3.0), (10**9, 3.4)]
    elif 'Lockup' in ftype: tb = [(50, 1.7), (100, 1.9), (250, 2.0), (500, 2.2), (10**9, 2.4)]
    elif 'Juvenile' in ftype: tb = [(50, 1.9), (100, 2.1), (250, 2.3), (500, 2.5), (10**9, 2.6)]
    else: tb = [(50, 1.7), (100, 1.9), (250, 2.1), (500, 2.3), (10**9, 2.4)]
    for hi, d in tb:
        if pop <= hi: return d
hb = {'comparable': 0, 'below_overall_minimum': 0, 'below_minimum_and_below_population': 0, 'random_staff_below_12': 0, 'random_staff_comparable': 0, 'onsite_span_below_table6_estimate': 0, 'by_stratum': {}}
short = collections.Counter(); comp = collections.Counter(); days_short = collections.Counter()
for r in R:
    ft = r['template_facility_type'] or ''
    if r['template'] == 'legacy': ft = 'Prison'
    p, ri, ti = r['pop_day_one'], r['random_inmate_interviews'], r['targeted_inmate_interviews']
    if r['random_staff_interviews'] is not None:
        hb['random_staff_comparable'] += 1; hb['random_staff_below_12'] += r['random_staff_interviews'] < 12
    if p is not None and r['onsite_days_span'] is not None:
        if r['onsite_days_span'] < est_days(ft, p): hb['onsite_span_below_table6_estimate'] += 1; days_short[r['stratum']] += 1
    if None in (p, ri, ti): continue
    hb['comparable'] += 1; comp[r['stratum']] += 1
    m = minimum(ft, p)
    if ri + ti < m:
        hb['below_overall_minimum'] += 1
        if ri + ti < p: hb['below_minimum_and_below_population'] += 1; short[r['stratum']] += 1
hb['by_stratum'] = {s: {'comparable': comp[s], 'below_minimum_and_below_population': short[s], 'onsite_span_below_table6_estimate': days_short[s]} for s in strata}
out['handbook_checks'] = hb
# --- who signed: concentration inside the sample (count only)
ac = sorted(collections.Counter(r['dir'].get('Auditor') for r in R).values(), reverse=True)
out['sample_auditor_concentration'] = {'distinct': len(ac), 'top5_share_pct': round(100 * sum(ac[:5]) / N, 1)}
out['third_party_contractor_listed_in_directory'] = share(sum(1 for r in R if r['dir'].get('Third-Party Contractor', '').strip()), N)
# --- comparison with BJS SSV state-prison rows (2022): latest audit per facility of the state prison agency
def state_sum(stratum, agency_rx):
    import re
    latest = {}
    for r in R:
        if r['stratum'] != stratum or not re.search(agency_rx, r['dir'].get('Agency Name', '')): continue
        k = r['dir'].get('Facility Name')
        if k not in latest or r['onsite_end'] > latest[k]['onsite_end']: latest[k] = r
    v = list(latest.values())
    return {'facilities': len(v), 'reports_in_stratum_for_agency': sum(1 for r in R if r['stratum'] == stratum and re.search(agency_rx, r['dir'].get('Agency Name', ''))),
            'sa_allegations_sum': sum(tot(r, 'sa_overview') or 0 for r in v), 'sh_allegations_sum': sum(tot(r, 'sh_overview') or 0 for r in v),
            'sa_unstated': sum(1 for r in v if tot(r, 'sa_overview') is None), 'day_one_population_sum': sum(r['pop_day_one'] or 0 for r in v),
            'substantiated_sa_admin_sum': sum(tot(r, 'sa_admin_outcomes', 3) or 0 for r in v),
            'onsite_end_range': [min(r['onsite_end'] for r in v), max(r['onsite_end'] for r in v)] if v else None}
out['bjs_comparison'] = {
 'NY_state_prison_system': {'audit_corpus_latest_per_facility': state_sum('NY_Prison', r'New York.*Correction'),
   'bjs_ssv_2022': {'prisoners_in_custody': 31172, 'abuse_type_allegations(nonconsensual+abusive contact+staff sexual misconduct)': 91 + 8 + 379, 'harassment_allegations': 24 + 110, 'substantiated_abuse_type': 0 + 0 + 2}},
 'CA_state_prison_system': {'audit_corpus_latest_per_facility': state_sum('CA_Prison', r'California Department of Corrections'),
   'bjs_ssv_2022': {'prisoners_in_custody': 95707, 'abuse_type_allegations(nonconsensual+abusive contact+staff sexual misconduct)': 181 + 171 + 392, 'harassment_allegations': 123 + 410, 'substantiated_abuse_type': 3 + 6 + 31}},
 'OK_state_prison_system': {'audit_corpus_latest_per_facility': state_sum('OK_Prison', r'Oklahoma Department of Corrections'),
   'bjs_ssv_2022': {'prisoners_in_custody': 17471, 'abuse_type_allegations(nonconsensual+abusive contact+staff sexual misconduct)': 59 + 9 + 34, 'harassment_allegations': 12 + 6, 'substantiated_abuse_type': 2 + 3 + 10}},
}
pr = [r for r in R if r['stratum'] in ('NY_Prison', 'CA_Prison', 'OK_Prison') and tot(r, 'sa_overview') is not None and tot(r, 'sh_overview') is not None and r['adp_12m']]
out['bjs_comparison']['prison_strata_rate_per_1000_adp'] = {'reports': len(pr), 'allegations_sa_plus_sh': sum(tot(r, 'sa_overview') + tot(r, 'sh_overview') for r in pr), 'adp_sum': sum(r['adp_12m'] for r in pr),
  'rate': round(1000 * sum(tot(r, 'sa_overview') + tot(r, 'sh_overview') for r in pr) / sum(r['adp_12m'] for r in pr), 1), 'bjs_2022_all_prisons_rate_per_1000': 20.9, 'bjs_2022_state_prisons_rate_per_1000': 23.8}
json.dump(out, open(os.path.join(outdir, 'sample_results.json'), 'w'), indent=1)
# per-stratum CSV
with open(os.path.join(outdir, 'sample_by_stratum.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['stratum', 'reports', 'zero_not_met', 'any_exceeded', 'median_exceeded', 'interim_report_present', 'median_day_one_population', 'median_onsite_span_days', 'sa_allegations_median', 'sa_allegations_sum', 'sa_zero_reports', 'sh_allegations_sum', 'both_zero_reports', 'substantiated_sa_admin_sum', 'reports_below_interview_minimum'])
    for s in strata + ['ALL']:
        sub = [r for r in R if s == 'ALL' or r['stratum'] == s]; okk = [r for r in sub if r['n_not_met'] is not None]
        sa = [tot(r, 'sa_overview') for r in sub]; sh = [tot(r, 'sh_overview') for r in sub]
        w.writerow([s, len(sub), sum(1 for r in okk if r['n_not_met'] == 0), sum(1 for r in okk if r['n_exceeded'] > 0), st.median([r['n_exceeded'] for r in okk]), sum(1 for r in sub if r['has_interim']),
                    st.median([r['pop_day_one'] for r in sub if r['pop_day_one'] is not None]), st.median([r['onsite_days_span'] for r in sub]),
                    st.median([x for x in sa if x is not None]), sum(x for x in sa if x is not None), sum(1 for x in sa if x == 0), sum(x for x in sh if x is not None),
                    sum(1 for a, b in zip(sa, sh) if a == 0 and b == 0), sum(tot(r, 'sa_admin_outcomes', 3) or 0 for r in sub),
                    short[s] if s != 'ALL' else sum(short.values())])
print(json.dumps(out, indent=1))

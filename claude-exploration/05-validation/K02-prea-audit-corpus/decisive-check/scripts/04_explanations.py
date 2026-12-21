#!/usr/bin/env python3
"""Follow-up tests of the innocent explanations. Written AFTER seeing the output of 03_compare.py: treat as exploratory.

Usage: python3 -I 04_explanations.py SCRIPT_03 PAIRS_JSON OUT_JSON [DIRECTORY_CSV_DIR]

SCRIPT_03 is the path of 03_compare.py. Its functions are read from that file so that both scripts apply one set of rules
(python3 -I does not allow importing from the script's own folder). DIRECTORY_CSV_DIR, if given, is only used to count how
many different lead auditors stand behind the pairs; no name is written or printed.
"""
import collections, csv, glob, json, os, sys, tempfile

src = open(sys.argv[1]).read().split("fair = [p for p in pairs if p['kind'] == 'fair']")[0]
argv, sys.argv = sys.argv, [sys.argv[1], sys.argv[2], tempfile.mkdtemp()]
exec(compile(src, '03_compare_functions', 'exec'))
sys.argv = argv
R = {}
fair = [p for p in pairs if p['kind'] == 'fair']
own = lambda st, kind='fair': [p for p in pairs if p['kind'] == kind and p['state'] == st and p['operator'] == 'own']
S = own('IL') + own('GA') + own('SC')
gab = lambda p: G(p, 'abuse', p['year'])


def rowsum(p):
    a = p['audit']
    return a['ii_abuse'] + a['si_abuse'] + a['ii_harass'] + a['si_harass']


print('1. Is a case called abuse in one record and harassment in the other?')
t = [dict(state=p['state'], audit_abuse=A(p, 'abuse'), agency_abuse=gab(p), audit_both=rowsum(p), agency_both=G(p, 'both', p['year'])) for p in S if band(A(p, 'abuse'), gab(p)) == 'over50']
for x in t:
    print('  ', x)
R['over_half_summary'] = dict(pairs=len(t), both_within_one=sum(abs(x['audit_both'] - x['agency_both']) <= 1 for x in t), both_within_25pct=sum(abs(x['audit_both'] - x['agency_both']) <= 0.25 * x['agency_both'] for x in t))
print('  ', R['over_half_summary'])
c = collections.Counter()
for p in S:
    d1, d2 = A(p, 'abuse') - gab(p), (p['audit']['ii_harass'] + p['audit']['si_harass']) - G(p, 'harass', p['year'])
    c['opposite ways' if d1 * d2 < 0 else 'same way' if d1 * d2 > 0 else 'at least one is zero'] += 1
R['direction_of_abuse_and_harassment_gaps'] = dict(c)
print('   gaps in abuse and in harassment point', dict(c))

print('2. Abuse + harassment, adding the typed rows instead of trusting the typed Total')
_A = A


def A(p, m):
    return rowsum(p) if m == 'both' else _A(p, m)


for l, s in (('IL+GA+SC state-run', S), ('IL', own('IL')), ('GA state-run', own('GA')), ('SC', own('SC')), ('PA', own('PA'))):
    compare(s, 'both', l + ', rows summed')

print('3. Pennsylvania without the one report whose table repeats another prison\'s')
seen, dup = {}, set()
for p in sorted([p for p in pairs if p['state'] == 'PA'], key=lambda p: p['onsite_start']):
    k = tuple(p['audit'][x] for x in ('ii_abuse', 'si_abuse', 'ii_harass', 'si_harass'))
    if sum(k) > 20 and k in seen and seen[k] != p['agency_keys']:
        dup.add(p['audit_number'])
    seen.setdefault(k, p['agency_keys'])
print('   repeated tables found:', len(dup))
compare([p for p in own('PA') if p['audit_number'] not in dup], 'both', 'PA, repeat left out')

print('4. Leaving out pairs matched to two agency rows')
compare([p for p in S if '+' not in p['agency_keys']], 'abuse', 'IL+GA+SC, one row each')
R['fair'] = RES['fair']

print('5. Gap by months shared, against the gap the unmatched months alone would give')
R['by_overlap'] = {}
for lo, hi in ((274, 304), (305, 334), (335, 366)):
    s = [p for p in S if lo <= p['overlap_days'][str(p['year'])] <= hi]
    obs = sum(abs(A(p, 'abuse') - gab(p)) for p in s)
    exp = sum(sum(x * abs(k - gab(p)) for k, x in enumerate(model(p, 'abuse'))) for p in s)
    ag = sum(gab(p) for p in s)
    R['by_overlap']['%d-%d' % (lo, hi)] = dict(pairs=len(s), agency_total=ag, observed_gap=obs, window_only_gap=round(exp, 1), observed_per_100=round(100 * obs / ag, 1), window_only_per_100=round(100 * exp / ag, 1))
    print('  ', lo, hi, R['by_overlap']['%d-%d' % (lo, hi)])

print('6. Zeros: does "zero allegations" in the audit match "zero" at the agency? (sexual abuse, all operators)')
al = S + [p for p in fair if p['operator'] == 'contract']
z = collections.Counter((A(p, 'abuse') == 0, gab(p) == 0) for p in al)
R['zeros'] = dict(pairs=len(al), both_zero=z[(True, True)], audit_zero_agency_not=z[(True, False)], agency_zero_audit_not=z[(False, True)], neither_zero=z[(False, False)],
                  agency_counts_when_only_audit_zero=sorted(gab(p) for p in al if A(p, 'abuse') == 0 and gab(p) > 0),
                  audit_counts_when_only_agency_zero=sorted(A(p, 'abuse') for p in al if A(p, 'abuse') > 0 and gab(p) == 0))
print('  ', R['zeros'])
rz = [p for p in pairs if p['kind'] == 'range' and p['state'] in ('IL', 'GA', 'SC') and A(p, 'abuse') == 0]
R['zeros']['range_test_audits_stating_zero'] = [sorted(G(p, 'abuse', y) for y in window(p)) for p in rz]
print('   range-test audits stating zero, with the agency figures for the two adjoining years:', R['zeros']['range_test_audits_stating_zero'])

print('7. Pairs outside the 95% range that the unmatched months alone allow: state, year, audit, agency, days shared, audit both, agency both')
o = []
for p in S:
    f, a = model(p, 'abuse'), A(p, 'abuse')
    if min(sum(f[:a + 1]), sum(f[a:])) < 0.025:
        o.append((p['state'], p['year'], a, gab(p), p['overlap_days'][str(p['year'])], rowsum(p), G(p, 'both', p['year'])))
R['outside_window_only_count'] = len(o)
for x in o:
    print('  ', x)

print('8. Chance: how many pairs would look close if each audit were set beside ANOTHER prison audited in the same state and matched to the same year?')
R['chance_other_prison'] = {}
for l, s8, m in (('IL+GA+SC state-run, sexual abuse', S, 'abuse'), ('PA, abuse and harassment', own('PA'), 'both')):
    groups = collections.defaultdict(list)
    for p in s8:
        groups[(p['state'], p['year'])].append(p)
    e, seen_ok = collections.Counter(), collections.Counter()
    for g in groups.values():
        for p in g:
            b0 = band(_A(p, m), G(p, m, p['year']))
            seen_ok['exact'] += b0 == 'exact'
            seen_ok['within25'] += b0 in ('exact', 'w10', 'w25')
            seen_ok['over50'] += b0 == 'over50'
            for q in g:
                if q is not p:
                    x, y = _A(p, m), G(q, m, q['year'])
                    b, w = band(x, y), 1 / (len(g) - 1)
                    e['exact'] += w * (b == 'exact')
                    e['within25'] += w * (b in ('exact', 'w10', 'w25'))
                    e['over50'] += w * (b == 'over50')
                    e['within1'] += w * (abs(x - y) <= 1)
                    e['gap'] += w * abs(x - y)
    R['chance_other_prison'][l] = dict(pairs=len(s8), right_prison=dict(seen_ok), another_prison=dict(exact=round(e['exact'], 1), within25=round(e['within25'], 1), over50=round(e['over50'], 1), within1=round(e['within1'], 1), mean_gap=round(e['gap'] / len(s8), 1)))
    print('  ', l, R['chance_other_prison'][l])

print('9. Does the allegation table hold the number of files the auditor sampled instead of the number of allegations?')
u = [p for p in S + own('IL', 'range') + own('GA', 'range') + own('SC', 'range') if p['files_sampled'] is not None and A(p, 'abuse') > 0]


def ref(p):
    """agency figure: the matched year for a fair pair, the day-weighted mean of the two years for a range audit"""
    if p['kind'] == 'fair':
        return gab(p)
    w = window(p)
    return sum(G(p, 'abuse', y) * n for y, n in w.items()) / sum(w.values())


R['files_sampled'] = {}
for l, s in (('count equals files sampled', [p for p in u if A(p, 'abuse') == p['files_sampled']]), ('count differs from files sampled', [p for p in u if A(p, 'abuse') != p['files_sampled']])):
    for l2, s2 in (('agency figure 5 or more', [p for p in s if ref(p) >= 5]), ('agency figure under 5', [p for p in s if ref(p) < 5])):
        low = sum(A(p, 'abuse') < 0.75 * ref(p) for p in s2)
        R['files_sampled'][l + ', ' + l2] = dict(audits=len(s2), audit_total=sum(A(p, 'abuse') for p in s2), agency_total=round(sum(ref(p) for p in s2), 1), audit_more_than_25pct_lower=low, audit_less_than_half=sum(A(p, 'abuse') < 0.5 * ref(p) for p in s2))
        print('  ', l, '|', l2, R['files_sampled'][l + ', ' + l2])

print('10. Is agreement better when the report agrees with itself (stated allegations = stated abuse outcomes)?')
R['self_consistency'] = {}
for l, s in (('allegations equal outcomes', [p for p in S if p['abuse_outcomes'] is not None and p['abuse_outcomes'] == A(p, 'abuse')]), ('they differ', [p for p in S if p['abuse_outcomes'] is not None and p['abuse_outcomes'] != A(p, 'abuse')]), ('outcomes not stated', [p for p in S if p['abuse_outcomes'] is None])):
    if s:
        d = [abs(A(p, 'abuse') - gab(p)) for p in s]
        R['self_consistency'][l] = dict(pairs=len(s), within25=sum(band(A(p, 'abuse'), gab(p)) in ('exact', 'w10', 'w25') for p in s), within1=sum(x <= 1 for x in d), over50=sum(band(A(p, 'abuse'), gab(p)) == 'over50' for p in s),
                                        sum_gap=sum(d), agency_total=sum(gab(p) for p in s), gap_per_100=round(100 * sum(d) / sum(gab(p) for p in s), 1))
        print('  ', l, R['self_consistency'][l])

print('12. Do audits run high at small prisons and low at large ones, or is that an effect of grouping by one of two noisy numbers?')
R['grouping_effect'] = {}
for l, key in (('grouped by the agency figure', lambda a, g: g), ('grouped by the audit figure', lambda a, g: a), ('grouped by the mean of the two', lambda a, g: (a + g) / 2)):
    for l2, test in (('under 5', lambda v: v < 5), ('5 or more', lambda v: v >= 5)):
        s = [(A(p, 'abuse'), gab(p)) for p in S if test(key(A(p, 'abuse'), gab(p)))]
        a, g = sum(x for x, _ in s), sum(y for _, y in s)
        R['grouping_effect'][l + ', ' + l2] = dict(pairs=len(s), audit_total=a, agency_total=g, difference_pct=round(100 * (a - g) / g, 1))
        print('  ', l, '|', l2, R['grouping_effect'][l + ', ' + l2])

if len(sys.argv) > 4:
    print('11. How many different lead auditors stand behind the pairs? (counts only, no name and no breakdown by state)')
    who = {}
    for f in glob.glob(os.path.join(sys.argv[4], '*.csv')):
        for r in csv.DictReader(open(f, encoding='utf-8-sig')):
            who[r['Audit Number']] = r['Auditor']
    R['lead_auditors'] = {}
    for l, s in (('IL+GA+SC state-run', S), ('all fair pairs', fair)):
        R['lead_auditors'][l] = dict(pairs=len(s), different_lead_auditors=len({who[p['audit_number']] for p in s}), different_facilities=len({(p['state'], p['agency_keys']) for p in s}))
        print('  ', l, R['lead_auditors'][l])
    R['lead_auditors']['states among IL, GA, SC where one person led every audit compared'] = sum(len({who[p['audit_number']] for p in S if p['state'] == st}) == 1 for st in ('IL', 'GA', 'SC'))
    print('  ', R['lead_auditors'])

json.dump(R, open(sys.argv[3], 'w'), indent=1)

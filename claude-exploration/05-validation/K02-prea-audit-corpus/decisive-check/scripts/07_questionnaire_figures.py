#!/usr/bin/env python3
"""Is the allegation table in an audit report simply the figure the facility gave the auditor?

Usage: python3 -I 07_questionnaire_figures.py PAIRS_JSON PARSED[,PARSED...] OUT_JSON TXT_DIR [TXT_DIR...] [--show]

Before the visit the facility fills in a pre-audit questionnaire (PAQ). Many reports quote its allegation figure in the
text as well as printing the auditor's own table. Where a report quotes it, this script compares three numbers for the
same facility: the questionnaire figure, the auditor's table and the agency's published count for the matching year.
Only sentences that name the questionnaire and give the total number of allegations in the past 12 months are used.
Prints and writes counts only (--show prints the matched sentences for reading by eye, for private use).

It also counts, over all parsed reports, how often zero sexual abuse allegations are stated while outcomes are listed.
"""
import collections, glob, json, os, re, sys

args = [a for a in sys.argv[1:] if a != '--show']
show = '--show' in sys.argv
pairs = [p for p in json.load(open(args[0])) if p['kind'] == 'fair']
rec = {}
for f in args[1].split(','):
    for l in open(f):
        r = json.loads(l)
        rec[r['audit_number']] = r
path = {}
for d in args[3:]:
    for f in glob.glob(os.path.join(d, '*__A*.txt')):
        path.setdefault(re.search(r'__(A\d+)\.txt$', f).group(1), f)

ONES = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
ONES['no'] = 0
TENS = {w: 10 * (i + 2) for i, w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split())}


def num(s):
    s = s.lower().strip('().,')
    if s.isdigit():
        return int(s)
    if s in ONES:
        return ONES[s]
    m = re.match(r'([a-z]+)(?:-\s?([a-z]+))?$', s)
    if m and m.group(1) in TENS:
        return TENS[m.group(1)] + (ONES.get(m.group(2), 0) if m.group(2) else 0)
    return None


W = r'(\(?[A-Za-z0-9]+(?:-\s?[a-z]+)?\)?)'
BOTH2 = re.compile(r'According to the PAQ,? the facility reported ' + W + r' allegations? of sexual abuse and ' + W + r' sexual harassment allegations? in the past twelve months', re.I)
TOTAL = [re.compile(x, re.I) for x in (
    r'The PAQ noted there (?:were|was) ' + W + r' allegations? reported within the previous twelve months',
    r'According to the PAQ,? in the past 12 months,? the number of allegations of sexual abuse and sexual harassment that were received was ' + W,
    r'Pre-Audit Questionnaire \(PAQ\): In the past 12 months, the number of allegations of sexual abuse and sexual harassment that were received was ' + W,
    r'According to the PAQ, in the past 12 months, ' + W + r' allegations of sexual abuse and sexual harassment were received',
    r'According to the PAQ,? the facility reported ' + W + r' allegations of sexual abuse and sexual harassment allegations in the past twelve months',
    r'The PAQ indicated that there were ' + W + r' total allegations in the past 12 months',
    r'The PAQ indicated that there were ' + W + r' (?:\(\d+\) )?total allegations received at the facility in the past twelve',
    r'The PAQ indicated that there were ' + W + r' allegations received at the facility in the past twelve',
    r'The PAQ indicated that there were ' + W + r' allegations of sexual abuse and/or sexual harassment reported within the previous')]


def agency_both(p):
    g = p['agency'][str(p['year'])]
    return g['closed_all'] if 'closed_all' in g else g['ii_both'] + g['si_both'] if 'ii_both' in g else sum(g[k] for k in ('ii_abuse', 'si_abuse', 'ii_harass', 'si_harass'))


rows = []
for p in pairs:
    t = re.sub(r'\s+', ' ', open(path[p['audit_number']], encoding='utf-8', errors='replace').read())
    v = None
    m = BOTH2.search(t)
    if m and num(m.group(1)) is not None and num(m.group(2)) is not None:
        v = num(m.group(1)) + num(m.group(2))
    else:
        for r in TOTAL:
            m = r.search(t)
            if m and num(m.group(1)) is not None:
                v = num(m.group(1))
                break
    if v is None:
        continue
    a = p['audit']
    table = a['ii_abuse'] + a['si_abuse'] + a['ii_harass'] + a['si_harass']
    rows.append((p['state'], v, table, agency_both(p)))
    if show:
        print(p['state'], 'questionnaire', v, 'table', table, 'agency', agency_both(p), '|', m.group(0)[:150])
out = {}
for l, s in [('all', rows)] + [(st, [r for r in rows if r[0] == st]) for st in ('IL', 'GA', 'SC', 'PA')]:
    if not s:
        continue
    ch = [r for r in s if r[1] != r[2]]
    out[l] = dict(reports_quoting_the_questionnaire=len(s), of_fair_pairs=sum(l in ('all', p['state']) for p in pairs), table_equals_questionnaire=len(s) - len(ch), table_differs=len(ch),
                  sum_questionnaire=sum(r[1] for r in s), sum_table=sum(r[2] for r in s), sum_agency=sum(r[3] for r in s),
                  gap_questionnaire_to_agency=sum(abs(r[1] - r[3]) for r in s), gap_table_to_agency=sum(abs(r[2] - r[3]) for r in s),
                  where_they_differ=dict(table_closer_to_agency=sum(abs(r[2] - r[3]) < abs(r[1] - r[3]) for r in ch), questionnaire_closer=sum(abs(r[2] - r[3]) > abs(r[1] - r[3]) for r in ch), equally_far=sum(abs(r[2] - r[3]) == abs(r[1] - r[3]) for r in ch),
                                         gap_questionnaire=sum(abs(r[1] - r[3]) for r in ch), gap_table=sum(abs(r[2] - r[3]) for r in ch)))
    print(l, out[l])


def total(r, key):
    v = [c for x in ((r.get(key) or {}).get('rows') or []) for c in x]
    return sum(v) if v and all(c is not None for c in v) else None


B = collections.Counter()
for r in rec.values():
    t = ((r.get('sa_overview') or {}).get('total') or [None])[0]
    h = ((r.get('sh_overview') or {}).get('total') or [None])[0]
    if t is None:
        continue
    B['reports_with_a_stated_abuse_total'] += 1
    if t == 0:
        B['state_zero_abuse_allegations'] += 1
        B['of_these_list_an_abuse_outcome'] += bool(total(r, 'sa_admin_outcomes'))
        B['of_these_state_zero_harassment_but_list_a_harassment_outcome'] += h == 0 and bool(total(r, 'sh_admin_outcomes'))
print(dict(B))
json.dump(dict(questionnaire=out, zero_but_outcomes=dict(B)), open(args[2], 'w'), indent=1)

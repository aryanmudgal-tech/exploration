#!/usr/bin/env python3
"""Read the by-facility allegation tables that five state agencies publish in their yearly PREA reports.

Usage: python3 -I 01_agency_tables.py DL_DIR OUT_JSON

DL_DIR holds IL/ar_YYYY.txt, GA/ar_YYYY.txt, PA/ar_YYYY.txt, SC/ar_2022.txt and NY/ar_2019_2023.txt (all from
`pdftotext -layout`). The Pennsylvania reports for 2022 and 2023 and the South Carolina reports for 2023 to 2025 are
scans; optical character recognition misread some digits, so their tables were typed from the page images into
PA/ocr_YYYY_ii.txt, PA/ocr_YYYY_si.txt and SC/typed_YYYY_TYPE.txt, and they go through the same arithmetic checks.

Facility names are read from the reports at run time and written only to OUT_JSON, which is kept out of the repository.
Every table is checked against the row totals and column totals printed in the same table; problems are printed.
"""
import json, os, re, sys

dl, out = sys.argv[1], sys.argv[2]
TYPES = ('ii_abuse', 'si_abuse', 'ii_harass', 'si_harass')
data, problems, corrections = {}, [], []


def lines(p):
    return open(p, encoding='utf-8', errors='replace').read().split('\n')


def ints(s):
    return [int(x.replace(',', '')) for x in re.findall(r'(?<![\w.])\d[\d,]*(?![\w.])', s)]


def clean(name):
    return re.sub(r'\s+', ' ', name.replace('*', '')).strip()


# ---------- Illinois: two tables a year, 11 numbers a row (4 outcomes + total, twice, then facility total)
for y in (2022, 2023, 2024, 2025):
    L = lines(os.path.join(dl, 'IL', 'ar_%d.txt' % y))
    rec = {}
    for tag, pat in (('ii', r'TABLE 1-B\)'), ('si', r'TABLE 2-B\)')):
        start = max(i for i, l in enumerate(L) if re.search(pat, l))
        col = [0] * 11
        for l in L[start + 1:]:
            m = re.match(r'^\s*([A-Za-z][A-Za-z .]*?)\s{2,}((?:\d+\s+){10}\d+)\s*$', l)
            if not m:
                continue
            name, v = clean(m.group(1)), [int(x) for x in m.group(2).split()]
            if name == 'TOTAL':
                for k in range(11):
                    if col[k] != v[k]:
                        problems.append('IL %d %s column %d: rows sum to %d, printed total %d' % (y, tag, k + 1, col[k], v[k]))
                rec.setdefault('_printed_total', {}).update({tag + '_abuse': v[4], tag + '_harass': v[9]})
                break
            if sum(v[0:4]) != v[4]:
                problems.append('IL %d %s one row: abuse outcomes sum to %d, printed %d' % (y, tag, sum(v[0:4]), v[4]))
            if sum(v[5:9]) != v[9]:
                problems.append('IL %d %s one row: harassment outcomes sum to %d, printed %d' % (y, tag, sum(v[5:9]), v[9]))
            if v[4] + v[9] != v[10]:
                problems.append('IL %d %s one row: abuse + harassment = %d, printed facility total %d' % (y, tag, v[4] + v[9], v[10]))
            col = [a + b for a, b in zip(col, v)]
            r = rec.setdefault(name, {})
            r[tag + '_abuse'], r[tag + '_harass'] = v[4], v[9]
            # Correction rule: a printed type total is replaced by the sum of its four outcome cells only when it
            # disagrees with those cells AND with the printed facility total, and the replacement repairs both.
            for name2, o, k in (('_abuse', 0, 4), ('_harass', 5, 9)):
                other = v[9] if k == 4 else v[4]
                s4 = sum(v[o:o + 4])
                if s4 != v[k] and v[k] + other != v[10] and s4 + other == v[10]:
                    r[tag + name2] = s4
                    corrections.append('IL %d %s%s one row: printed type total %d replaced by the sum of its outcome cells, %d' % (y, tag, name2, v[k], s4))
            r[tag + '_abuse_outcomes_sum'], r[tag + '_harass_outcomes_sum'] = sum(v[0:4]), sum(v[5:9])
            r[tag + '_abuse_ongoing'], r[tag + '_harass_ongoing'] = v[3], v[8]
    data['IL_%d' % y] = rec

# ---------- Georgia: one table per facility group, 26 numbers a row
for y in (2022, 2023, 2024):
    L = lines(os.path.join(dl, 'GA', 'ar_%d.txt' % y))
    rec = {}
    group, col = None, [0] * 26
    for l in L:
        g = re.search(r'(?i)Allegation Statistics by Facility\s+.\s+(.+?)\s*$', l)
        if g and '....' not in l:
            group, col = g.group(1).strip(), [0] * 26
            continue
        if group is None:
            continue
        m = re.match(r"^\s*(?:(?:Special Mission|Close|Medium|[A-Z][A-Za-z/&. ]{0,40}?)\s{3,})?([A-Za-z][A-Za-z0-9'./&\- ]*?:?)\s{2,}((?:\d+\s+){25}\d+)\s*$", l)
        if not m:
            continue
        name, v = clean(m.group(1)), [int(x) for x in m.group(2).split()]
        if name.lower().startswith('total'):
            for k in range(26):
                if group and not name.startswith('Totals for GDC') and col[k] != v[k]:
                    problems.append('GA %d [%s] column %d: rows sum to %d, printed total %d' % (y, group, k + 1, col[k], v[k]))
            rec.setdefault('_printed_total', {})[name] = v[:5]
            group = None
            continue
        if sum(v[1:5]) != v[0]:
            problems.append('GA %d [%s] one row: four types sum to %d, printed total %d' % (y, group, sum(v[1:5]), v[0]))
        if v[5] + v[10] + v[15] + v[20] + v[25] != v[0]:
            problems.append('GA %d [%s] one row: dispositions sum to %d, printed total %d' % (y, group, v[5] + v[10] + v[15] + v[20] + v[25], v[0]))
        col = [a + b for a, b in zip(col, v)]
        key = name if group.startswith('State') else ('contract: ' if group.startswith('Contract') else 'center: ') + name
        if key in rec:
            problems.append('GA %d [%s]: a facility appears twice' % (y, group))
        rec[key] = dict(group=group, si_harass=v[1], si_abuse=v[2], ii_harass=v[3], ii_abuse=v[4],
                        notprea_si_harass=v[21], notprea_si_abuse=v[22], notprea_ii_harass=v[23], notprea_ii_abuse=v[24],
                        total=v[0])
    data['GA_%d' % y] = rec

# ---------- Pennsylvania: two tables a year, 5 numbers a row; abuse and harassment are combined
for y in (2022, 2023, 2024, 2025):
    rec = {}
    for tag, title in (('ii', 'Inmate-on-Inmate'), ('si', 'Staff-on-Inmate')):
        ocr = os.path.join(dl, 'PA', 'ocr_%d_%s.txt' % (y, tag))
        if os.path.exists(ocr):
            L = lines(ocr)
            start = 0
        else:
            L = lines(os.path.join(dl, 'PA', 'ar_%d.txt' % y))
            start = max(i for i, l in enumerate(L) if re.search(r'Allegations of ' + title + r' .*PA DOC Facilities, %d' % y, l))
        carry, col = '', [0] * 5
        for l in L[start + 1:]:
            m = re.match(r"^\W*([A-Za-z][A-Za-z* ]*?)\W+((?:\d+\W+){4}\d+)\W*$", l)
            if not m:
                # a name too long for its column wraps: its first words stand alone at the left margin
                t = re.match(r'^\s{0,3}([A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+)+)\s*$', l)
                carry = t.group(1).strip() if t else ''
                continue
            name, v = clean((carry + ' ' + m.group(1)).strip()), ints(m.group(2))
            carry = ''
            if name.lower().startswith('total'):
                for k in range(5):
                    if col[k] != v[k]:
                        problems.append('PA %d %s column %d: rows sum to %d, printed total %d' % (y, tag, k + 1, col[k], v[k]))
                rec.setdefault('_printed_total', {})[tag] = v[0]
                break
            if sum(v[1:5]) != v[0]:
                problems.append('PA %d %s one row: outcomes sum to %d, printed total %d' % (y, tag, sum(v[1:5]), v[0]))
            col = [a + b for a, b in zip(col, v)]
            rec.setdefault(name, {})[tag + '_both'] = v[0]
            rec[name][tag + '_ongoing'] = v[4]
    data['PA_%d' % y] = rec

# ---------- New York: closed allegations only, abuse and harassment and both kinds of accused person combined
L = lines(os.path.join(dl, 'NY', 'ar_2019_2023.txt'))
starts = [i for i, l in enumerate(L) if re.search(r'Closed allegations of sexual victimization - facility by resulting', l)]
for y in (2021, 2022, 2023):
    data['NY_%d' % y] = {}
num = r'(?:[\d,]+\.\d|[\d,]+|n/a)'
for l in L[starts[0]:]:
    m = re.match(r"^\s*(?:(?:[abc],? ?)+\s+)?([A-Z][A-Za-z'/\-. ]*?)\s{2,}((?:" + num + r"\s+){26}" + num + r")\s*$", l)
    if not m:
        m = re.match(r"^\s*(?:(?:[abc],? ?)+\s+)?([A-Z][A-Za-z'/\-. ]*?)\s+((?:" + num + r"\s+){26}" + num + r")\s*$", l)
    if not m:
        continue
    name, v = clean(m.group(1)), m.group(2).split()
    for k, y in enumerate((2021, 2022, 2023)):
        seg = v[9 * k:9 * k + 9]
        tot, sub, uns, unf = [int(seg[j].replace(',', '')) for j in (1, 3, 5, 7)]
        if sub + uns + unf != tot:
            problems.append('NY %d one row: outcomes sum to %d, printed total %d' % (y, sub + uns + unf, tot))
        if re.match(r'(?i)(state)?\s*total', name):
            data['NY_%d' % y]['_printed_total'] = tot
        else:
            data['NY_%d' % y][name] = {'closed_all': tot}
for y in (2021, 2022, 2023):
    d = data['NY_%d' % y]
    s = sum(r['closed_all'] for n, r in d.items() if not n.startswith('_'))
    if d.get('_printed_total') != s:
        problems.append('NY %d: rows sum to %d, printed total %s' % (y, s, d.get('_printed_total')))

# ---------- South Carolina: four tables a year (one per allegation type), 5 numbers a row; all outcomes including pending
SC = (('ii_abuse', r'INMATE-ON-INMATE SEXUAL ABUSE'), ('ii_harass', r'INMATE-ON-INMATE SEXUAL HARASSMENT'), ('si_abuse', r'STAFF ON INMATE SEXUAL MISCONDUCT'), ('si_harass', r'STAFF ON INMATE SEXUAL HARASSMENT'))
for y in (2022, 2023, 2024, 2025):
    rec = {}
    for tag, title in SC:
        typed = os.path.join(dl, 'SC', 'typed_%d_%s.txt' % (y, tag))   # typed from the page images: the reports are scans
        if os.path.exists(typed):
            L, start = lines(typed), 0
        else:
            L = lines(os.path.join(dl, 'SC', 'ar_%d.txt' % y))
            start = [i for i, l in enumerate(L) if re.search(r'%d ALLEGATIONS OF %s' % (y, title), l)][0]
        col = [0] * 5
        for l in L[start + 1:]:
            m = re.match(r'^\s*([A-Za-z][A-Za-z\-. ]*?)\s+((?:[\d,]+\s+){4,5}\d+)\s*$', l)
            if not m:
                continue
            name, v = re.sub(r' CI$', '', clean(m.group(1))), ints(m.group(2))[-5:]   # the first of six numbers is the population
            if name == 'Totals':
                if col != v:
                    problems.append('SC %d %s: rows sum to %s, printed totals %s' % (y, tag, col, v))
                rec.setdefault('_printed_total', {})[tag] = v[4]
                break
            if sum(v[:4]) != v[4]:
                problems.append('SC %d %s one row: outcomes sum to %d, printed total %d' % (y, tag, sum(v[:4]), v[4]))
            col = [a + b for a, b in zip(col, v)]
            rec.setdefault(name, {})[tag] = v[4]
            rec[name][tag + '_ongoing'] = v[3]
    data['SC_%d' % y] = rec

json.dump(data, open(out, 'w'), indent=1, sort_keys=True)
for k in sorted(data):
    print(k, 'facilities', len([n for n in data[k] if not n.startswith('_')]), 'printed totals', data[k].get('_printed_total'))
print('PROBLEMS', len(problems))
for p in problems:
    print('  ', p)
print('CORRECTIONS', len(corrections))
for p in corrections:
    print('  ', p)

#!/usr/bin/env python3
"""How much does one agency's own count for the same facility and year move between two of its own yearly reports?

Usage: python3 -I 06_agency_revisions.py EARLIER_TXT LATER_TXT OUT_JSON
Works on New York's reports for 2018-2022 (data as of 24 June 2024) and 2019-2023 (data as of 1 October 2025),
which both give closed allegations by facility for 2021 and 2022. Prints and writes counts only, no names.
"""
import json, re, sys

num = r'(?:[\d,]+\.\d|[\d,]+|n/a)'


def read(path, years):
    L = open(path, encoding='utf-8', errors='replace').read().split('\n')
    start = [i for i, l in enumerate(L) if re.search(r'(?i)allegations of sexual victimization - facility by resulting', l)][0]
    out = {}
    for l in L[start:]:
        m = re.match(r"^\s*(?:(?:[abc],? ?)+\s+)?([A-Z][A-Za-z'/\-. ]*?)\s+((?:" + num + r"\s+){26}" + num + r")\s*$", l)
        if m:
            v, n = m.group(2).split(), re.sub(r'\s+', ' ', m.group(1)).strip()
            for k, y in enumerate(years):
                if v[9 * k + 1] != 'n/a':   # facility closed that year
                    out[(n, y)] = int(v[9 * k + 1].replace(',', ''))
    return out


a, b = read(sys.argv[1], (2020, 2021, 2022)), read(sys.argv[2], (2021, 2022, 2023))
res = {}
for y in (2021, 2022):
    k = [n for (n, yy) in a if yy == y and (n, y) in b and n != 'Total']
    d = [(a[(n, y)], b[(n, y)]) for n in k if a[(n, y)] or b[(n, y)]]
    pct = [abs(p - q) / p for p, q in d if p]
    res[y] = dict(facilities_with_any=len(d), printed_total_earlier=a.get(('Total', y)), printed_total_later=b.get(('Total', y)), sum_earlier=sum(p for p, q in d), sum_later=sum(q for p, q in d),
                  unchanged=sum(p == q for p, q in d), revised_up=sum(q > p for p, q in d), revised_down=sum(q < p for p, q in d), sum_abs_change=sum(abs(p - q) for p, q in d),
                  mean_abs_change=round(sum(abs(p - q) for p, q in d) / len(d), 2), largest_change=max(abs(p - q) for p, q in d),
                  within_10pct=sum(p == q or (p and abs(p - q) / p <= 0.10) for p, q in d), within_25pct=sum(p == q or (p and abs(p - q) / p <= 0.25) for p, q in d), over_half=sum((p == 0 and q > 0) or (p > 0 and abs(p - q) / p > 0.5) for p, q in d))
    print(y, res[y])
json.dump(res, open(sys.argv[3], 'w'), indent=1)

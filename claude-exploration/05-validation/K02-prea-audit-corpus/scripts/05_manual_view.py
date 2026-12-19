#!/usr/bin/env python3
"""Print the raw text regions a human needs to read to check the parser for one report.
Usage: python3 -I 05_manual_view.py TXT_FILE
Uses plain keyword search with context (independent of the parser's patterns)."""
import sys, re
L = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
def show(key, before=0, after=3, maxhits=1, width=118, squeeze=True):
    hits = 0
    for i, l in enumerate(L):
        if key.lower() in l.lower():
            seg = L[max(0, i - before): i + after + 1]
            if squeeze: seg = [s for s in seg if s.strip()]
            print('   | ' + '\n   | '.join(s[:width] for s in seg)); hits += 1
            if hits >= maxhits: break
    if not hits: print('   | [not found: %s]' % key)
for k, a in [('Interim', 1), ('Date Final', 0), ('Date of Final', 0), ('Start date of the onsite', 0), ('End date of the onsite', 0)]:
    show(k, 0, a)
print(' -- summary');
for i, l in enumerate(L):
    if re.search(r'Number of standards (exceeded|met|not met)', l, re.I):
        nxt = [s.strip() for s in L[i:i + 4] if s.strip()]
        print('   | ' + ' / '.join(nxt[:2])[:118])
print(' -- determinations: ', {k: sum(1 for l in L if 'Overall Determination: ' + k in l) for k in ['Exceeds', 'Meets', 'Does Not', 'Audited at']})
print(' -- population / interviews')
for k in ['Designated facility capacity', 'Average daily population for the past', 'Enter the total number of inmates/', 'total number of RANDOM', 'total number of TARGETED', 'number of staff in a', 'ABUSE investigation files reviewed', 'ABUSE investigation files']:
    show(k, 0, 2, 2 if 'RANDOM' in k else 1)
print(' -- tables (every line with 4+ numeric/X cells between the allegation heading and file review)')
on = False
for l in L:
    if 'Total number of SEXUAL ABUSE allegations' in l: on = True
    if on and re.search(r'Investigation Files\s+Selected', l): break
    if on and (re.search(r'^\s*\d{1,3}\.\s', l) or re.search(r'((\s+(\d[\d,]*|[xX]|N/A)){4,})\s*$', l)): print('   | ' + l[:118])

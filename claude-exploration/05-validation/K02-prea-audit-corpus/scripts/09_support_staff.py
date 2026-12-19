#!/usr/bin/env python3
"""Share of OAS reports where the lead auditor reports help from other certified auditors or
non-certified support staff (yes/no items carry hidden 'Selected:'/'Unelected:' labels in the text layer).
Usage: python3 -I 09_support_staff.py TXT_DIR OUT_JSON"""
import re, glob, json, collections, sys, os
c = collections.Counter(); n = 0
for f in glob.glob(os.path.join(sys.argv[1], '*.txt')):
    t = open(f, encoding='utf-8', errors='replace').read()
    if 'PREA Facility Audit Report:' not in t[:3000]: continue
    n += 1
    for m in re.finditer(r'Did you receive assistance from any', t):
        blk = t[m.start(): m.start() + 700]
        key = 'non_certified_support' if re.search(r'NON-\s*CERTIFIED', blk[:330]) else 'certified_auditor_support'
        y = re.search(r'(Selected|Unelected):\s*\n?\s*Yes', blk)
        c[(key, {'Selected': 'yes', 'Unelected': 'no'}.get(y.group(1)) if y else 'not_found')] += 1
out = {'oas_reports': n, **{'%s|%s' % k: v for k, v in sorted(c.items())}}
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(out)

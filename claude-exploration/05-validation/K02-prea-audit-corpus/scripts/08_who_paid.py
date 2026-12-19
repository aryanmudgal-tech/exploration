#!/usr/bin/env python3
"""Experimental: read the selected option of 'Who paid you to conduct this audit?'.
The selected radio button is a drawing, not text. In `pdftohtml -xml` output the option text that
follows a selected button starts about 2 px further right than the text after unselected buttons.
Usage: python3 -I 08_who_paid.py PDF_ROOT TXT_DIR CSV_DIR OUT_JSON   (aggregate output only)"""
import sys, os, re, glob, json, subprocess, tempfile, collections, csv
pdfroot, txtdir, csvdir, outp = sys.argv[1:5]
D = {}
for f in glob.glob(os.path.join(csvdir, '*.csv')):
    if os.path.getsize(f) == 0: continue
    for row in csv.DictReader(open(f, newline='', encoding='utf-8-sig')): D[row['Audit Number']] = row
OPTS = [('facility_or_parent_agency', 'The audited facility or its parent agency'), ('government_employer_or_consortium', 'My state/territory or county government'), ('third_party_entity', 'A third-party auditing entity'), ('other', 'Other')]
res = {}; tmp = tempfile.mkdtemp()
for txt in sorted(glob.glob(os.path.join(txtdir, '*.txt'))):
    stratum, audit = os.path.basename(txt)[:-4].split('__')
    t = open(txt, encoding='utf-8', errors='replace').read()
    i = t.find('Who paid you to conduct this audit')
    if i < 0 or 'PREA Facility Audit Report:' not in t[:3000]: res[audit] = 'not_oas_or_missing'; continue
    page = t[:i].count('\f') + 1
    pdf = glob.glob(os.path.join(pdfroot, stratum, audit + '*.pdf'))[0]
    base = os.path.join(tmp, audit)
    subprocess.run(['pdftohtml', '-xml', '-i', '-q', '-f', str(page), '-l', str(page + 1), pdf, base], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try: x = open(base + '.xml', encoding='utf-8', errors='replace').read()
    except OSError: res[audit] = 'xml_failed'; continue
    j = x.find('Who paid you'); seg = x[j:]
    k = seg.find('Auditor Overall Determination'); seg = seg[:k] if k > 0 else seg[:6000]
    lefts = {}
    for key, label in OPTS:
        m = re.search(r'<text top="(\d+)" left="(\d+)"[^>]*>\s*(?:<b>)?\s*' + re.escape(label), seg)
        if m: lefts[key] = int(m.group(2))
    if len(lefts) < 4: res[audit] = 'options_not_found'; continue
    lo = min(lefts.values()); sel = [k for k, v in lefts.items() if v >= lo + 2]
    res[audit] = sel[0] if len(sel) == 1 else ('ambiguous_%d' % len(sel))
    os.remove(base + '.xml')
c = collections.Counter(res.values())
cross = collections.Counter((v, 'contractor_listed' if D.get(a, {}).get('Third-Party Contractor', '').strip() else 'no_contractor_listed') for a, v in res.items())
json.dump({'who_paid_heuristic': dict(c), 'by_directory_third_party_field': {'%s|%s' % k: v for k, v in sorted(cross.items())}}, open(outp, 'w'), indent=1)
json.dump(res, open(os.path.join(os.path.dirname(os.path.dirname(txtdir + '/')), 'who_paid_per_audit.json'), 'w'))
print(json.dumps({'who_paid_heuristic': dict(c), 'by_directory_third_party_field': {'%s|%s' % k: v for k, v in sorted(cross.items())}}, indent=1))

#!/usr/bin/env python3
"""Convert exported audit-report PDFs to layout text. Usage: python3 -I 00_convert.py PDF_DIR TXT_DIR STRATUM"""
import os, re, subprocess, sys
src, dst, stratum = sys.argv[1:4]
os.makedirs(dst, exist_ok=True)
n = 0
for f in sorted(os.listdir(src)):
    m = re.match(r'(A\d+)', f)
    if not m or not f.lower().endswith('.pdf'):
        print('skipped', f); continue
    out = os.path.join(dst, '%s__%s.txt' % (stratum, m.group(1)))
    subprocess.run(['pdftotext', '-layout', os.path.join(src, f), out], check=True)
    n += 1
print(stratum, 'converted', n)

#!/usr/bin/env python3 -I
"""Builds the federal calibration list for the blind-spot test (one URL per registered .gov base domain).

For every live site in GSA Site Scanning whose RENDERED scan recorded a strong chat-vendor signature
or a self-hosted/generic chat host, keep the shortest final URL per base domain. The list itself names
federal sites and is written to <dl_dir> only (not to the repository).
Usage: python3 -I 06_build_fed_calib_list.py <dl_dir>
Then:  python3 -I 03_pilot_fetch.py fetch <dl_dir>/fed_calib_list_gov.csv <dl_dir>/html_fed <dl_dir>/fed_calib_results.csv
       python3 -I 05_federal_blindspot.py <dl_dir>/fed_calib_list_gov.csv <dl_dir>/fed_calib_results.csv <dl_dir>/html_fed <out_dir>/federal_blindspot.json
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
dl = sys.argv[1]
csv.field_size_limit(10**9)
V = json.load(open(os.path.join(HERE, 'vendors.json')))
VEND = [(v['name'], re.compile('|'.join(v['pat']), re.I)) for v in V['vendors'] if v['strength'] == 'strong']
GEN = re.compile(r'(^|[.\-/])chat(bot|widget)?[.\-]|chatbot|chatwidget|libanswers\.com|jochat\.ai', re.I)
best = {}
for r in csv.DictReader(open(os.path.join(dl, 'site-scanning-latest.csv'), encoding='utf-8-sig')):
    if r['live'] != 'true' or not r['url']:
        continue
    try:
        ds = json.loads(r['third_party_service_domains'] or '[]')
        us = json.loads(r['third_party_service_urls'] or '[]')
    except Exception:
        continue
    blob = '\n'.join(ds) + '\n' + '\n'.join(us)
    exp = [n for n, rx in VEND if rx.search(blob)]
    gh = sorted({d for d in ds if GEN.search(d)})
    if not exp and not gh:
        continue
    b = r['base_domain'].lower()
    u = r['url'] if r['url'].startswith('http') else 'https://' + r['url']
    cand = (len(u), u, exp, gh)
    if b not in best or cand < best[b]:
        best[b] = cand
rows = [(b, u, '|'.join(e), '|'.join(g)) for b, (_, u, e, g) in sorted(best.items())
        if b.endswith('.gov') and '?' not in u]          # .gov only; skip login-redirect URLs carrying session parameters
with open(os.path.join(dl, 'fed_calib_list_gov.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['key', 'url_candidates', 'expected_vendors', 'expected_generic_hosts'])
    w.writerows(rows)
print('calibration sites:', len(rows))

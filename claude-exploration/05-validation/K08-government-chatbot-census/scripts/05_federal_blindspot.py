#!/usr/bin/env python3 -I
"""Blind-spot calibration: GSA Site Scanning loads each federal site in a headless browser and
records every third-party request. For the federal sites where that rendered scan saw a chat
vendor (or a self-hosted chat host), fetch the same URL once WITHOUT rendering and ask whether the
same signature is visible in the static HTML.

Step 1 (list building) is done inline in the README instructions; this script scores the result.
Usage: python3 -I 05_federal_blindspot.py <fed_calib_list.csv> <fed_calib_results.csv> <html_dir> <out_json>
"""
import csv, json, math, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
lst, resf, html_dir, outj = sys.argv[1:5]
V = json.load(open(os.path.join(HERE, 'vendors.json')))
VEND = {v['name']: re.compile('|'.join(v['pat']), re.I) for v in V['vendors']}
TM = re.compile('|'.join(p for t in V['tag_managers'] for p in t['pat']), re.I)


def wilson(k, n, z=1.96):
    if not n:
        return (None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / d, 3), round((c + h) / d, 3))


exp = {r['key']: r for r in csv.DictReader(open(lst))}
res = list(csv.DictReader(open(resf)))
out = {'candidate_federal_base_domains': len(exp), 'fetch_outcomes': dict(collections.Counter(r['outcome'] for r in res))}
seen = miss = 0
miss_tm = 0
by_kind = collections.Counter()
for r in res:
    if r['outcome'] != 'ok_html':
        continue
    html = open(os.path.join(html_dir, r['html_file']), 'rb').read().decode('utf-8', 'replace').replace('\\/', '/')
    e = exp[r['key']]
    pats = [VEND[n] for n in e['expected_vendors'].split('|') if n]
    hosts = [h for h in e['expected_generic_hosts'].split('|') if h]
    found = any(p.search(html) for p in pats) or any(h.lower() in html.lower() for h in hosts)
    kind = 'vendor_signature' if pats else 'self_hosted_or_generic_chat_host'
    if found:
        seen += 1; by_kind[kind + '_visible'] += 1
    else:
        miss += 1; by_kind[kind + '_invisible'] += 1
        if TM.search(html):
            miss_tm += 1
n = seen + miss
out.update({
    'pages_fetched_as_html': n,
    'signature_visible_in_static_html': seen,
    'signature_invisible_in_static_html': miss,
    'static_recall_vs_rendered_scan': round(seen / n, 3) if n else None,
    'static_recall_wilson95': wilson(seen, n),
    'implied_multiplier_static_to_rendered': round(n / seen, 2) if seen else None,
    'implied_multiplier_range_from_ci': [round(1 / wilson(seen, n)[1], 2), round(1 / wilson(seen, n)[0], 2)] if seen else None,
    'invisible_cases_with_tag_manager_in_html': miss_tm,
    'breakdown': dict(by_kind),
    'caveat': 'Federal sites only, n is small, selection is on sites where the RENDERED scan found a widget; it bounds recall of a plain fetch, it says nothing about widgets that GSA itself misses (click-to-load, geo/time gated, consent gated).',
})
json.dump(out, open(outj, 'w'), indent=1)
print(json.dumps(out, indent=1))

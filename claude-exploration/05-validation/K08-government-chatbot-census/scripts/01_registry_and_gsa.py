#!/usr/bin/env python3 -I
"""Replicates the registry and GSA Site Scanning numbers.

Usage: python3 -I 01_registry_and_gsa.py <dl_dir> <out_dir>
Inputs (downloaded separately, not stored in the repo):
  <dl_dir>/current-full.csv           https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv
  <dl_dir>/site-scanning-latest.csv   https://api.gsa.gov/technology/site-scanning/data/site-scanning-latest.csv
Outputs: <out_dir>/registry_counts.json, gsa_summary.json, gsa_vendor_counts.csv,
         <dl_dir>/gsa_chat_hits.csv (row-level working file, kept out of the repo)
"""
import csv, json, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
dl, out = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
V = json.load(open(os.path.join(HERE, 'vendors.json')))
VEND = [(v['name'], v['cls'], v['strength'], re.compile('|'.join(v['pat']), re.I)) for v in V['vendors']]

# ---- CISA registry
reg = list(csv.DictReader(open(os.path.join(dl, 'current-full.csv'), encoding='utf-8-sig')))
types = collections.Counter(r['Domain type'] for r in reg)
json.dump({'rows': len(reg), 'distinct_domains': len({r['Domain name'].lower() for r in reg}),
           'by_domain_type': dict(types.most_common()),
           'state_county_city': types['City'] + types['County'] + types['State or territory'],
           'federal_all_branches': sum(n for t, n in types.items() if t.startswith('Federal'))},
          open(os.path.join(out, 'registry_counts.json'), 'w'), indent=1)
fed_reg = {r['Domain name'].lower() for r in reg if r['Domain type'].startswith('Federal')}

# ---- GSA Site Scanning
rows = list(csv.DictReader(open(os.path.join(dl, 'site-scanning-latest.csv'), encoding='utf-8-sig')))


def parse_list(s):
    s = (s or '').strip()
    if not s:
        return []
    try:
        v = json.loads(s)
        return v if isinstance(v, list) else [str(v)]
    except Exception:
        return [x for x in re.split(r'[,\s"\[\]]+', s) if x]


hits = []
vend_sites = collections.defaultdict(set)      # vendor -> set(final url)
vend_bases = collections.defaultdict(set)      # vendor -> set(base_domain)
vend_agencies = collections.defaultdict(set)
for r in rows:
    doms = parse_list(r['third_party_service_domains'])
    urls = parse_list(r['third_party_service_urls'])
    if not doms and not urls:
        continue
    own = (r['base_domain'] or r['initial_base_domain']).lower()
    blob_d = '\n'.join(doms)
    blob_u = '\n'.join(urls)
    for name, cls, strength, rx in VEND:
        md = rx.search(blob_d)
        mu = rx.search(blob_u)
        if md or mu:
            hits.append({'initial_base_domain': r['initial_base_domain'], 'base_domain': r['base_domain'],
                         'url': r['url'], 'agency': r['agency'], 'bureau': r['bureau'], 'branch': r['branch'],
                         'vendor': name, 'cls': cls, 'strength': strength,
                         'match_in': 'domain' if md else 'url_only',
                         'evidence': (md or mu).group(0)[:80]})
            vend_sites[name].add(r['url'] or r['initial_url'])
            vend_bases[name].add(own)
            vend_agencies[name].add(r['agency'])

with open(os.path.join(dl, 'gsa_chat_hits.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(hits[0].keys()))
    w.writeheader(); w.writerows(hits)


def agg(sel):
    hs = [h for h in hits if sel(h)]
    return {'scanned_rows_with_match': len({h['url'] or h['initial_base_domain'] for h in hs}),
            'distinct_final_base_domains': len({(h['base_domain'] or h['initial_base_domain']).lower() for h in hs}),
            'distinct_initial_base_domains': len({h['initial_base_domain'].lower() for h in hs}),
            'distinct_agencies': len({h['agency'] for h in hs})}


completed = [r for r in rows if r['primary_scan_status'] == 'completed']
live = [r for r in rows if r['live'] == 'true']
summary = {
    'rows': len(rows),
    'scan_dates': dict(collections.Counter(r['scan_date'][:10] for r in rows)),
    'primary_scan_completed': len(completed),
    'live_true': len(live),
    'rows_with_nonempty_third_party_service_domains': sum(1 for r in rows if parse_list(r['third_party_service_domains'])),
    'distinct_final_base_domains_all': len({r['base_domain'].lower() for r in rows if r['base_domain']}),
    'distinct_final_base_domains_live': len({r['base_domain'].lower() for r in live if r['base_domain']}),
    'distinct_initial_base_domains_all': len({r['initial_base_domain'].lower() for r in rows}),
    'distinct_agencies_all': len({r['agency'] for r in rows}),
    'n_vendor_signatures': len(VEND),
    'any_signature': agg(lambda h: True),
    'strong_signature_only': agg(lambda h: h['strength'] == 'strong'),
    'strong_and_matched_in_domain_field': agg(lambda h: h['strength'] == 'strong' and h['match_in'] == 'domain'),
    'ai_bot_class_only': agg(lambda h: h['cls'] == 'ai_bot'),
    'weak_signature_only_rows': agg(lambda h: h['strength'] == 'weak'),
}
# final base domains outside the federal registry (redirect targets such as .mil/.com/.org)
fb = {(h['base_domain'] or h['initial_base_domain']).lower() for h in hits if h['strength'] == 'strong'}
summary['strong_final_base_domains_ending_gov'] = sum(1 for d in fb if d.endswith('.gov'))
summary['strong_final_base_domains_in_cisa_federal_registry'] = sum(1 for d in fb if d in fed_reg)
json.dump(summary, open(os.path.join(out, 'gsa_summary.json'), 'w'), indent=1)

with open(os.path.join(out, 'gsa_vendor_counts.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['vendor', 'class', 'signature_strength', 'scanned_urls', 'distinct_base_domains', 'distinct_agencies'])
    for name, cls, strength, _ in VEND:
        if vend_sites[name]:
            w.writerow([name, cls, strength, len(vend_sites[name]), len(vend_bases[name]), len(vend_agencies[name])])
print(json.dumps(summary, indent=1))

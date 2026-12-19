#!/usr/bin/env python3 -I
"""Stress-test aggregates: definition sensitivity of the federal count, apex-vs-subdomain placement,
agency-level inventory co-occurrence, registry unit-of-analysis, extrapolation and crawl-size estimates.

Usage: python3 -I 07_stress_tests.py <dl_dir> <out_dir>
Needs outputs of 01 (gsa_chat_hits.csv in dl_dir), 03/04 (pilot_results.csv in dl_dir, pilot_summary.json in out_dir).
"""
import csv, json, math, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
dl, outd = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
V = json.load(open(os.path.join(HERE, 'vendors.json')))
strong = re.compile('|'.join(p for v in V['vendors'] if v['strength'] == 'strong' for p in v['pat']), re.I)
weak = re.compile('|'.join(p for v in V['vendors'] if v['strength'] == 'weak' for p in v['pat']), re.I)
gen = re.compile(r'(^|[.\-/])chat(bot|widget)?[.\-]|chatbot|chatwidget|libanswers\.com|jochat\.ai|chat\.satis\.fi|winstonchat', re.I)
out = {}

# 1. federal count under four definitions
S, Wk, G, A = set(), set(), set(), {}
live = gtm = 0
for r in csv.DictReader(open(os.path.join(dl, 'site-scanning-latest.csv'), encoding='utf-8-sig')):
    if r['live'] == 'true':
        live += 1
        gtm += 'googletagmanager.com/gtm.js' in r['third_party_service_urls']
    try:
        ds = json.loads(r['third_party_service_domains'] or '[]'); us = json.loads(r['third_party_service_urls'] or '[]')
    except Exception:
        continue
    b = (r['base_domain'] or r['initial_base_domain']).lower()
    blob = '\n'.join(ds) + '\n' + '\n'.join(us)
    if strong.search(blob): S.add(b); A[b] = r['agency']
    if weak.search(blob): Wk.add(b); A[b] = r['agency']
    if any(gen.search(d) for d in ds): G.add(b); A[b] = r['agency']


def cnt(s):
    return {'base_domains': len(s), 'agencies': len({A[b] for b in s})}


out['federal_count_by_definition'] = {
    'strict_strong_vendor_signature': cnt(S), 'plus_weak_vendor_signature': cnt(S | Wk),
    'strong_plus_self_hosted_or_generic_chat_hostnames': cnt(S | G), 'all_three': cnt(S | Wk | G)}
out['federal_live_sites'] = live
out['federal_live_sites_loading_gtm_container_in_rendered_scan'] = gtm

# 2. where on the domain the federal hits sit
h = [x for x in csv.DictReader(open(os.path.join(dl, 'gsa_chat_hits.csv'))) if x['strength'] == 'strong']
by, ag, cls = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
for x in h:
    b = (x['base_domain'] or x['initial_base_domain']).lower()
    host = re.sub(r'^https?://', '', x['url']).split('/')[0].lower()
    by[b].add('apex' if host in (b, 'www.' + b) else 'sub')
    ag[x['agency']].add(b); cls[x['cls']].add(b)
out['federal_strong_hit_base_domains'] = len(by)
out['federal_hit_on_apex_or_www_home_page'] = sum(1 for v in by.values() if 'apex' in v)
out['federal_hit_only_on_a_subdomain_site'] = sum(1 for v in by.values() if v == {'sub'})
out['federal_strong_hit_base_domains_by_vendor_class'] = {k: len(v) for k, v in cls.items()}

# 3. agency-level co-occurrence with the OMB inventory
omb = list(csv.DictReader(open(os.path.join(dl, 'omb_individual.csv'), encoding='utf-8-sig', newline='')))
rx = re.compile(r'chat[\s-]?bots?\b|virtual\s+(assistant|agent)s?\b|conversational', re.I)
chat_rows = collections.Counter(r['agency_name'] for r in omb if rx.search(' '.join(v or '' for v in r.values())))
allnames = {r['agency_name'] for r in omb}
norm = lambda s: re.sub(r'[^a-z]', '', s.lower().replace('u.s.', '').replace('the ', ''))
present = with_row = 0
for a in ag:
    m = [n for n in allnames if norm(n) == norm(a)]
    present += bool(m); with_row += bool(m and chat_rows.get(m[0]))
out['inventory_crosscheck'] = {
    'agencies_with_strong_vendor_hit_in_gsa_scan': len(ag), 'of_which_present_in_omb_2025_inventory': present,
    'of_which_with_at_least_one_chatbot_related_row': with_row, 'omb_inventory_agencies': len(allnames),
    'note': 'Agency-level co-occurrence only: the inventory has no website/URL field (only pia_url, code_url, link_to_data), so an observed widget cannot be matched mechanically to an inventory row.'}

# 4. registry unit of analysis
reg = list(csv.DictReader(open(os.path.join(dl, 'current-full.csv'), encoding='utf-8-sig')))
for t in ['State or territory', 'City', 'County']:
    rr = [r for r in reg if r['Domain type'] == t]
    orgs = collections.Counter((r['Organization name'].strip().lower(), r['State']) for r in rr)
    out['registry_' + t.replace(' ', '_')] = {'domains': len(rr), 'distinct_organization_name_x_state': len(orgs),
                                             'orgs_with_2plus_domains': sum(1 for v in orgs.values() if v > 1),
                                             'max_domains_one_org': max(orgs.values())}
out['registry_state_domains_distinct_state_codes'] = len({r['State'] for r in reg if r['Domain type'] == 'State or territory'})

# 5. extrapolation of the pilot (static lower bound) to the 14,374-domain frame
ps = json.load(open(os.path.join(outd, 'pilot_summary.json')))
N = sum(1 for r in reg if r['Domain type'] in ('City', 'County', 'State or territory'))


def wil(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); hh = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - hh) / d, (c + hh) / d


def ex(k, n=300):
    lo, hi = wil(k, n)
    return {'k_of_300_sampled_domains': k, 'point': round(N * k / n), 'low': round(N * lo), 'high': round(N * hi)}


out['extrapolation_frame_domains'] = N
out['extrapolation_static_lower_bound'] = {
    'web_chat_strong_signature': ex(ps['T2_web_chat_only_excl_sms_prompt']['k']),
    'ai_bot_class_vendor': ex(ps['T2_ai_bot_class_vendor']['k']),
    'sms_text_prompt_widget': ex(ps['sms_text_prompt_widget']['k']),
    'home_page_html_obtained': ex(ps['home_page_html_obtained'])}

# 6. crawl size
res = list(csv.DictReader(open(os.path.join(dl, 'pilot_results.csv'))))
tot = sum(int(r['bytes'] or 0) for r in res)
secs = sorted(float(r['secs']) for r in res)
out['pilot_crawl'] = {'domains': len(res), 'megabytes_html': round(tot / 1e6, 1), 'median_secs_per_domain': secs[len(secs) // 2],
                      'max_secs_per_domain': secs[-1],
                      'full_registry_static_estimate': {'domains': len(reg), 'gigabytes': round(tot / len(res) * len(reg) / 1e9, 2)}}
json.dump(out, open(os.path.join(outd, 'stress_tests.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))

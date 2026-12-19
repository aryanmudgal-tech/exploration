#!/usr/bin/env python3 -I
"""Static-HTML chat-widget detection on fetched home pages. Aggregates only.

Usage: python3 -I 04_detect.py <list.csv> <results.csv> <html_dir> <out_json> [<row_level_csv kept outside repo>]
"""
import csv, json, math, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
lst, resf, html_dir, outj = sys.argv[1:5]
rowcsv = sys.argv[5] if len(sys.argv) > 5 else None
V = json.load(open(os.path.join(HERE, 'vendors.json')))
VEND = [(v['name'], v['cls'], v['strength'], re.compile('|'.join(v['pat']), re.I), v.get('discovered_in_pilot', False)) for v in V['vendors']]
EMBED_TAG = re.compile(r'<(?:script|iframe|link|embed|object)\b[^>]*>', re.I)
INLINE_SCRIPT = re.compile(r'<script\b[^>]*>(.*?)</script>', re.I | re.S)
CUSTOM_EL = re.compile(r'<(?:df-messenger|chat-widget|[a-z]+-chat(?:bot)?)\b[^>]*>', re.I)
TM = [(t['name'], re.compile('|'.join(t['pat']), re.I)) for t in V['tag_managers']]
GEN = re.compile('|'.join(V['generic_chat_markers']), re.I)
SCRIPT_SRC = re.compile(r'<script[^>]+src\s*=\s*["\']?([^"\'\s>]+)', re.I)
AI_WORDS = re.compile(r'\b(artificial intelligence|AI[- ]powered|AI (assistant|chat ?bot|agent)|virtual (assistant|agent)|chat ?bot|generative)\b', re.I)
HUMAN_WORDS = re.compile(r'\b(live (agent|chat|person|representative)|speak (to|with) (a|an) (agent|person|representative)|chat with (a|an|our) (agent|representative|staff|team|librarian))', re.I)


def wilson(k, n, z=1.96):
    if n == 0:
        return (None, None)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / d, 4), round((c + h) / d, 4))


meta = {r['key']: r for r in csv.DictReader(open(lst))}
res = list(csv.DictReader(open(resf)))
outcomes = collections.Counter(r['outcome'] for r in res)
ok = [r for r in res if r['outcome'] == 'ok_html']
rows = []
for r in ok:
    html = open(os.path.join(html_dir, r['html_file']), 'rb').read().decode('utf-8', 'replace')
    # strip visible-text hyperlinks to vendor marketing sites? keep simple: match anywhere, then record where
    srcs = SCRIPT_SRC.findall(html)
    # "embed blob": only places where code actually executes or frames load -- script/iframe/link
    # attributes, inline <script> bodies and custom chat elements. Visible text and ordinary <a href>
    # links (e.g. a news item about a vendor) are NOT counted.
    embed = '\n'.join(EMBED_TAG.findall(html)) + '\n' + '\n'.join(INLINE_SCRIPT.findall(html)) \
            + '\n' + '\n'.join(CUSTOM_EL.findall(html))
    embed = embed.replace('\\/', '/')          # JSON-escaped slashes inside inline config
    found = []
    for name, cls, strength, rx, disc in VEND:
        if rx.search(embed):
            found.append((name, cls, strength, True, disc))
        elif rx.search(html):
            found.append((name, cls, strength, False, disc))
    plat = []
    for pm in V.get('platform_config_markers', []):
        if re.search(pm['pat'], html, re.I):
            state = 'unknown'
            if pm.get('enabled_pat'):
                state = 'enabled' if re.search(pm['enabled_pat'], html, re.I) else 'disabled'
            plat.append(state)
    tms = [n for n, rx in TM if rx.search(html)]
    gen = sorted({m.group(0).lower() for m in GEN.finditer(html)})
    vis = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', html, flags=re.S | re.I)
    final_host = re.sub(r'^https?://([^/]+).*', r'\1', r['final_url']).lower()
    rows.append({'key': r['key'], 'domain_type': meta[r['key']].get('domain_type', ''), 'bytes': int(r['bytes']),
                 'final_host_on_sampled_domain': final_host.endswith(r['key']),
                 'vendors_strong': '|'.join(n for n, c, s, i, d in found if s == 'strong' and i),
                 'vendors_strong_apriori': '|'.join(n for n, c, s, i, d in found if s == 'strong' and i and not d),
                 'vendors_weak': '|'.join(n for n, c, s, i, d in found if s == 'weak' and i),
                 'vendor_text_only': '|'.join(n for n, c, s, i, d in found if not i),
                 'classes': '|'.join(sorted({c for n, c, s, i, d in found if s == 'strong' and i})),
                 'platform_config': '|'.join(plat),
                 'tag_managers': '|'.join(tms), 'generic_markers': '|'.join(gen),
                 'n_script_src': len(srcs), 'visible_text_chars': len(re.sub(r'\s+', ' ', vis)),
                 'ai_words_in_visible_text': bool(AI_WORDS.search(vis)),
                 'human_chat_words_in_visible_text': bool(HUMAN_WORDS.search(vis))})

n = len(rows)
strong = [x for x in rows if x['vendors_strong']]
weak_only = [x for x in rows if x['vendors_weak'] and not x['vendors_strong']]
any_sig = [x for x in rows if x['vendors_strong'] or x['vendors_weak']]
tm = [x for x in rows if x['tag_managers']]
tm_no_vendor = [x for x in rows if x['tag_managers'] and not (x['vendors_strong'] or x['vendors_weak'])]
gen_no_vendor = [x for x in rows if x['generic_markers'] and not (x['vendors_strong'] or x['vendors_weak'])]
shell = [x for x in rows if x['visible_text_chars'] < 400]


def frac(k, d):
    return {'k': k, 'n': d, 'share': round(k / d, 4) if d else None, 'wilson95': wilson(k, d)}


vend_counts = collections.Counter(v for x in rows for v in (x['vendors_strong'] + ('|' if x['vendors_strong'] and x['vendors_weak'] else '') + x['vendors_weak']).split('|') if v)
cls_counts = collections.Counter(c for x in strong for c in x['classes'].split('|') if c)
apriori = [x for x in rows if x['vendors_strong_apriori']]
web_chat = [x for x in strong if set(x['classes'].split('|')) - {'sms_text_service'}]
web_chat_apriori = [x for x in apriori if any(c != 'sms_text_service' for n, c, s, rx, d in VEND if not d and n in x['vendors_strong_apriori'].split('|'))]
ai_cls = [x for x in strong if 'ai_bot' in x['classes'].split('|')]
sms = [x for x in strong if 'sms_text_service' in x['classes'].split('|')]
summary = {
    'sampled': len(res), 'outcomes': dict(outcomes),
    'DEFINITIONS': 'k = home pages whose static HTML embeds (script/iframe/inline script) a listed signature; n = home pages returned as HTML',
    'T1_apriori_list_any_class_incl_sms_prompt': frac(len(apriori), n),
    'T1_apriori_list_web_chat_only_excl_sms_prompt': frac(len(web_chat_apriori), n),
    'T2_with_pilot_discovered_signatures_any_class': frac(len(strong), n),
    'T2_web_chat_only_excl_sms_prompt': frac(len(web_chat), n),
    'T2_web_chat_only_share_of_all_sampled_domains': frac(len(web_chat), len(res)),
    'T2_ai_bot_class_vendor': frac(len(ai_cls), n),
    'sms_text_prompt_widget': frac(len(sms), n),
    'content_pages_400plus_visible_chars': len(rows) - len(shell),
    'T2_web_chat_only_over_content_pages': frac(len([x for x in web_chat if x['visible_text_chars'] >= 400]), len(rows) - len(shell)),
    'weak_signature_counts': dict(collections.Counter(v for x in rows for v in x['vendors_weak'].split('|') if v)),
    'web_chat_strong_or_weak_excl_sms': frac(len({x['key'] for x in web_chat} | {x['key'] for x in rows if x['vendors_weak']}), n),
    'platform_chat_config_present_state': dict(collections.Counter(st for x in rows for st in x['platform_config'].split('|') if st)),
    'platform_chat_config_present_no_vendor_signature': sum(1 for x in rows if x['platform_config'] and not x['vendors_strong']),
    'home_page_html_obtained': n,
    'final_host_left_sampled_domain': sum(1 for x in rows if not x['final_host_on_sampled_domain']),
    'by_domain_type_html_obtained': dict(collections.Counter(x['domain_type'] for x in rows)),
    'strong_vendor_signature_in_static_html': frac(len(strong), n),
    'strong_or_weak_vendor_signature': frac(len(any_sig), n),
    'weak_signature_only': frac(len(weak_only), n),
    'strong_signature_share_of_all_sampled_domains': frac(len(strong), len(res)),
    'by_domain_type_strong': {t: frac(sum(1 for x in strong if x['domain_type'] == t), sum(1 for x in rows if x['domain_type'] == t))
                              for t in sorted({x['domain_type'] for x in rows})},
    'vendor_counts': dict(vend_counts.most_common()),
    'strong_hits_by_vendor_class': dict(cls_counts),
    'strong_hits_with_ai_words_in_static_visible_text': sum(1 for x in strong if x['ai_words_in_visible_text']),
    'strong_hits_with_human_chat_words_in_static_visible_text': sum(1 for x in strong if x['human_chat_words_in_visible_text']),
    'vendor_name_in_text_or_link_only_not_counted': sum(1 for x in rows if x['vendor_text_only'] and not x['vendors_strong']),
    'tag_manager_present': frac(len(tm), n),
    'tag_manager_counts': dict(collections.Counter(t for x in rows for t in x['tag_managers'].split('|') if t)),
    'tag_manager_present_and_no_vendor_signature': frac(len(tm_no_vendor), n),
    'strong_hits_that_also_have_tag_manager': len([x for x in strong if x['tag_managers']]),
    'generic_chat_marker_but_no_vendor_signature': frac(len(gen_no_vendor), n),
    'generic_marker_counts_among_no_vendor': dict(collections.Counter(g for x in gen_no_vendor for g in x['generic_markers'].split('|')).most_common()),
    'near_empty_js_shell_pages_under_400_visible_chars': frac(len(shell), n),
    'median_html_bytes': sorted(x['bytes'] for x in rows)[n // 2] if n else None,
}
json.dump(summary, open(outj, 'w'), indent=1)
if rowcsv:
    with open(rowcsv, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
print(json.dumps(summary, indent=1))

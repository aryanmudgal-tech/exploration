#!/usr/bin/env python3 -I
"""Counts chatbot-related entries in the OMB 2025 federal AI use case inventory.

Usage: python3 -I 02_omb_inventory.py <dl_dir> <out_dir>
Input: <dl_dir>/omb_individual.csv
  https://raw.githubusercontent.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory/main/Data/2025_individually_reported_AI_use_cases.csv
Output: <out_dir>/omb_inventory_counts.json
"""
import csv, json, os, re, sys, collections

dl, out = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(os.path.join(dl, 'omb_individual.csv'), encoding='utf-8-sig', newline='')))
TEXT = ['use_case_name', 'problem_solved', 'benefits', 'system_outputs']


def blob(r, fields):
    return ' '.join((r.get(f) or '') for f in fields)


DEFS = {
    'A_chatbot_only': r'chat[\s-]?bots?\b',
    'B_chatbot_or_virtual_assistant_or_agent_or_conversational': r'chat[\s-]?bots?\b|virtual\s+(assistant|agent)s?\b|conversational',
    'C_B_plus_any_chat_word': r'chat[\s-]?bots?\b|virtual\s+(assistant|agent)s?\b|conversational|\bchat\b|chatgpt|copilot chat',
}
res = {'rows': len(rows), 'agencies': len({r['agency'] for r in rows}),
       'development_stage': dict(collections.Counter(r['development_stage'] for r in rows).most_common())}
for name, pat in DEFS.items():
    rx = re.compile(pat, re.I)
    for label, fields in (('name_and_description_fields', TEXT), ('all_fields', list(rows[0].keys())), ('use_case_name_only', ['use_case_name'])):
        m = [r for r in rows if rx.search(blob(r, fields))]
        res[f'{name}__{label}'] = {'rows': len(m), 'agencies': len({r['agency'] for r in m})}

# How many of the broad-definition matches describe a PUBLIC-facing bot (keyword heuristic, not a manual review)?
rxB = re.compile(DEFS['B_chatbot_or_virtual_assistant_or_agent_or_conversational'], re.I)
B = [r for r in rows if rxB.search(blob(r, TEXT))]
pub = re.compile(r'\b(public|citizen|customer|taxpayer|veteran|applicant|beneficiar|website|web site|visitors?|claimant|borrower|traveler|patients?|constituent|external user)', re.I)
internal = re.compile(r'\b(employee|staff|internal|workforce|help ?desk|IT service|HR\b|analyst|personnel|enterprise)', re.I)
cnt = collections.Counter()
for r in B:
    t = blob(r, TEXT)
    p, i = bool(pub.search(t)), bool(internal.search(t))
    cnt['public_words_only' if p and not i else 'internal_words_only' if i and not p else 'both' if p and i else 'neither'] += 1
res['B_public_vs_internal_keyword_heuristic'] = dict(cnt)
res['B_development_stage'] = dict(collections.Counter(r['development_stage'] for r in B).most_common())
res['B_is_withheld'] = dict(collections.Counter(r['is_withheld'] for r in B).most_common())
res['B_rows_per_agency_top10'] = collections.Counter(r['agency'] for r in B).most_common(10)
res['fields_available'] = list(rows[0].keys())
res['has_url_or_domain_field_for_matching_to_a_website'] = any('url' in k.lower() and k not in ('pia_url', 'code_url') for k in rows[0].keys())
json.dump(res, open(os.path.join(out, 'omb_inventory_counts.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))

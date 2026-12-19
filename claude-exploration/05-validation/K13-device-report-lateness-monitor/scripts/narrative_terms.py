"""How many 2026 manufacturer reports with lag > 180 days carry narrative wording that points to a
legitimately delayed channel (retrospective review, legal source)? Counts only; no text is stored.
Usage: python3 -I narrative_terms.py OUTDIR"""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fdaq import total
from lagq import span_bucket, quarter_days, E
OUT = sys.argv[1]; M = 'report_source_code:"Manufacturer report"'; R = 'date_received:[20260101 TO 20261130]'
TERMS = {'legal_terms': 'mdr_text.text:(litigation OR lawsuit OR attorney OR plaintiff OR legal)',
         'retrospective_terms': 'mdr_text.text:("retrospective review" OR "retrospective" OR "remediation")',
         'phrase_retrospective_review': 'mdr_text.text:"retrospective review"',
         'word_retrospective': 'mdr_text.text:retrospective',
         'word_remediation': 'mdr_text.text:remediation',
         'word_retrospectively': 'mdr_text.text:retrospectively'}
out = {}
for name, flt in TERMS.items():
    g = 0
    for qn in (1, 2, 3, 4):
        days = [d for d in quarter_days(2026, qn) if d.strftime('%Y%m%d') <= '20261130']
        g += sum(x['count'] for x in span_bucket(days, 'gt180', M + ' AND ' + flt))
    out[name] = {'lag_181_plus': g}
    if name in ('legal_terms', 'retrospective_terms'): out[name]['all_mfr_2026'] = total(E, '%s AND %s AND %s' % (M, R, flt))
json.dump(out, open(OUT + '/narrative_term_checks_2026.json', 'w'), indent=1); print(json.dumps(out, indent=1))

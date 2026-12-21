"""Step 3d. Whole-population counts of the wordings that the hand reading identified.
The sample says what a wording means; the search counts say how many of the late reports carry it.
Search keys are generic terms, not quotations. Usage: python3 -I census.py SCRIPT_DIR OUT_DIR"""
import sys; sys.path.insert(0, sys.argv[1])
import collections, csv, json, os
from ofda import *

OUT = sys.argv[2]
MONTHS = ["2026%02d" % m for m in range(1, 12)]
PC = "device.device_report_product_code.exact"
T = "mdr_text.text:"
WORD = T + "retrospective"
REV, REP = T + '"retrospective review"', T + '"retrospective reporting"'
QUARTERS = [MONTHS[0:3], MONTHS[3:6], MONTHS[6:9], MONTHS[9:11]]


def by_month(flt):
    """Late reports matching flt, per receipt month (one request per quarter)."""
    c = collections.Counter()
    for q in QUARTERS:
        days = [d for m in q for d in days_of(m)]
        for x in get(search=MFR + " AND " + late(days) + " AND " + flt, count="date_received")["results"]:
            c[x["time"][:6]] += x["count"]
    return c


KEYS = {
    "word_retrospective": WORD,
    "phrase_retrospective_review": REV,
    "phrase_retrospective_reporting": REP,
    "word_but_neither_phrase": "%s AND NOT %s AND NOT %s" % (WORD, REV, REP),
    "word_and_corrective_action_process": "%s AND (%scapa OR %s\"corrective action\" OR %sremediation)" % (WORD, T, T, T),
    "word_and_fda_inspection_or_letter": "%s AND (%s\"fda inspection\" OR %s\"form 483\" OR %s\"483 observations\" OR %s\"warning letter\" OR %s\"fda action plan\" OR %s\"fda request\" OR %s\"requested by fda\" OR %s\"consent decree\")" % ((WORD,) + (T,) * 8),
    "word_and_literature_or_registry": "%s AND (%sliterature OR %sjournal OR %sregistry)" % (WORD, T, T, T),
    "word_and_summary_programme": "%s AND (%svmsr OR %s\"report summarizes\" OR %s\"summary report\")" % (WORD, T, T, T),
    "reporting_phrase_and_field_action": "%s AND (%s\"field action\" OR %srecall)" % (REP, T, T),
    "word_and_service_logs": "%s AND %s\"service logs\"" % (WORD, T),
    "noword_form_483": "NOT %s AND (%s\"form 483\" OR %s\"483 observations\")" % (WORD, T, T),
    "noword_corrective_action_process": "NOT %s AND (%scapa OR %scapas OR %sremediation OR %sremedial)" % (WORD, T, T, T, T),
    "noword_capa_record_review_servicing": "NOT %s AND %scapa AND %s\"third party servicing\"" % (WORD, T, T),
    "noword_quality_system_activities": "NOT %s AND %s\"quality system activities\"" % (WORD, T),
    "noword_registry_or_literature": "NOT %s AND (%sregistry OR %sliterature OR %sjournal)" % (WORD, T, T, T),
    "noword_retrospectively_or_lookback": "NOT %s AND (%sretrospectively OR %s\"look back\" OR %slookback)" % (WORD, T, T, T),
}
only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
path = os.path.join(OUT, "census_terms_by_month.csv")
res = {}
for k, f in KEYS.items():
    if only and k not in only:
        continue
    c = by_month(f)
    res[k] = c
    print(k.ljust(40), sum(c.values()), dict(sorted(c.items())), flush=True)
if not only:
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["term"] + MONTHS + ["total"])
        for k, c in res.items():
            w.writerow([k] + [c.get(m, 0) for m in MONTHS] + [sum(c.values())])

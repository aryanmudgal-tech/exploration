"""Step 3d (continued). The same wordings by product code (top 100 codes per quarter), January to November 2026, late reports only.
Usage: python3 -I census_codes.py SCRIPT_DIR OUT_DIR"""
import sys; sys.path.insert(0, sys.argv[1])
import collections, csv, os
from ofda import *

OUT = sys.argv[2]
MONTHS = ["2026%02d" % m for m in range(1, 12)]
QUARTERS = [MONTHS[0:3], MONTHS[3:6], MONTHS[6:9], MONTHS[9:11]]
PC = "device.device_report_product_code.exact"
T = "mdr_text.text:"
WORD = T + "retrospective"
KEYS = {
    "phrase_retrospective_review": T + '"retrospective review"',
    "phrase_retrospective_reporting": T + '"retrospective reporting"',
    "word_and_service_logs": "%s AND %s\"service logs\"" % (WORD, T),
    "noword_form_483": "NOT %s AND (%s\"form 483\" OR %s\"483 observations\")" % (WORD, T, T),
    "noword_capa_record_review_servicing": "NOT %s AND %scapa AND %s\"third party servicing\"" % (WORD, T, T),
}
rows = []
for k, f in KEYS.items():
    tot = collections.Counter()
    for q in QUARTERS:
        res = get(search=MFR + " AND " + late([d for m in q for d in days_of(m)]) + " AND " + f, count=PC)["results"]
        for x in res:
            rows.append({"term": k, "receipt_months": q[0] + "-" + q[-1], "product_code": x["term"], "late_reports": x["count"]})
            tot[x["term"]] += x["count"]
    print(k, sum(tot.values()), len(tot), "codes; top:", tot.most_common(14), flush=True)
with open(os.path.join(OUT, "census_terms_by_code.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

"""Step 4c. Late reports by receipt month, split by the wordings that the hand reading identified (exact counts, no sampling).
Uses only the aggregate files of earlier steps. The columns do not overlap, except for 2 reports that carry both phrases.
Usage: python3 -I composition_by_month.py OUT_DIR"""
import csv, os, sys
OUT = sys.argv[1]
rd = lambda n: list(csv.DictReader(open(os.path.join(OUT, n))))
M = {r["receipt_month"]: r for r in rd("frame_months.csv")}
C = {r["term"]: r for r in rd("census_terms_by_month.csv")}
N = {r["receipt_month"]: int(r["late_no_text"]) for r in rd("frame_notext.csv") if r["product_code"] == "ALL"}
rows = []
for m in sorted(M):
    g = lambda t: int(C[t][m])
    r = {"receipt_month": m, "late_reports": int(M[m]["late_all"]), "no_text_in_feed": N[m],
         "phrase_retrospective_review": g("phrase_retrospective_review"),
         "record_review_wording_without_the_word": g("noword_capa_record_review_servicing") + g("noword_quality_system_activities"),
         "phrase_retrospective_reporting": g("phrase_retrospective_reporting"),
         "fda_inspection_wording_without_the_word": g("noword_form_483")}
    r["other_text"] = r["late_reports"] - sum(list(r.values())[2:])
    rows.append(r)
tot = {"receipt_month": "total"}
for k in list(rows[0])[1:]:
    tot[k] = sum(r[k] for r in rows)
rows.append(tot)
with open(os.path.join(OUT, "composition_by_month.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows:
    print("| " + " | ".join([r["receipt_month"]] + ["{:,}".format(v) for v in list(r.values())[1:]]) + " |")
L = tot["late_reports"]
print({k: "%.1f%%" % (100 * v / L) for k, v in tot.items() if k != "receipt_month"})
rev = tot["phrase_retrospective_review"] + tot["record_review_wording_without_the_word"]
print("look-back review wordings", rev, "%.1f%% of all late, %.1f%% of late with text" % (100 * rev / L, 100 * rev / (L - tot["no_text_in_feed"])))
print("plus reporting phrase (2 overlap)", rev + tot["phrase_retrospective_reporting"] - 2, "%.1f%%" % (100 * (rev + tot["phrase_retrospective_reporting"] - 2) / L))

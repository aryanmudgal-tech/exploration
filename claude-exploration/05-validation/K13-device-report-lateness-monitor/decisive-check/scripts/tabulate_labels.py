"""Step 3a. Turn the hand labels into counts by product code and receipt month (the only form that is published).

WORK_DIR/labels.csv is written by the person who reads the sample (WORK_DIR/sample.jsonl), one row per report:
  id, group, stratum, receipt_month, label, sub, flags
  label  A maker's own look-back review | B retrospective reporting tied to a recall or field action, no review described
         C linked to an FDA inspection or FDA action plan | D summary or batch programme | E literature or registry source
         F change of reporting rule or interpretation | G other stated reason | H text present, no reason stated
  sub    for A, what was reviewed: complaints | historical_data | service_records | unspecified
  flags  second features worth counting: process_correction | summary_programme
Usage: python3 -I tabulate_labels.py OUT_DIR WORK_DIR"""
import collections, csv, os, sys
OUT, WORK = sys.argv[1], sys.argv[2]
c = collections.Counter()
for r in csv.DictReader(open(os.path.join(WORK, "labels.csv"))):
    c[(r["group"], r["stratum"], r["receipt_month"], r["label"], r["sub"], r["flags"])] += 1
with open(os.path.join(OUT, "labels_by_wave_month.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["group", "product_code", "receipt_month", "label", "detail", "flag", "reports_read"])
    for k, v in sorted(c.items()):
        w.writerow(list(k) + [v])
print("reports read", sum(c.values()), dict(collections.Counter({k: sum(v for kk, v in c.items() if kk[3] == k) for k in sorted({kk[3] for kk in c})})))

"""Step 1. Sampling frame: late (181+ day) manufacturer reports received January to November 2026,
by receipt month and product code, with and without the word 'retrospective' in any narrative text.
Usage: python3 -I frame.py SCRIPT_DIR OUT_DIR
Writes frame_months.csv and frame_cells.csv (aggregate counts only)."""
import sys; sys.path.insert(0, sys.argv[1])
import collections, csv, os
from ofda import *

OUT = sys.argv[2]
MONTHS = ["2026%02d" % m for m in range(1, 12)]
PC = "device.device_report_product_code.exact"
WORD = {"with_word": " AND mdr_text.text:retrospective", "without_word": " AND NOT mdr_text.text:retrospective"}

rows, cells = [], []
for m in MONTHS:
    late_m = MFR + " AND " + late(days_of(m))
    r = {"receipt_month": m,
         "all_mfr": sum(x["count"] for x in get(search=MFR + " AND date_received:[%s01 TO %s31]" % (m, m), count="date_received")["results"])}
    for k, flt in WORD.items():
        by_day = get(search=late_m + flt, count="date_received")["results"]
        r["late_" + k] = sum(x["count"] for x in by_day)
        codes = get(search=late_m + flt, count=PC)["results"]
        r["codes_listed_" + k] = len(codes)
        r["listed_sum_" + k] = sum(x["count"] for x in codes)
        for x in codes:
            cells.append({"word": k, "receipt_month": m, "product_code": x["term"], "late_reports": x["count"]})
    r["late_all"] = r["late_with_word"] + r["late_without_word"]
    rows.append(r); print(r, flush=True)
with open(os.path.join(OUT, "frame_months.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(os.path.join(OUT, "frame_cells.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cells[0])); w.writeheader(); w.writerows(cells)
print("TOTAL late:", sum(r["late_all"] for r in rows), "with word:", sum(r["late_with_word"] for r in rows),
      "without:", sum(r["late_without_word"] for r in rows), "all manufacturer:", sum(r["all_mfr"] for r in rows))

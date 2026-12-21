"""Step 1b. How many late reports have no narrative text at all in the feed (so nothing can be read)?
Usage: python3 -I notext.py SCRIPT_DIR OUT_DIR"""
import sys; sys.path.insert(0, sys.argv[1])
import csv, os
from ofda import *
OUT = sys.argv[2]
MONTHS = ["2026%02d" % m for m in range(1, 12)]
PC = "device.device_report_product_code.exact"
NOTEXT = " AND NOT _exists_:mdr_text.text"
cells, tot = [], 0
for m in MONTHS:
    s = MFR + " AND " + late(days_of(m)) + NOTEXT
    n = total(s)
    tot += n
    codes = get(search=s, count=PC)["results"] if n else []
    print(m, "late reports with no narrative text:", n, "top codes:", [(x["term"], x["count"]) for x in codes[:8]], flush=True)
    cells.append({"receipt_month": m, "product_code": "ALL", "late_no_text": n})
    for x in codes:
        cells.append({"receipt_month": m, "product_code": x["term"], "late_no_text": x["count"]})
print("total late with no narrative text", tot)
with open(os.path.join(OUT, "frame_notext.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cells[0])); w.writeheader(); w.writerows(cells)

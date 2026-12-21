"""Step 1c. Is the missing narrative text a feature of the late reports, or of the whole feed?
Counts, per receipt month and per receipt day, ALL manufacturer reports and those with no narrative text.
Usage: python3 -I textgap.py SCRIPT_DIR OUT_DIR"""
import sys; sys.path.insert(0, sys.argv[1])
import collections, csv, os
from ofda import *

OUT = sys.argv[2]
RANGES = [("20260101", "20260331"), ("20260401", "20260630"), ("20260701", "20260930"), ("20261001", "20261130")]
MEASURES = {
    "all_mfr": "",
    "no_text": " AND NOT _exists_:mdr_text.text",
    "with_manufacturer_narrative": ' AND mdr_text.text_type_code:"Additional Manufacturer Narrative"',
}
day = collections.defaultdict(lambda: collections.Counter())
for a, b in RANGES:
    for k, f in MEASURES.items():
        for x in get(search="%s AND date_received:[%s TO %s]%s" % (MFR, a, b, f), count="date_received")["results"]:
            day[x["time"]][k] = x["count"]
mon = collections.defaultdict(collections.Counter)
for d, c in day.items():
    mon[d[:6]].update(c)
with open(os.path.join(OUT, "text_gap_all_reports_by_month.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["receipt_month", "all_manufacturer_reports", "no_narrative_text", "share_no_text", "with_manufacturer_narrative", "share_with_manufacturer_narrative"])
    for m in sorted(mon):
        c = mon[m]
        w.writerow([m, c["all_mfr"], c["no_text"], round(c["no_text"] / c["all_mfr"], 4), c["with_manufacturer_narrative"], round(c["with_manufacturer_narrative"] / c["all_mfr"], 4)])
        print(m, dict(c), "no text %.1f%%" % (100 * c["no_text"] / c["all_mfr"]), "mfr narrative %.1f%%" % (100 * c["with_manufacturer_narrative"] / c["all_mfr"]))
print("days with at least 20% without text:")
for d in sorted(day):
    c = day[d]
    if c["all_mfr"] > 500 and c["no_text"] / c["all_mfr"] >= 0.2:
        print("  ", d, c["all_mfr"], c["no_text"], "%.0f%%" % (100 * c["no_text"] / c["all_mfr"]))

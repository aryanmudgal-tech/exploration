"""Step 5c. Record-level check on 2026 data: one published openFDA bulk partition against the API.

A quarterly partition is an arbitrary slice of the quarter, so its totals cannot be compared with a month total.
Instead the lateness flag, the word flag and the no-text flag are computed from the bulk records, and the API is asked
how many of the same report keys it puts in each class. Keys are used in the query only and are never written out.
Usage: python3 -I bulk_openfda_2026.py SCRIPT_DIR OUT_DIR PARTITION_ZIP MONTH [MONTH ...]"""
import sys; sys.path.insert(0, sys.argv[1])
import csv, datetime as dt, json, os, random, re, zipfile
from ofda import *

OUT, PATH, MONTHS = sys.argv[2], sys.argv[3], sys.argv[4:]
rng = random.Random(20261221)
D = lambda s: dt.datetime.strptime(s, "%Y%m%d").date() if s else None
z = zipfile.ZipFile(PATH)
data = json.load(z.open(z.infolist()[0]))["results"]
print("records in the partition", len(data))
rec = []
for r in data:
    if r.get("report_source_code") != "Manufacturer report":
        continue
    a, b = D(r.get("date_received")), D(r.get("date_manufacturer_received"))
    txt = " ".join(t.get("text") or "" for t in r.get("mdr_text") or [])
    rec.append((r["mdr_report_key"], r["date_received"][:6], bool(a and b and (a - b).days >= 181),
                bool(re.search(r"\bretrospective\b", txt, re.I)), not txt.strip()))
del data
rows = []
for m in MONTHS:
    mine = [r for r in rec if r[1] == m]
    late_all = [r for r in mine if r[2]]
    for name, group in (("late", late_all), ("not_late", [r for r in mine if not r[2]])):
        pick = rng.sample(group, min(500, len(group)))
        got = {"n": 0, "late": 0, "word": 0, "no_text": 0}
        for i in range(0, len(pick), 250):
            keys = "mdr_report_key:(" + " OR ".join(r[0] for r in pick[i:i + 250]) + ")"
            got["n"] += total(keys)
            got["late"] += total(keys + " AND " + MFR + " AND " + late(days_of(m)))
            got["word"] += total(keys + " AND mdr_text.text:retrospective")
            got["no_text"] += total(keys + " AND NOT _exists_:mdr_text.text")
        rows.append({"receipt_month": m, "class_in_bulk_file": name, "partition_manufacturer_reports": len(mine), "partition_class_size": len(group),
                     "keys_checked": len(pick), "found_by_api": got["n"],
                     "late_in_bulk": sum(r[2] for r in pick), "late_by_api": got["late"],
                     "word_in_bulk": sum(r[3] for r in pick), "word_by_api": got["word"],
                     "no_text_in_bulk": sum(r[4] for r in pick), "no_text_by_api": got["no_text"]})
        print(rows[-1], flush=True)
with open(os.path.join(OUT, "bulk_check_openfda_partition_2026.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

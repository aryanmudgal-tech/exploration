#!/usr/bin/env python3
"""Tabulate CourtListener bulk financial disclosures and investments by report year.
Usage: python3 -I 01_disclosures_by_year.py DL_DIR OUT_DIR
Inputs (CourtListener bulk snapshot 2026-09-30):
  financial-disclosures-2026-09-30.csv.bz2, financial-disclosure-investments-2026-09-30.csv.bz2
Format: PostgreSQL CSV, quote '"', escape '\\' (see load-bulk-data script) -> csv.reader(escapechar='\\', doublequote=False).
"""
import bz2, csv, io, json, sys, collections
csv.field_size_limit(10**9)
dl, out = sys.argv[1], sys.argv[2]
SNAP = "2026-09-30"

def rows(name):
    f = io.TextIOWrapper(bz2.open(f"{dl}/{name}-{SNAP}.csv.bz2", "rb"), encoding="utf-8", newline="")
    r = csv.reader(f, quotechar='"', escapechar="\\", doublequote=False)
    hdr = next(r)
    for row in r:
        if len(row) != len(hdr):
            raise SystemExit(f"bad row width {len(row)} vs {len(hdr)} in {name}: {row[:3]}")
        yield dict(zip(hdr, row))

disc_year = {}
by_year = collections.Counter(); persons = collections.defaultdict(set)
by_year_type = collections.Counter(); amended = collections.Counter(); extracted = collections.Counter()
max_created = ""; created_year = collections.Counter(); n = 0; pages = collections.Counter()
src = collections.Counter()
for d in rows("financial-disclosures"):
    n += 1
    y = int(d["year"]); disc_year[d["id"]] = y
    by_year[y] += 1; persons[y].add(d["person_id"])
    by_year_type[(y, d["report_type"])] += 1
    amended[y] += d["is_amended"] == "t"
    extracted[y] += d["has_been_extracted"] == "t"
    pages[y] += int(d["page_count"] or 0)
    max_created = max(max_created, d["date_created"]); created_year[d["date_created"][:4]] += 1
    # coarse provenance = first path segment after the bucket's financial-disclosures/ prefix
    p = d["download_filepath"].split("financial-disclosures/")[-1].split("/")[0] if "financial-disclosures/" in d["download_filepath"] else "other"
    src[(y, p)] += 1

inv_n = 0; inv_year = collections.Counter(); inv_red = collections.Counter(); inv_disc = collections.defaultdict(set); orphan = 0
for i in rows("financial-disclosure-investments"):
    inv_n += 1
    y = disc_year.get(i["financial_disclosure_id"])
    if y is None: orphan += 1; continue
    inv_year[y] += 1; inv_red[y] += i["redacted"] == "t"; inv_disc[y].add(i["financial_disclosure_id"])

with open(f"{out}/disclosures_by_year.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["report_year","disclosure_rows","distinct_filers","amended_rows","extracted_rows","total_pages","investment_rows","investment_rows_redacted","disclosures_with_investment_rows"])
    for y in sorted(by_year):
        w.writerow([y, by_year[y], len(persons[y]), amended[y], extracted[y], pages[y], inv_year[y], inv_red[y], len(inv_disc[y])])
summary = {
  "snapshot": SNAP, "disclosure_rows": n, "investment_rows": inv_n, "investment_rows_orphan": orphan,
  "investment_rows_redacted": sum(inv_red.values()),
  "min_year": min(by_year), "max_year": max(by_year), "max_date_created": max_created,
  "rows_by_date_created_year": dict(sorted(created_year.items())),
  "report_type_by_year_2017_plus": {f"{y}|type{t}": c for (y,t),c in sorted(by_year_type.items()) if y >= 2017},
  "source_folder_by_year_2017_plus": {f"{y}|{p}": c for (y,p),c in sorted(src.items()) if y >= 2017},
}
json.dump(summary, open(f"{out}/disclosures_summary.json","w"), indent=1)
print(json.dumps(summary, indent=1))
print(open(f"{out}/disclosures_by_year.csv").read())

#!/usr/bin/env python3
"""Data-quality checks: (a) investment rows per report and exact-duplicate rows by report year;
(b) docket sample coverage by filing year against the sampling fraction.
Usage: python3 -I 05_quality_checks.py DL_DIR OUT_DIR
"""
import bz2, csv, io, json, re, statistics, sys, collections
csv.field_size_limit(10**9)
dl, out = sys.argv[1], sys.argv[2]
def rows(n):
    f = io.TextIOWrapper(bz2.open(f"{dl}/{n}-2026-09-30.csv.bz2"), encoding="utf-8", newline="")
    return csv.DictReader(f, escapechar="\\", doublequote=False)
dy = {r["id"]: int(r["year"]) for r in rows("financial-disclosures")}
per = collections.defaultdict(collections.Counter); dup = collections.Counter(); tot = collections.Counter(); seen = set(); trans = collections.Counter()
for r in rows("financial-disclosure-investments"):
    y = dy[r["financial_disclosure_id"]]
    if y < 2011: continue
    per[y][r["financial_disclosure_id"]] += 1; tot[y] += 1
    k = (r["financial_disclosure_id"], r["description"], r["gross_value_code"], r["transaction_date_raw"], r["transaction_during_reporting_period"], r["page_number"], r["income_during_reporting_period_code"])
    if k in seen: dup[y] += 1
    seen.add(k)
    if r["transaction_during_reporting_period"].strip(): trans[y] += 1
with open(f"{out}/investment_rows_quality.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["report_year", "reports_with_rows", "investment_rows", "median_rows_per_report", "p90_rows_per_report", "max_rows_per_report", "exact_duplicate_rows", "share_exact_duplicates", "rows_with_transaction_entry"])
    for y in sorted(per):
        v = sorted(per[y].values())
        w.writerow([y, len(v), tot[y], statistics.median(v), v[int(.9 * len(v))], v[-1], dup[y], round(dup[y] / tot[y], 3), trans[y]])
print(open(f"{out}/investment_rows_quality.csv").read())

frac = json.load(open(f"{dl}/dockets_sample_stats.json"))["byte_fraction_decoded"]
by = collections.Counter(); asg = collections.Counter(); keys = collections.Counter()
for r in csv.DictReader(open(f"{dl}/dockets_sample.tsv", encoding="utf-8", newline=""), delimiter="\t"):
    y = r["date_filed"][:4]; dn = r["docket_number"].lower()
    if "-cv-" not in dn or not y.isdigit() or not (2009 <= int(y) <= 2021): continue
    by[int(y)] += 1; asg[int(y)] += bool(r["assigned_to_id"])
    m = re.search(r"(\d+:\d\d-cv-\d+)", dn); keys[(r["court_id"], m.group(1) if m else dn)] += 1
with open(f"{out}/docket_sample_by_filing_year.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["filing_year", "sampled_federal_district_civil_dockets", "with_assigned_judge_id", "share_with_assigned_judge_id", "estimated_total_at_sampling_fraction"])
    for y in sorted(by): w.writerow([y, by[y], asg[y], round(asg[y] / by[y], 3), round(by[y] / frac)])
    t = sum(by[y] for y in range(2011, 2020))
    w.writerow(["2011-2019", t, sum(asg[y] for y in range(2011, 2020)), round(sum(asg[y] for y in range(2011, 2020)) / t, 3), round(t / frac)])
print(open(f"{out}/docket_sample_by_filing_year.csv").read())
print("docket keys with more than one sampled row:", sum(1 for v in keys.values() if v > 1), "of", len(keys))

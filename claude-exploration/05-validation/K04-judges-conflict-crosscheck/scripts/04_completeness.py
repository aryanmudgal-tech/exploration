#!/usr/bin/env python3
"""Completeness of CourtListener disclosures for Article III judges, 2015-2020.
Usage: python3 -I 04_completeness.py DL_DIR OUT_DIR
Denominator: persons in the CourtListener judge database holding a judge position ('jud' or 'c-jud') on a
federal district court (jurisdiction FD) or federal appellate court (jurisdiction F) at any time in year Y
(date_start year <= Y <= date_termination year, open-ended if no termination; persons with a recorded death
before Y are dropped). Numerator: those with >=1 disclosure row for report year Y.
"""
import bz2, csv, io, sys, collections
csv.field_size_limit(10**9)
dl, out = sys.argv[1], sys.argv[2]
def rows(n):
    f = io.TextIOWrapper(bz2.open(f"{dl}/{n}-2026-09-30.csv.bz2"), encoding="utf-8", newline="")
    return csv.DictReader(f, escapechar="\\", doublequote=False)
jur = {r["id"]: r["jurisdiction"] for r in rows("courts")}
dod = {r["id"]: r["date_dod"][:4] for r in rows("people-db-people")}
pos = collections.defaultdict(list)
for r in rows("people-db-positions"):
    j = jur.get(r["court_id"])
    if j in ("FD", "F") and r["position_type"] in ("jud", "c-jud") and r["date_start"]:
        pos[r["person_id"]].append((j, int(r["date_start"][:4]), int(r["date_termination"][:4]) if r["date_termination"] else 9999))
filers = collections.defaultdict(set); extracted = collections.defaultdict(set)
for d in rows("financial-disclosures"):
    filers[int(d["year"])].add(d["person_id"])
    if d["has_been_extracted"] == "t": extracted[int(d["year"])].add(d["person_id"])
with open(f"{out}/completeness_article3_by_year.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["report_year", "court_type", "judges_in_office", "with_disclosure_row", "share_with_disclosure", "with_extracted_disclosure", "share_extracted"])
    for y in range(2015, 2023):
        for j, lab in (("FD", "district"), ("F", "appellate_and_other_federal")):
            S = {p for p, ps in pos.items() if any(a == j and s <= y <= t for a, s, t in ps) and not (dod.get(p) and int(dod[p]) < y)}
            n = len(S & filers[y]); e = len(S & extracted[y])
            w.writerow([y, lab, len(S), n, round(n / len(S), 3), e, round(e / len(S), 3)])
print(open(f"{out}/completeness_article3_by_year.csv").read())

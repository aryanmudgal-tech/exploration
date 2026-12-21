"""Step 4b. What could the late reports with no narrative text in the feed do to the answer?

Two bounds and one scenario, all from the aggregate files written by earlier steps (no requests).
Scenario: inside each product code and receipt month, the reports without text are given the same share of the word as the
reports that do have text. This is an assumption, not a measurement; nothing shows that the gap is random.
Usage: python3 -I missing_text_scenario.py OUT_DIR"""
import collections, csv, os, sys
OUT = sys.argv[1]
rd = lambda n: list(csv.DictReader(open(os.path.join(OUT, n))))
MIN_READABLE = 30
word, rest, gap = collections.Counter(), collections.Counter(), collections.Counter()
for r in rd("frame_cells.csv"):
    (word if r["word"] == "with_word" else rest)[(r["receipt_month"], r["product_code"])] += int(r["late_reports"])
mgap = {}
for r in rd("frame_notext.csv"):
    if r["product_code"] == "ALL":
        mgap[r["receipt_month"]] = int(r["late_no_text"])
    else:
        gap[(r["receipt_month"], r["product_code"])] += int(r["late_no_text"])
M = {r["receipt_month"]: r for r in rd("frame_months.csv")}
C = {r["term"]: r for r in rd("census_terms_by_month.csv")}
ALL = sum(int(r["late_all"]) for r in M.values())
est = {r["measure"]: r for r in rd("estimates.csv")}
A = int(next(v for k, v in est.items() if k.startswith("A: "))["estimated_reports"])

rows, tot_word, tot_rev, own, thin = [], 0.0, 0.0, 0, 0
for m in sorted(mgap):
    if not mgap[m]:
        continue
    readable = int(M[m]["late_all"]) - mgap[m]
    month_share = int(M[m]["late_with_word"]) / readable
    got, listed = 0.0, 0
    for (mm, code), g in gap.items():
        if mm != m:
            continue
        rdb = word[(m, code)] + rest[(m, code)] - g
        listed += g
        if rdb >= MIN_READABLE:
            got += g * word[(m, code)] / rdb; own += g
        else:
            got += g * month_share; thin += g
    got += max(0, mgap[m] - listed) * month_share
    review = int(C["phrase_retrospective_review"][m]) / max(1, int(C["word_retrospective"][m]))   # share of word reports that are reviews
    tot_word += got; tot_rev += got * review
    rows.append({"receipt_month": m, "late_reports": int(M[m]["late_all"]), "late_no_text": mgap[m], "late_with_text": readable,
                 "with_word_among_readable_pct": round(100 * month_share, 1), "scenario_no_text_with_word": round(got), "scenario_no_text_review_phrase": round(got * review)})
    print(rows[-1])
G = sum(mgap.values())
print("no text", G, "| share taken from the same code and month", round(own / G, 3), "| from the month average", round(1 - own / G, 3))
out = [("look-back review as published: lower bound (no missing text describes one)", A, ALL),
       ("scenario: missing texts like the readable ones of the same code and month", A + tot_rev, ALL),
       ("upper bound (every missing text describes one)", A + G, ALL)]
need = ALL / 2 - A
with open(os.path.join(OUT, "missing_text_scenario.csv"), "w", newline="") as f:
    c = csv.writer(f); c.writerow(["case", "look_back_review_reports", "all_late_reports", "share_pct"])
    for a, b, d in out:
        c.writerow([a, round(b), d, round(100 * b / d, 1)]); print(a, round(b), "%.1f%%" % (100 * b / d))
    c.writerow(["missing texts that would have to describe a look-back review for a majority", round(need), G, round(100 * need / G, 1)])
print("needed for a majority: %d of %d missing texts (%.1f%%)" % (need, G, 100 * need / G))
with open(os.path.join(OUT, "missing_text_by_month.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

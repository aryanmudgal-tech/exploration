"""Step 4. Weighted shares with 95% intervals: why do the late reports say they are late?

Reads only the published aggregate files (labels_by_wave_month.csv, sample_design.csv, frame_*.csv). Point estimates weight each stratum by its exact size.
Intervals: Wilson 95% limits in every stratum, combined with the method of variance estimates recovery (MOVER;
Zou, Huang and Zhang 2009, doi:10.1016/j.csda.2008.09.033). It keeps a sensible width where every report read agreed.
Usage: python3 -I estimate.py OUT_DIR"""
import collections, csv, math, os, sys
OUT = sys.argv[1]
rd = lambda name: list(csv.DictReader(open(os.path.join(OUT, name))))

LABELS = {"A": "maker's own look-back review", "B": "retrospective reporting tied to a recall or field action, no review described",
          "C": "linked to an FDA inspection or FDA action plan", "E": "literature or registry source", "H": "text present, no reason stated"}
months = rd("frame_months.csv")
ALL = sum(int(r["late_all"]) for r in months)
WORD = sum(int(r["late_with_word"]) for r in months)
NOTEXT = sum(int(r["late_no_text"]) for r in rd("frame_notext.csv") if r["product_code"] == "ALL")
READ = ALL - NOTEXT


def wave(group, stratum, month):          # the one product code with two different wordings is split by period
    if group == "W" and stratum == "QBJ":
        return ("W", "QBJ", "2026-04 to 2026-06" if month <= "202606" else "2026-07 to 2026-09")
    return (group, stratum, None)


pop, n, span = collections.Counter(), collections.Counter(), collections.defaultdict(list)
for r in rd("sample_design.csv"):
    w = wave(r["group"], r["stratum"], r["receipt_month"])
    pop[w] += int(r["population"]); n[w] += int(r["sampled"])
    if int(r["population"]):
        span[w].append(r["receipt_month"])
x, sub, flag = (collections.defaultdict(collections.Counter) for _ in range(3))
for r in rd("labels_by_wave_month.csv"):
    w, k = wave(r["group"], r["product_code"], r["receipt_month"]), int(r["reports_read"])
    x[w][r["label"]] += k
    if r["label"] in "AH":
        sub[w][r["detail"]] += k
    if r["flag"]:
        flag[w][r["flag"]] += k
assert all(sum(x[w].values()) == n[w] for w in pop)


def wilson(k, m, z=1.959964):
    p, q = k / m, 1 + z * z / m
    c, h = p + z * z / (2 * m), z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m))
    return max(0.0, (c - h) / q), min(1.0, (c + h) / q)


def weighted(count, waves):
    """count(w) -> successes in the sample of wave w. Returns the estimated number of reports and its 95% interval."""
    est = lo = hi = 0.0
    for w in waves:
        k, m, N = count(w), n[w], pop[w]
        l, u = wilson(k, m)
        est += N * k / m; lo += (N * (k / m - l)) ** 2; hi += (N * (u - k / m)) ** 2
    return est, max(0.0, est - math.sqrt(lo)), est + math.sqrt(hi)


W_ = [w for w in pop if w[0] == "W"]; T_ = [w for w in pop if w[0] == "T"]; ALLW = W_ + T_
rows = []
def report(name, count, waves, bases):
    p, lo, hi = weighted(count, waves)
    r = {"measure": name, "estimated_reports": round(p), "low95": round(lo), "high95": round(hi)}
    for b, d in bases.items():
        r["pct_of_" + b] = round(100 * p / d, 1); r["pct_of_%s_low95" % b] = round(100 * lo / d, 1); r["pct_of_%s_high95" % b] = round(100 * hi / d, 1)
    rows.append(r); print(r)
B3 = {"all_late": ALL, "late_with_text": READ}
print("all late", ALL, "with text", READ, "with the word", WORD, "no text", NOTEXT, "covered by strata", sum(pop[w] for w in ALLW) + NOTEXT)
for k, d in LABELS.items():
    report(k + ": " + d, lambda w: x[w][k], ALLW, B3)
report("A or B: any self-described retrospective filing", lambda w: x[w]["A"] + x[w]["B"], ALLW, B3)
report("A, B, C or E: any stated origin", lambda w: n[w] - x[w]["H"], ALLW, B3)
for s in ("complaints", "historical_data", "service_records", "unspecified"):
    report("A, material reviewed = " + s, lambda w: sub[w][s], ALLW, B3)
report("H, maker's narrative fully redacted", lambda w: sub[w]["manufacturer_text_redacted"], ALLW, B3)
report("A, text ties the review to work on the maker's own reporting process", lambda w: flag[w]["process_correction"], ALLW, B3)
for k in "ABCE":
    report("among reports with the word: " + k, lambda w: x[w][k], W_, {"late_with_word": WORD})
for k in "ACEH":
    report("among reports with text but not the word: " + k, lambda w: x[w][k], T_, {"late_text_no_word": READ - WORD})
cols = []
for r in rows:
    cols += [c for c in r if c not in cols]
with open(os.path.join(OUT, "estimates.csv"), "w", newline="") as f:
    w_ = csv.DictWriter(f, fieldnames=cols); w_.writeheader(); w_.writerows(rows)

with open(os.path.join(OUT, "labels_by_wave.csv"), "w", newline="") as f:
    c = csv.writer(f)
    c.writerow(["group", "product_code", "receipt_months", "late_reports_in_wave", "reports_read"] + ["label_" + k for k in LABELS] + ["main_label", "main_label_share", "low95", "high95"])
    for w in ALLW:
        k, v = x[w].most_common(1)[0]
        lo, hi = wilson(v, n[w])
        s = w[2] or "%s-%s to %s-%s" % (span[w][0][:4], span[w][0][4:], span[w][-1][:4], span[w][-1][4:])
        row = ["with the word" if w[0] == "W" else "text without the word", w[1], s, pop[w], n[w]] + [x[w][q] for q in LABELS] + [k, round(v / n[w], 3), round(lo, 3), round(hi, 3)]
        c.writerow(row); print(row)

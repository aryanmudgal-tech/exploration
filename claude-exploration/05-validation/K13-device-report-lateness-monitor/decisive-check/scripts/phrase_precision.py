"""Step 3c. How well do the search terms stand for 'the report comes from a look-back review'?
Counts, among the sampled narratives that carry a term, how many were labelled A by hand. Weighted by stratum size.
Usage: python3 -I phrase_precision.py OUT_DIR WORK_DIR"""
import collections, csv, json, math, os, re, sys
OUT, WORK = sys.argv[1], sys.argv[2]
hand = {r["id"]: r["label"] for r in csv.DictReader(open(os.path.join(WORK, "labels.csv")))}
pop, n = collections.Counter(), collections.Counter()
def wave(g, s, m): return (g, s, m <= "202606" if (g, s) == ("W", "QBJ") else None)
for r in csv.DictReader(open(os.path.join(OUT, "sample_design.csv"))):
    w = wave(r["group"], r["stratum"], r["receipt_month"]); pop[w] += int(r["population"]); n[w] += int(r["sampled"])
TERMS = {"retrospective": r"\bretrospective\b", "retrospective review": r"\bretrospective\s+review\b", "retrospective reporting": r"\bretrospective\s+reporting\b",
         "form 483 (text without the word retrospective)": r"form 483"}
def wilson(k, m, z=1.959964):
    p, q = k / m, 1 + z * z / m
    c, h = p + z * z / (2 * m), z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m))
    return max(0, (c - h) / q), min(1, (c + h) / q)
rows = []
S = [json.loads(l) for l in open(os.path.join(WORK, "sample.jsonl"))]
for name, rx in TERMS.items():
    c, wt = collections.Counter(), collections.Counter()
    for r in S:
        t = " ".join(x.get("text", "") for x in r.get("mdr_text", []))
        if re.search(rx, t, re.I):
            w = wave(r["_group"], r["_stratum"], r["_month"])
            c[hand[r["_id"]]] += 1; wt[hand[r["_id"]]] += pop[w] / n[w]
    m = sum(c.values()); lo, hi = wilson(c["A"], m)
    rows.append({"term": name, "sampled_reports_with_term": m, "A": c["A"], "B": c["B"], "C": c["C"], "E": c["E"], "H": c["H"],
                 "share_A_in_sample": round(c["A"] / m, 3), "low95": round(lo, 3), "high95": round(hi, 3), "share_A_weighted": round(wt["A"] / sum(wt.values()), 3)})
    print(rows[-1])
with open(os.path.join(OUT, "term_precision.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

"""Step 2. Random draw of late reports, stratified by filing wave (product code) and receipt month.

Group W: late reports whose narrative text contains the word 'retrospective'   (target about 200)
Group T: late reports that have narrative text but not that word               (target 60; the brief asked for 40)
Records are listed by the API in report-key order, so a seeded random offset inside a cell is a random report.
The records themselves (keys, texts) are written only to WORK_DIR, which must stay outside the repository.
Usage: python3 -I sample.py SCRIPT_DIR OUT_DIR WORK_DIR
"""
import sys; sys.path.insert(0, sys.argv[1])
import csv, json, os, random
from ofda import *

OUT, WORK = sys.argv[2], sys.argv[3]
SEED = 20261221
rng = random.Random(SEED)
MONTHS = ["2026%02d" % m for m in range(1, 12)]
CODE = "device.device_report_product_code:"
HAS = " AND mdr_text.text:retrospective"
TXT = " AND _exists_:mdr_text.text AND NOT mdr_text.text:retrospective"
SKIP_MAX = 24000                       # openFDA refuses skip values above 25,000

PLAN = [   # group, stratum, product codes, months, target n
    ("W", "QBJ", ["QBJ"], MONTHS[3:9], 54), ("W", "OSR", ["OSR"], MONTHS[0:10], 40), ("W", "QLG", ["QLG"], MONTHS[6:9], 20),
    ("W", "PZE", ["PZE"], MONTHS[6:9], 12), ("W", "ITJ", ["ITJ"], MONTHS[6:10], 6), ("W", "OZP", ["OZP"], MONTHS[8:11], 6),
    ("W", "HBE", ["HBE"], MONTHS[4:8], 6), ("W", "IOR", ["IOR"], MONTHS[6:10], 6), ("W", "LLI", ["LLI"], MONTHS[5:10], 6),
    ("W", "DXN", ["DXN"], MONTHS[6:10], 6), ("W", "INM", ["INM"], MONTHS[6:10], 6), ("W", "REST", None, MONTHS, 36),
    ("T", "QBJ", ["QBJ"], MONTHS[0:1], 14), ("T", "QFG", ["QFG"], MONTHS[0:4], 10), ("T", "BZD", ["BZD"], MONTHS[1:3], 8),
    ("T", "NAY", ["NAY"], MONTHS[1:3], 8), ("T", "REST", None, MONTHS, 20),
    # the four named codes in their other months; kept last so that the earlier random draws do not change
    ("T", "NAMED_OTHER_MONTHS", "remaining months of the named codes", MONTHS, 6)]


def filt(group, codes, month=None):
    f = HAS if group == "W" else TXT
    if isinstance(codes, str):         # union of the named codes whose own stratum does not include this month
        left = sorted({cs[0] for g, s, cs, m, n in PLAN if g == group and isinstance(cs, list) and month not in m})
        return f + " AND " + CODE + "(" + " OR ".join(left) + ")"
    if codes:
        return f + " AND " + CODE + codes[0]
    named = sorted({c for g, s, cs, m, n in PLAN if g == group and isinstance(cs, list) for c in cs})
    return f + " AND NOT " + CODE + "(" + " OR ".join(named) + ")"


def blocks(month, flt):
    """Split a month into day blocks small enough for the skip limit; returns [(days, count)]."""
    def split(days, n):
        if n <= SKIP_MAX:
            return [(days, n)] if n else []
        if len(days) == 1:
            raise SystemExit("one day holds more than %d reports" % SKIP_MAX)
        h = len(days) // 2
        out = []
        for part in (days[:h], days[h:]):
            out += split(part, total(MFR + " AND " + late(part) + flt))
        assert sum(m for _, m in out) == n, (month, n, out)
        return out
    days = days_of(month)
    n = total(MFR + " AND " + late(days) + flt)
    if n <= SKIP_MAX:
        return [(days, n)] if n else []
    out, size = [], -(-len(days) // 3)
    for i in range(0, len(days), size):
        d = days[i:i + size]
        out += split(d, total(MFR + " AND " + late(d) + flt))
    assert sum(m for _, m in out) == n, (month, n, out)
    return out


def allocate(sizes, n):
    """Largest-remainder proportional allocation."""
    tot = sum(sizes)
    raw = [n * s / tot for s in sizes]
    base = [int(x) for x in raw]
    for i in sorted(range(len(sizes)), key=lambda i: raw[i] - base[i], reverse=True)[: n - sum(base)]:
        base[i] += 1
    return base


frame, sample, seen = [], [], set()
for group, stratum, codes, months, n in PLAN:
    cell = [(m, blocks(m, filt(group, codes, m))) for m in months]
    sizes = [sum(c for _, c in b) for _, b in cell]
    alloc = allocate(sizes, n)
    for (m, b), N, k in zip(cell, sizes, alloc):
        frame.append({"group": group, "stratum": stratum, "receipt_month": m, "population": N, "sampled": k})
        if not k:
            continue
        got = 0
        order = rng.sample(range(N), min(N, k + 5))          # a few spares in case of a duplicate
        for off in order:
            if got == k:
                break
            o = off
            for days, c in b:
                if o < c:
                    break
                o -= c
            rec = get(search=MFR + " AND " + late(days) + filt(group, codes, m), limit=1, skip=o)["results"][0]
            if rec["mdr_report_key"] in seen:
                continue
            seen.add(rec["mdr_report_key"]); got += 1
            rec["_group"], rec["_stratum"], rec["_month"] = group, stratum, m
            sample.append(rec)
    print(group, stratum, "population", sum(sizes), "sampled", sum(alloc), dict(zip(months, alloc)), flush=True)

with open(os.path.join(OUT, "sample_design.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(frame[0])); w.writeheader(); w.writerows(frame)
with open(os.path.join(WORK, "sample.jsonl"), "w") as f:
    for i, r in enumerate(sample):
        r["_id"] = "%s%03d" % (r["_group"], i + 1)
        f.write(json.dumps(r) + "\n")
print("records", len(sample))

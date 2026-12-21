"""Step 5b. The word and phrase counts, recomputed from FDA's own narrative file for one receipt month and compared
with the API. Joins the archived monthly base file to the archived monthly text file by report key (keys are not written out).
Usage: python3 -I bulk_fda_text.py SCRIPT_DIR OUT_DIR BASE_ZIP TEXT_ZIP YYYYMM"""
import sys; sys.path.insert(0, sys.argv[1])
import collections, csv, datetime as dt, io, os, re, zipfile
from ofda import *

OUT, BASE_ZIP, TEXT_ZIP, M = sys.argv[2:6]


def rows(path):
    z = zipfile.ZipFile(path)
    f = io.TextIOWrapper(z.open(z.infolist()[0]), encoding="latin-1", newline="\n")
    h = f.readline().rstrip("\r\n").split("|")
    held = None
    for line in f:
        p = line.rstrip("\r\n").split("|")
        if held is not None and len(held) + len(p) - 1 <= len(h):      # record broken by a line break inside a field
            p = held[:-1] + [held[-1] + " " + p[0]] + p[1:]
        held = None
        if len(p) < len(h):
            held = p
        elif len(p) == len(h):
            yield dict(zip(h, p)) if path == BASE_ZIP else (p[0], p[5])


def d(s):
    try:
        return dt.date(int(s[6:10]), int(s[0:2]), int(s[3:5]))
    except ValueError:
        return None


base, late_keys, mfr = 0, set(), set()
for r in rows(BASE_ZIP):
    base += 1
    a, b = d(r["DATE_RECEIVED"]), d(r["DATE_MANUFACTURER_RECEIVED"])
    if r["REPORT_SOURCE_CODE"] != "M" or a is None or a.strftime("%Y%m") != M:
        continue
    mfr.add(r["MDR_REPORT_KEY"])
    if b and (a - b).days >= 181:
        late_keys.add(r["MDR_REPORT_KEY"])
T = {"retrospective": re.compile(r"\bretrospective\b", re.I), "retrospective review": re.compile(r"\bretrospective\s+review\b", re.I)}
hit, has, n = collections.defaultdict(set), set(), 0
for k, t in rows(TEXT_ZIP):
    n += 1
    if k in mfr and t.strip():
        has.add(k)
        for name, rx in T.items():
            if rx.search(t):
                hit[name].add(k)
print("base rows", base, "text rows", n, "text rows per base row %.2f" % (n / base))
q = MFR + " AND " + late(days_of(M))
allm = MFR + " AND date_received:[%s01 TO %s31]" % (M, M)
out = [("all manufacturer reports", len(mfr), total(allm)),
       ("all manufacturer reports without narrative text", len(mfr - has), total(allm + " AND NOT _exists_:mdr_text.text")),
       ("late (181+ days)", len(late_keys), total(q)),
       ("late, word retrospective", len(late_keys & hit["retrospective"]), total(q + " AND mdr_text.text:retrospective")),
       ("late, phrase retrospective review", len(late_keys & hit["retrospective review"]), total(q + ' AND mdr_text.text:"retrospective review"')),
       ("late, no narrative text", len(late_keys - has), total(q + " AND NOT _exists_:mdr_text.text"))]
with open(os.path.join(OUT, "bulk_check_fda_text_file.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["receipt_month", "measure", "fda_file_january_2026_copy", "api", "difference"])
    for a, b, c in out:
        w.writerow([M, a, b, c, c - b]); print(a, b, c, c - b)

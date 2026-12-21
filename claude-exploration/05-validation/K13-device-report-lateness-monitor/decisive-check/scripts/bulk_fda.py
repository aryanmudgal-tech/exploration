"""Step 5a. Late-report counts recomputed from FDA's own MAUDE base file (pipe-separated text in a zip),
compared with the openFDA API for the same receipt months.

FDA's server refuses scripted requests, so the files are the Internet Archive's copies (see fetch_archive.sh).
Usage: python3 -I bulk_fda.py SCRIPT_DIR OUT_DIR ZIP [ZIP ...]
Writes bulk_check_fda_base_file.csv (monthly counts only)."""
import sys; sys.path.insert(0, sys.argv[1])
import collections, csv, datetime as dt, io, os, zipfile
from ofda import *

OUT, ZIPS = sys.argv[2], sys.argv[3:]


def d(s):
    s = s.strip()
    try:
        return dt.date(int(s[6:10]), int(s[0:2]), int(s[3:5]))
    except ValueError:
        return None


def read(path):
    z = zipfile.ZipFile(path)
    f = io.TextIOWrapper(z.open(z.infolist()[0]), encoding="latin-1", newline="\n")
    h = f.readline().rstrip("\r\n").split("|")
    ix = {c: i for i, c in enumerate(h)}
    kr, ks, kd, ka = ix["MDR_REPORT_KEY"], ix["REPORT_SOURCE_CODE"], ix["DATE_RECEIVED"], ix["DATE_MANUFACTURER_RECEIVED"]
    bad = joined = 0
    held = None                              # a record broken over several lines by a line break inside a field
    for line in f:
        p = line.rstrip("\r\n").split("|")
        if held is not None and len(held) + len(p) - 1 <= len(h):
            p = held[:-1] + [held[-1] + " " + p[0]] + p[1:]
            held = None
            joined += len(p) == len(h)
        elif held is not None:
            bad += 1
            held = None
        if len(p) < len(h):
            held = p
            continue
        if len(p) > len(h):
            bad += 1
            continue
        if p[ks] == "M":
            yield p[kr], d(p[kd]), d(p[ka])
    print(os.path.basename(path), "records rejoined after a line break inside a field:", joined, "| unreadable records skipped:", bad + (held is not None))

rows = []
for path in ZIPS:
    c, seen, dup = collections.defaultdict(collections.Counter), set(), 0
    for key, r, a in read(path):
        if key in seen:
            dup += 1
            continue
        seen.add(key)
        if r is None:
            continue
        m = "%04d%02d" % (r.year, r.month)
        c[m]["n"] += 1
        if a is None:
            c[m]["missing"] += 1
        else:
            lag = (r - a).days
            c[m]["neg" if lag < 0 else "0_30" if lag <= 30 else "31_180" if lag <= 180 else "late"] += 1
    print(os.path.basename(path), "repeated report keys skipped:", dup)
    for m in sorted(c):
        if c[m]["n"] < 1000:
            continue                      # stray rows from other months
        base = MFR + " AND date_received:[%s01 TO %s31]" % (m, m)
        api_n = total(base)
        api_l = total(MFR + " AND " + late(days_of(m)))
        api_x = total(base + " AND NOT _exists_:date_manufacturer_received")
        rows.append({"file": os.path.basename(path), "receipt_month": m, "file_manufacturer_reports": c[m]["n"], "api_manufacturer_reports": api_n,
                     "file_no_awareness_date": c[m]["missing"], "api_no_awareness_date": api_x,
                     "file_late_181_plus": c[m]["late"], "api_late_181_plus": api_l,
                     "late_difference": api_l - c[m]["late"], "late_difference_pct": round(100 * (api_l - c[m]["late"]) / c[m]["late"], 3)})
        print(rows[-1], flush=True)
with open(os.path.join(OUT, "bulk_check_fda_base_file.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for path in ZIPS:
    r = [x for x in rows if x["file"] == os.path.basename(path)]
    s = lambda k: sum(x[k] for x in r)
    print("TOTAL", os.path.basename(path), {k: s(k) for k in list(rows[0])[2:9]}, "late difference %.3f%%" % (100 * s("late_difference") / s("file_late_181_plus")))

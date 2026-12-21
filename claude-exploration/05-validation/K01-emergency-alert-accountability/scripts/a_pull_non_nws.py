#!/usr/bin/env python3
"""Pull every record that is NOT from the National Weather Service (cogId 200032) from the OpenFEMA
IpawsArchivedAlerts API for a window of `sent`, reduce each record, and write gzip JSON lines.
The output is kept OUTSIDE the repository (it holds agency names and message text).

Reduction: the signed XML (`originalMessage`) and `searchGeometry` are never requested; only the
DOMAIN of the `sender` address is kept (the local part can be a person's mailbox); long text
fields are cut; polygons are rounded to 3 decimals and thinned to at most ~80 points.

Politeness: one request at a time, at least 5 s between requests (documented limit for this
dataset: 100 requests per 5 minutes per IP, 2 concurrent). Stops on HTTP 429. Page size halves on
HTTP 5xx (some pages are very large). Windows are calendar months so that $skip stays small.

Usage:  a_pull_non_nws.py OUTDIR START END [EXCLUSIVE_START]
  START, END  ISO timestamps (END exclusive), e.g. 2012-06-01T00:00:00.000Z 2027-01-01T00:00:00.000Z
  with EXCLUSIVE_START=gt the first window starts strictly after START (for top-ups).
One file per calendar month touched: OUTDIR/<YYYY-MM><suffix>.jsonl.gz; existing files are skipped.
"""
import gzip, json, os, sys, time, urllib.request, urllib.parse, urllib.error, zlib

BASE = "https://www.fema.gov/api/open/v1/IpawsArchivedAlerts"
SELECT = "id,identifier,sender,sent,status,msgType,scope,code,note,cogId,info"
NOT_NWS = "(cogId gt 200032 or cogId lt 200032)"     # same rows as "cogId ne 200032", much faster
PAUSE = 5.0

class Retry(Exception): pass

def fetch(flt, skip, top):
    q = {"$top": str(top), "$skip": str(skip), "$filter": flt, "$select": SELECT, "$orderby": "sent,id",
         "$inlinecount": "allpages", "$format": "json"}
    req = urllib.request.Request(BASE + "?" + urllib.parse.urlencode(q, quote_via=urllib.parse.quote),
                                 headers={"Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            raw = r.read()
            if r.headers.get("Content-Encoding") == "gzip": raw = zlib.decompress(raw, 31)
        return json.loads(raw)
    except urllib.error.HTTPError as e:
        if e.code == 429: raise SystemExit("HTTP 429: stopping (rate limit)")
        print("HTTP", e.code, file=sys.stderr, flush=True); raise Retry()
    except (urllib.error.URLError, TimeoutError, ValueError) as e:
        print("error", repr(e)[:120], file=sys.stderr, flush=True); raise Retry()

def thin(poly):
    try:
        ring = poly["coordinates"][0]; step = max(1, len(ring) // 80)
        return [[round(p[0], 3), round(p[1], 3)] for p in ring[::step]]
    except (KeyError, IndexError, TypeError):
        return None

def nv(p):   # parameter/geocode entries are {"name":..,"value":..}; older records use "valueName"
    return (p.get("name") or p.get("valueName")), (p.get("value") or "")

def reduce(r):
    s = r.get("sender") or ""
    out = {"id": r.get("id"), "ident": (r.get("identifier") or "")[:80],
           "sdom": s.split("@")[-1].lower() if "@" in s else "noat:" + s[:40],
           "sent": r.get("sent"), "status": r.get("status"), "msgType": r.get("msgType"), "scope": r.get("scope"),
           "code": r.get("code"), "note": (r.get("note") or "")[:200], "cog": r.get("cogId"), "info": []}
    for i in (r.get("info") or []):
        par = {}
        for p in (i.get("parameter") or []) + (i.get("parameters") or []):
            n, v = nv(p)
            par.setdefault(n, []).append(v[:400] if (n or "").lower() in ("cmamtext", "cmamlongtext") else v[:60])
        areas = []
        for a in (i.get("area") or []) + (i.get("areas") or []):
            areas.append({"desc": (a.get("areaDesc") or "")[:300],
                          "same": [nv(g)[1] for g in (a.get("geocode") or []) if nv(g)[0] == "SAME"],
                          "poly": thin(a["polygon"]) if a.get("polygon") else None, "circle": bool(a.get("circle"))})
        out["info"].append({"lang": i.get("language"), "event": i.get("event"),
                            "ec": [e.get("value") for e in (i.get("eventCode") or [])],
                            "cat": i.get("category"), "urg": i.get("urgency"), "sev": i.get("severity"), "cert": i.get("certainty"),
                            "resp": i.get("responseType"), "head": (i.get("headline") or "")[:200],
                            "desc": (i.get("description") or "")[:400], "sname": (i.get("senderName") or "")[:120],
                            "instr": (i.get("instruction") or "")[:200], "keys": sorted(i.keys()), "par": par, "area": areas})
    return out

def months(start, end):
    y, m = int(start[:4]), int(start[5:7])
    while f"{y}-{m:02d}" <= end[:7]:
        y2, m2 = (y + 1, 1) if m == 12 else (y, m + 1)
        a = max(start, f"{y}-{m:02d}-01T00:00:00.000Z"); b = min(end, f"{y2}-{m2:02d}-01T00:00:00.000Z")
        if a < b: yield f"{y}-{m:02d}", a, b
        y, m = y2, m2

def main():
    outdir, start, end = sys.argv[1:4]
    op = "gt" if len(sys.argv) > 4 and sys.argv[4] == "gt" else "ge"
    suffix = "" if op == "ge" and start[8:] == "01T00:00:00.000Z" else "_from_" + start[:19].replace(":", "")
    os.makedirs(outdir, exist_ok=True); nreq = 0; total = 0
    for k, (label, a, b) in enumerate(months(start, end)):
        fn = os.path.join(outdir, label + (suffix if k == 0 else "") + ".jsonl.gz")
        if os.path.exists(fn): continue
        flt = f"{NOT_NWS} and sent {op if k == 0 else 'ge'} '{a}' and sent lt '{b}'"
        rows, skip, top, fails = [], 0, 1000, 0
        while True:
            try:
                d = fetch(flt, skip, top); nreq += 1
            except Retry:
                fails += 1
                if fails > 12: raise SystemExit(f"giving up in {label} at skip {skip}")
                top = max(25, top // 2); time.sleep(30); continue
            recs = d["IpawsArchivedAlerts"]; rows += [reduce(r) for r in recs]; skip += len(recs)
            print(label, "rows", skip, "of", d["metadata"].get("count"), flush=True)
            time.sleep(PAUSE)
            if len(recs) < top: break
        if rows:
            with gzip.open(fn + ".tmp", "wt", encoding="utf-8") as f:
                for r in rows: f.write(json.dumps(r, separators=(",", ":")) + "\n")
            os.replace(fn + ".tmp", fn)
        total += len(rows)
    print("done: records", total, "requests", nreq)

main()

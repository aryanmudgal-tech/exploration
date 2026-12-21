#!/usr/bin/env python3
"""Server-side counts from OpenFEMA IpawsArchivedAlerts (v1), written 2026-12-21.

Asks the API for counts only ($top=1, $select=id, $inlinecount=allpages):
  - total records, newest `sent`
  - records with cogId = 200032 (the National Weather Service authority ID) and records
    with any other cogId; the remainder (if any) has no cogId
  - per calendar year of `sent`: all records, NWS records
  - per month 2023-2024: NWS records (to date the change in the NWS feed)
  - dataset metadata record (recordCount, lastDataSetRefresh)
One request at a time with a 5 s pause (documented limit for this dataset: 100 requests
per 5 minutes per IP, 2 concurrent). Stops on HTTP 429.
Usage: a_server_counts.py OUT.json
"""
import json, sys, time, urllib.request, urllib.parse, urllib.error

BASE = "https://www.fema.gov/api/open/v1/IpawsArchivedAlerts"
META = "https://www.fema.gov/api/open/v1/OpenFemaDataSets?$filter=name%20eq%20'IpawsArchivedAlerts'&$format=json"
NWS = 200032
PAUSE = 5.0
nreq = 0

def get(url):
    global nreq
    for attempt in range(4):
        try:
            nreq += 1
            with urllib.request.urlopen(url, timeout=240) as r:
                d = json.load(r)
            time.sleep(PAUSE)
            return d
        except urllib.error.HTTPError as e:
            if e.code == 429:
                raise SystemExit("HTTP 429: stopping")
            print("HTTP", e.code, "retry", file=sys.stderr, flush=True); time.sleep(40)
        except Exception as e:
            print("error", repr(e)[:150], "retry", file=sys.stderr, flush=True); time.sleep(40)
    raise SystemExit("failed: " + url)

def count(flt=None, extra=None):
    q = {"$top": "1", "$select": "id,sent", "$inlinecount": "allpages", "$format": "json"}
    if flt: q["$filter"] = flt
    if extra: q.update(extra)
    d = get(BASE + "?" + urllib.parse.urlencode(q, quote_via=urllib.parse.quote))
    return d["metadata"]["count"], d["IpawsArchivedAlerts"]

def win(a, b):
    return f"sent ge '{a}T00:00:00.000Z' and sent lt '{b}T00:00:00.000Z'"

out = {"run_start_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
m = get(META)["OpenFemaDataSets"][0]
out["metadata"] = {k: m.get(k) for k in ("recordCount", "lastDataSetRefresh", "lastRefresh", "modified", "temporal", "license", "depDate")}
c, rows = count()
out["total_inlinecount"] = c
# newest record: sort only a recent window (sorting the whole table returned HTTP 503)
c2, rows = count("sent ge '2026-12-10T00:00:00.000Z'", extra={"$orderby": "sent desc"})
out["newest_sent"] = rows[0]["sent"] if rows else None
out["records_sent_since_2026-12-10"] = c2
# An unwindowed "cogId eq 200032" count returned HTTP 503 on 2026-12-21, so the NWS total is
# the sum of the yearly NWS counts below; "gt or lt" is used instead of "ne" (much faster).
out["other_cog_total"] = count(f"(cogId gt {NWS} or cogId lt {NWS})")[0]
print("totals", c, out["other_cog_total"], flush=True)
out["years"] = {}
for y in range(2012, 2027):
    a = count(win(f"{y}-01-01", f"{y+1}-01-01"))[0]
    n = count(win(f"{y}-01-01", f"{y+1}-01-01") + f" and cogId eq {NWS}")[0]
    out["years"][str(y)] = {"all": a, "nws": n, "not_nws": a - n}
    print(y, a, n, a - n, flush=True)
# 2026 up to a fixed cut-off, to compare with the local pull made on 2026-12-19 UTC
a = count(win("2026-01-01", "2026-12-17"))[0]
n = count(win("2026-01-01", "2026-12-17") + f" and cogId eq {NWS}")[0]
out["y2026_to_dec17"] = {"all": a, "nws": n, "not_nws": a - n}
out["nws_by_month"] = {}
for y in (2023, 2024):
    for mo in range(1, 13):
        b = f"{y}-{mo+1:02d}-01" if mo < 12 else f"{y+1}-01-01"
        out["nws_by_month"][f"{y}-{mo:02d}"] = count(win(f"{y}-{mo:02d}-01", b) + f" and cogId eq {NWS}")[0]
        print(y, mo, out["nws_by_month"][f"{y}-{mo:02d}"], flush=True)
out["sum_years_all"] = sum(v["all"] for v in out["years"].values())
out["nws_total_sum_of_years"] = sum(v["nws"] for v in out["years"].values())
out["no_cogid_or_outside_2012_2026"] = out["total_inlinecount"] - out["nws_total_sum_of_years"] - out["other_cog_total"]
out["requests"] = nreq
out["run_end_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
json.dump(out, open(sys.argv[1], "w"), indent=1)
print("done", nreq, "requests")

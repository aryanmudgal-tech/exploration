"""Small openFDA client written for the decisive check (public API, no key, cached, paced).

Every distinct request is stored once under CACHE so a re-run costs nothing.
Stops at once on HTTP 429 (daily or per-minute limit); it never tries to get round a refusal.
"""
import datetime as dt, calendar, hashlib, json, os, time, urllib.error, urllib.parse, urllib.request

BASE = "https://api.fda.gov/"
CACHE = os.environ.get("K13_CHECK_CACHE", "./cache")
PAUSE = float(os.environ.get("K13_CHECK_PAUSE", "0.8"))
os.makedirs(CACHE, exist_ok=True)
LOG = os.path.join(CACHE, "requests.log")

MFR = 'report_source_code:"Manufacturer report"'
EVENT = "device/event"


def get(search=None, count=None, limit=None, skip=None, endpoint=EVENT):
    parts = []
    if search:
        parts.append("search=" + urllib.parse.quote(search, safe='()[]:"*.').replace("%20", "+"))
    if count:
        parts.append("count=" + count)
    if limit is not None:
        parts.append("limit=%d" % limit)
    if skip:
        parts.append("skip=%d" % skip)
    url = BASE + endpoint + ".json?" + "&".join(parts)
    path = os.path.join(CACHE, hashlib.sha256(url.encode()).hexdigest()[:40] + ".json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    data = None
    for attempt in range(4):
        time.sleep(PAUSE * (1 + 4 * attempt))
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                data = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:300]
            if e.code == 404 and "NOT_FOUND" in body:      # openFDA's way of saying "no matches"
                data = {"meta": {"results": {"total": 0}}, "results": []}
                break
            if e.code in (401, 403, 429):
                raise SystemExit("HTTP %d, stopping (not worked around): %s" % (e.code, body))
            if attempt == 3:
                raise SystemExit("HTTP %d for %s... %s" % (e.code, url[:200], body))
        except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as e:
            if attempt == 3:
                raise SystemExit("network error: %r" % e)
    with open(path, "w") as f:
        json.dump(data, f)
    with open(LOG, "a") as f:
        f.write(time.strftime("%Y-%m-%dT%H:%M:%S ") + url[:300] + "\n")
    return data


def total(search, endpoint=EVENT):
    return get(search=search, limit=1, endpoint=endpoint)["meta"]["results"]["total"]


def ymd(d):
    return d.strftime("%Y%m%d")


def days_of(month):                       # month as "202604"
    y, m = int(month[:4]), int(month[4:6])
    return [dt.date(y, m, d) for d in range(1, calendar.monthrange(y, m)[1] + 1)]


def late(days, n=181):
    """Exact per-record condition: FDA receipt date minus awareness date >= n days."""
    ors = ["(date_received:%s AND date_manufacturer_received:[* TO %s])" % (ymd(d), ymd(d - dt.timedelta(days=n)))
           for d in days]
    return "(" + " OR ".join(ors) + ")"

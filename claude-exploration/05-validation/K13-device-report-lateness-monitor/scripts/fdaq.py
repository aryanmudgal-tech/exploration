"""Tiny openFDA helper: cached GET with polite pacing. Public API, no key."""
import json, os, sys, time, hashlib, urllib.request, urllib.parse, urllib.error

CACHE = os.environ.get("K13_CACHE", "./cache")
os.makedirs(CACHE, exist_ok=True)
BASE = "https://api.fda.gov"
LOG = os.path.join(CACHE, "_calls.log")

def q(endpoint, search=None, count=None, limit=None, skip=None, sleep=0.35, retries=3):
    params = []
    if search: params.append("search=" + urllib.parse.quote(search, safe='()[]:"*._ ').replace(' ', '+'))
    if count: params.append("count=" + count)
    if limit is not None: params.append("limit=%d" % limit)
    if skip: params.append("skip=%d" % skip)
    url = "%s/%s.json?%s" % (BASE, endpoint, "&".join(params))
    key = hashlib.sha1(url.encode()).hexdigest()
    fp = os.path.join(CACHE, key + ".json")
    if os.path.exists(fp):
        return json.load(open(fp))
    for attempt in range(retries):
        try:
            time.sleep(sleep)
            with urllib.request.urlopen(url, timeout=120) as r:
                data = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:300]
            if e.code == 404:  # openFDA returns 404 for "no matches"
                data = {"error": "NOT_FOUND", "results": [], "meta": {"results": {"total": 0}}}
                break
            if e.code == 429:
                raise SystemExit("429 rate limit: stop (do not work around). " + body)
            if attempt == retries - 1:
                raise SystemExit("HTTP %s for %s :: %s" % (e.code, url[:300], body))
            time.sleep(5 * (attempt + 1))
        except Exception as e:
            if attempt == retries - 1: raise
            time.sleep(5 * (attempt + 1))
    json.dump(data, open(fp, "w"))
    with open(LOG, "a") as f: f.write(time.strftime("%Y-%m-%dT%H:%M:%S") + " " + url[:400] + "\n")
    return data

def total(endpoint, search):
    d = q(endpoint, search=search, limit=1)
    return d.get("meta", {}).get("results", {}).get("total", 0)

def counts(endpoint, search, field, limit=None):
    d = q(endpoint, search=search, count=field, limit=limit)
    return d.get("results", [])

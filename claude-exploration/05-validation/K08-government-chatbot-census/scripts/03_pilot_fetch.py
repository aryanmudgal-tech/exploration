#!/usr/bin/env python3 -I
"""Polite one-shot home-page fetcher for a list of domains.

Usage: python3 -I 03_pilot_fetch.py sample   <dl_dir>  [n=300] [seed=20261218]
         draws a simple random sample of state/county/city domains from the CISA registry
         and writes <dl_dir>/pilot_sample.csv
       python3 -I 03_pilot_fetch.py fetch <list.csv> <html_dir> <results.csv>
         list.csv needs columns: key,url_candidates (| separated). One home-page GET per key.

Rules implemented:
  * honest, non-browser User-Agent; no cookies; no JavaScript; no interaction;
  * robots.txt fetched first for every host touched (including redirect targets) and obeyed
    for the agent token below and for '*'; 401/403 on robots.txt = treated as refusal (site skipped);
    5xx on robots.txt = site skipped; other 4xx = no restrictions (RFC 9309);
  * exactly one home-page GET per domain (redirect hops are followed, max 5);
  * a refusal (401/403/429) is recorded and never retried or worked around.
"""
import csv, hashlib, os, random, socket, ssl, sys, time, threading, urllib.request, urllib.error, urllib.parse, urllib.robotparser
from concurrent.futures import ThreadPoolExecutor

UA_TOKEN = 'research-survey-bot'
UA = 'research-survey-bot/0.1 (one-time public-web survey; single home-page request per domain; honors robots.txt)'
TIMEOUT = 15
MAX_BYTES = 3_000_000


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def http_get(url):
    """One HTTP request, no redirect following. Returns (status, headers, body, err)."""
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml;q=0.9,*/*;q=0.5'})
    try:
        with OPENER.open(req, timeout=TIMEOUT) as r:
            return r.status, dict(r.headers), r.read(MAX_BYTES), ''
    except urllib.error.HTTPError as e:
        try:
            body = e.read(200_000)
        except Exception:
            body = b''
        return e.code, dict(e.headers or {}), body, ''
    except (urllib.error.URLError, socket.timeout, ssl.SSLError, ConnectionError, OSError, ValueError) as e:
        return None, {}, b'', type(e).__name__ + ':' + str(getattr(e, 'reason', e))[:120]
    except Exception as e:  # http.client oddities
        return None, {}, b'', type(e).__name__ + ':' + str(e)[:120]


def get_following(url, max_hops=5):
    hops = 0
    while True:
        st, h, b, err = http_get(url)
        loc = h.get('Location') or h.get('location')
        if st in (301, 302, 303, 307, 308) and loc and hops < max_hops:
            url = urllib.parse.urljoin(url, loc)
            hops += 1
            continue
        return st, h, b, err, url, hops


def robots_for(origin, cache):
    """origin = scheme://host. Returns (state, parser) with state in ok|none|refused|server_error|conn_fail."""
    if origin in cache:
        return cache[origin]
    st, h, b, err, final, _ = get_following(origin + '/robots.txt', 3)
    if st is None:
        res = ('conn_fail', err)
    elif st in (401, 403):
        res = ('refused', st)
    elif st >= 500:
        res = ('server_error', st)
    elif st != 200:
        res = ('none', None)
    else:
        rp = urllib.robotparser.RobotFileParser()
        text = b.decode('utf-8', 'replace')
        if '<html' in text[:2000].lower() or '<!doctype' in text[:2000].lower():
            res = ('none', None)          # soft-404 page, not a robots file
        else:
            rp.parse(text.splitlines())
            res = ('ok', rp)
    cache[origin] = res
    return res


def origin_of(url):
    p = urllib.parse.urlsplit(url)
    return f'{p.scheme}://{p.netloc}'


def do_one(key, candidates, html_dir):
    t0 = time.time()
    cache = {}
    out = {'key': key, 'outcome': '', 'status': '', 'final_url': '', 'hops': 0, 'bytes': 0, 'ctype': '',
           'server': '', 'err': '', 'robots': '', 'html_file': '', 'secs': 0}
    start = None
    for c in candidates:
        state, info = robots_for(origin_of(c), cache)
        if state == 'conn_fail':
            out['err'] = str(info)
            continue
        start = c
        break
    if start is None:
        out['outcome'] = 'no_response'
        out['secs'] = round(time.time() - t0, 1)
        return out
    url, hops = start, 0
    while True:
        state, info = robots_for(origin_of(url), cache)
        out['robots'] = state
        if state in ('refused', 'server_error', 'conn_fail'):
            out['outcome'] = 'robots_' + state
            break
        path = urllib.parse.urlsplit(url).path or '/'
        if state == 'ok' and not info.can_fetch(UA_TOKEN, url if urllib.parse.urlsplit(url).path else url + '/'):
            out['outcome'] = 'robots_disallow'
            break
        st, h, b, err = http_get(url)
        loc = h.get('Location') or h.get('location')
        if st in (301, 302, 303, 307, 308) and loc and hops < 5:
            url = urllib.parse.urljoin(url, loc)
            hops += 1
            continue
        out.update(status=st if st is not None else '', final_url=url, hops=hops, bytes=len(b),
                   ctype=(h.get('Content-Type') or h.get('content-type') or '')[:60],
                   server=(h.get('Server') or h.get('server') or '')[:40], err=err)
        if st is None:
            out['outcome'] = 'fetch_error'
        elif st in (401, 403, 429):
            out['outcome'] = 'http_refused'
        elif st != 200:
            out['outcome'] = 'http_error'
        elif 'html' not in out['ctype'].lower() and b'<html' not in b[:3000].lower():
            out['outcome'] = 'ok_nonhtml'
        else:
            out['outcome'] = 'ok_html'
            fn = hashlib.sha1(key.encode()).hexdigest()[:16] + '.html'
            with open(os.path.join(html_dir, fn), 'wb') as f:
                f.write(b)
            out['html_file'] = fn
        break
    out['secs'] = round(time.time() - t0, 1)
    return out


def main():
    mode = sys.argv[1]
    if mode == 'sample':
        dl = sys.argv[2]
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 300
        seed = int(sys.argv[4]) if len(sys.argv) > 4 else 20261218
        reg = list(csv.DictReader(open(os.path.join(dl, 'current-full.csv'), encoding='utf-8-sig')))
        frame = sorted((r['Domain name'].lower(), r['Domain type']) for r in reg
                       if r['Domain type'] in ('City', 'County', 'State or territory'))
        random.Random(seed).shuffle(frame)
        with open(os.path.join(dl, 'pilot_sample.csv'), 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['key', 'domain_type', 'url_candidates'])
            for d, t in frame[:n]:
                w.writerow([d, t, '|'.join([f'https://{d}/', f'https://www.{d}/', f'http://{d}/', f'http://www.{d}/'])])
        print('frame', len(frame), 'sample', n, 'seed', seed)
        return
    lst, html_dir, res = sys.argv[2], sys.argv[3], sys.argv[4]
    os.makedirs(html_dir, exist_ok=True)
    jobs = list(csv.DictReader(open(lst)))
    lock = threading.Lock()
    t0 = time.time()
    with open(res, 'w', newline='') as f, ThreadPoolExecutor(max_workers=12) as ex:
        w = None
        for o in ex.map(lambda j: do_one(j['key'], j['url_candidates'].split('|'), html_dir), jobs):
            with lock:
                if w is None:
                    w = csv.DictWriter(f, fieldnames=list(o.keys()))
                    w.writeheader()
                w.writerow(o)
    print('done', len(jobs), 'in', round(time.time() - t0), 's')


if __name__ == '__main__':
    main()

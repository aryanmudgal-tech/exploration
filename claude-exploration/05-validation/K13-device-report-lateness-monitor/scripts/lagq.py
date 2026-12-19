"""Exact lag-bucket counts from the openFDA count endpoint.

For each FDA receipt day r in a month, one OR-clause selects records whose
manufacturer awareness date a satisfies the bucket condition relative to r:
  gt30  : a <= r-31      (lag >= 31 days)
  gt180 : a <= r-181     (lag >= 181 days)
  neg   : a >= r+1       (awareness date after FDA receipt: invalid)
One request per (month, bucket); count=date_received returns per-day counts.
"""
import datetime as dt, calendar, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fdaq import q

E = 'device/event'
def f(d): return d.strftime('%Y%m%d')

def month_days(y, m):
    n = calendar.monthrange(y, m)[1]
    return [dt.date(y, m, d) for d in range(1, n + 1)]

def clause(r, bucket):
    """bucket: 'gtN' = lag > N days (awareness <= r-(N+1)); 'neg' = awareness after receipt."""
    if bucket == 'neg':
        rng = '[%s TO *]' % f(r + dt.timedelta(days=1))
    elif bucket.startswith('gt'):
        rng = '[* TO %s]' % f(r - dt.timedelta(days=int(bucket[2:]) + 1))
    else:
        raise ValueError(bucket)
    return '(date_received:%s AND date_manufacturer_received:%s)' % (f(r), rng)

def month_bucket(y, m, bucket, base, count='date_received'):
    """Returns list of {time|term,count}. base = extra filter string."""
    ors = ' OR '.join(clause(r, bucket) for r in month_days(y, m))
    s = '%s AND (%s)' % (base, ors)
    d = q(E, search=s, count=count)
    return d.get('results', [])

def month_bucket_total(y, m, bucket, base):
    return sum(x['count'] for x in month_bucket(y, m, bucket, base))

def span_bucket(days, bucket, base, count='date_received'):
    ors = ' OR '.join(clause(r, bucket) for r in days)
    d = q(E, search='%s AND (%s)' % (base, ors), count=count)
    return d.get('results', [])

def quarter_days(y, qn):
    out = []
    for m in range(3 * qn - 2, 3 * qn + 1): out += month_days(y, m)
    return out

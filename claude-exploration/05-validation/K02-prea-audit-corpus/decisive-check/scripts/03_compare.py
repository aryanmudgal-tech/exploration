#!/usr/bin/env python3
"""Compare audit-report allegation counts with the agency's own by-facility counts.

Usage: python3 -I 03_compare.py PAIRS_JSON OUT_DIR

Writes OUT_DIR/results.json (aggregates) and two row files without names, audit numbers or exact dates:
OUT_DIR/pairs_numbered.csv and OUT_DIR/range_numbered.csv (the README shows both as tables). Prints a readable summary.
Standard library only; no random numbers are used except a fixed seed that shuffles the row order.

Rules fixed before the results were looked at:
  * audit figure  = the "Total" row of the report's allegation table, as typed
  * difference    = (audit - agency) / agency; two zeros count as exact; agency 0 and audit above 0 counts as
                    "more than half" and is also reported separately
  * window effect = if the audit had simply counted the agency's own records over its own 12 months, and each
                    recorded allegation were equally likely to fall on any day of its year, the audit figure would be
                    Binomial(C_y, share of year y inside the window) + the same for the other year the window touches.
                    Where that other year is not published, its part is Poisson with the main year's rate.
                    The distribution is computed exactly, so there is no simulation error.

Pass mark, written down after Illinois and Georgia had been compared and before any South Carolina audit report was
downloaded: at least half of the pairs within 25 percent or within one allegation, and the summed counts within 15 percent.
"""
import csv, datetime as dt, json, math, os, random, sys

pairs = json.load(open(sys.argv[1]))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
RES = {}


# ---------- helpers
def binom_pmf(n, p):
    if n == 0 or p <= 0:
        return [1.0]
    if p >= 1:
        return [0.0] * n + [1.0]
    return [math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log(1 - p)) for k in range(n + 1)]


def pois_pmf(l):
    if l <= 0:
        return [1.0]
    m = int(l + 10 * math.sqrt(l) + 12)
    return [math.exp(-l + k * math.log(l) - math.lgamma(k + 1)) for k in range(m + 1)]


def conv(a, b):
    o = [0.0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                o[i + j] += x * y
    return o


def days_in(y):
    return 366 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 365


def band(a, g):
    """returns the finest band a pair reaches"""
    if a == g:
        return 'exact'
    if g == 0:
        return 'over50'
    d = abs(a - g) / g
    return 'w10' if d <= 0.10 else 'w25' if d <= 0.25 else 'w50' if d <= 0.50 else 'over50'


def window(p, shift=0):
    s = dt.date.fromisoformat(p['onsite_start']) - dt.timedelta(shift)
    try:
        a = s.replace(year=s.year - 1)
    except ValueError:
        a = s.replace(year=s.year - 1, day=28)
    b = s - dt.timedelta(1)
    o = {}
    for y in range(a.year, b.year + 1):
        lo, hi = max(a, dt.date(y, 1, 1)), min(b, dt.date(y, 12, 31))
        if hi >= lo:
            o[y] = (hi - lo).days + 1
    return o


# ---------- measures: (audit value, agency value for a year)
def A(p, m):
    a = p['audit']
    t, h = a['abuse_typed'], a['harass_typed']
    return {'abuse': t, 'harass': h, 'both': t + h, 'ii_abuse': a['ii_abuse'], 'si_abuse': a['si_abuse'], 'ii_harass': a['ii_harass'],
            'si_harass': a['si_harass'], 'ii_both': a['ii_abuse'] + a['ii_harass'], 'si_both': a['si_abuse'] + a['si_harass']}[m]


def G(p, m, y):
    g = p['agency'].get(str(y))
    if g is None:
        return None
    if 'closed_all' in g:
        return g['closed_all'] if m == 'both' else None
    if 'ii_both' in g:
        return {'both': g['ii_both'] + g['si_both'], 'ii_both': g['ii_both'], 'si_both': g['si_both']}.get(m)
    d = dict(ii_abuse=g['ii_abuse'], si_abuse=g['si_abuse'], ii_harass=g['ii_harass'], si_harass=g['si_harass'])
    d.update(abuse=d['ii_abuse'] + d['si_abuse'], harass=d['ii_harass'] + d['si_harass'], ii_both=d['ii_abuse'] + d['ii_harass'], si_both=d['si_abuse'] + d['si_harass'])
    d['both'] = d['abuse'] + d['harass']
    return d[m]


def model(p, m):
    """exact distribution of the audit figure if only the window differed"""
    w, pmf = window(p), [1.0]
    main = G(p, m, p['year'])
    for y, n in w.items():
        c = G(p, m, y)
        pmf = conv(pmf, binom_pmf(c, n / days_in(y)) if c is not None else pois_pmf(main * n / 365.0))
    return pmf


def sumdist(ps):
    """distribution of the number of successes with unequal probabilities: returns mean and central 95% range"""
    d = [1.0]
    for q in ps:
        d = conv(d, [1 - q, q])
    c, lo, hi = 0.0, None, None
    for k, x in enumerate(d):
        c += x
        if lo is None and c >= 0.025:
            lo = k
        if hi is None and c >= 0.975:
            hi = k
    return sum(ps), lo, hi


def pearson(x, y):
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sx, sy = math.sqrt(sum((a - mx) ** 2 for a in x)), math.sqrt(sum((b - my) ** 2 for b in y))
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else None


def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def compare(ps, m, label):
    rows = [(A(p, m), G(p, m, p['year']), p) for p in ps]
    rows = [r for r in rows if r[0] is not None and r[1] is not None]
    n = len(rows)
    b = [band(a, g) for a, g, _ in rows]
    diffs = [a - g for a, g, _ in rows]
    cum = {'exact': b.count('exact'), 'within10': sum(x in ('exact', 'w10') for x in b), 'within25': sum(x in ('exact', 'w10', 'w25') for x in b),
           '25to50': b.count('w50'), 'over50': b.count('over50')}
    ov = [(a, g) for (a, g, _), x in zip(rows, b) if x == 'over50']
    ex = {k: [] for k in ('exact', 'within10', 'within25', 'over50', 'within1', 'within3')}
    outside, mad_exp = 0, 0.0
    for a, g, p in rows:
        f = model(p, m)
        pr = {'exact': 0.0, 'w10': 0.0, 'w25': 0.0, 'w50': 0.0, 'over50': 0.0}
        w1 = w3 = 0.0
        for k, x in enumerate(f):
            pr[band(k, g)] += x
            w1 += x * (abs(k - g) <= 1)
            w3 += x * (abs(k - g) <= 3)
            mad_exp += x * abs(k - g)
        ex['exact'].append(pr['exact']); ex['within10'].append(pr['exact'] + pr['w10']); ex['within25'].append(pr['exact'] + pr['w10'] + pr['w25'])
        ex['over50'].append(pr['over50']); ex['within1'].append(w1); ex['within3'].append(w3)
        lo = sum(f[:a + 1]); hi = sum(f[a:])
        if min(lo, hi) < 0.025:
            outside += 1
    close = sum(x in ('exact', 'w10', 'w25') or abs(d) <= 1 for x, d in zip(b, diffs))
    sa, sg = sum(a for a, _, _ in rows), sum(g for _, g, _ in rows)
    r = dict(n=n, observed=cum, within25_or_one_allegation=close, sums_differ_by_pct=round(100 * (sa - sg) / sg, 1), meets_pass_mark=2 * close >= n and abs(sa - sg) <= 0.15 * sg, within1=sum(abs(d) <= 1 for d in diffs), within2=sum(abs(d) <= 2 for d in diffs), within3=sum(abs(d) <= 3 for d in diffs),
             audit_higher=sum(d > 0 for d in diffs), audit_lower=sum(d < 0 for d in diffs), over50_audit_higher=sum(a > g for a, g in ov), over50_audit_lower=sum(a < g for a, g in ov),
             over50_agency_zero=sum(g == 0 for a, g in ov), over50_max_abs_diff=max([abs(a - g) for a, g in ov] or [0]),
             sum_audit=sum(a for a, _, _ in rows), sum_agency=sum(g for _, g, _ in rows), mean_abs_diff=round(sum(map(abs, diffs)) / n, 2), mean_abs_diff_window_only=round(mad_exp / n, 2),
             median_abs_diff=sorted(map(abs, diffs))[n // 2] if n % 2 else sum(sorted(map(abs, diffs))[n // 2 - 1:n // 2 + 1]) / 2,
             pearson=pearson([a for a, _, _ in rows], [g for _, g, _ in rows]), spearman=pearson(ranks([a for a, _, _ in rows]), ranks([g for _, g, _ in rows])),
             window_only_expected={k: [round(x, 1) if i == 0 else x for i, x in enumerate(sumdist(v))] for k, v in ex.items()},
             outside_window_only_95pct=outside)
    RES.setdefault('fair', {})['%s | %s' % (label, m)] = r
    o, e = cum, r['window_only_expected']
    print('%-34s close or within one %2d of %2d, sums differ %+.1f%%, meets the mark: %s' % (label, close, n, r['sums_differ_by_pct'], r['meets_pass_mark']))
    print('%-34s %-9s n=%2d  exact %2d (%.0f, %d-%d) | <=10%% %2d (%.0f, %d-%d) | <=25%% %2d (%.0f, %d-%d) | >50%% %2d (%.0f, %d-%d) [audit higher %d, lower %d, agency zero %d, largest gap %d] | within 1: %d, 3: %d | sums %d vs %d | mean gap %.1f (window alone %.1f) | r=%s rho=%s | outside window-only 95%%: %d'
          % (label, m, n, o['exact'], *e['exact'], o['within10'], *e['within10'], o['within25'], *e['within25'], o['over50'], *e['over50'],
             r['over50_audit_higher'], r['over50_audit_lower'], r['over50_agency_zero'], r['over50_max_abs_diff'], r['within1'], r['within3'], r['sum_audit'], r['sum_agency'], r['mean_abs_diff'], r['mean_abs_diff_window_only'],
             None if r['pearson'] is None else round(r['pearson'], 3), None if r['spearman'] is None else round(r['spearman'], 3), outside))
    return r


fair = [p for p in pairs if p['kind'] == 'fair']
own = lambda st: [p for p in fair if p['state'] == st and p['operator'] == 'own']
ILo, GAo, SCo, GAc, PAo, NYo = own('IL'), own('GA'), own('SC'), [p for p in fair if p['operator'] == 'contract'], own('PA'), own('NY')
ALL3 = ILo + GAo + SCo   # state-run prisons in the three states that publish sexual abuse separately
T3 = 'IL+GA+SC state-run'

print('Numbers in brackets: expected count, and 95% range, if the only difference were the months the two records do not share.\n')
print('--- MAIN: sexual abuse allegations, state-run facilities')
compare(ALL3, 'abuse', T3)
compare(ILo + GAo, 'abuse', 'IL+GA state-run (first look)'); compare(SCo, 'abuse', 'SC (added after rules fixed)')
compare(ILo, 'abuse', 'IL'); compare(GAo, 'abuse', 'GA state-run'); compare(GAc, 'abuse', 'GA private and county')
compare(ALL3 + GAc, 'abuse', 'IL+GA+SC, every operator')
big = [p for p in ALL3 if G(p, 'abuse', p['year']) >= 5]
small = [p for p in ALL3 if G(p, 'abuse', p['year']) < 5]
compare(big, 'abuse', T3 + ', count >= 5'); compare(small, 'abuse', T3 + ', count < 5')
print('\n--- abuse and harassment together')
for l, s in ((T3, ALL3), ('IL', ILo), ('GA state-run', GAo), ('SC', SCo), ('PA', PAo), ('NY (closed cases)', NYo)):
    compare(s, 'both', l)
print('\n--- by type')
for m in ('ii_abuse', 'si_abuse', 'harass', 'ii_harass', 'si_harass'):
    compare(ALL3, m, T3)
for m in ('ii_both', 'si_both'):
    compare(PAo, m, 'PA')

# ---------- every fair pair, each on the closest measure its agency publishes (abuse for IL, GA, SC; abuse + harassment for PA, NY)
print('\n--- every fair pair on the closest measure published')
ev = [(A(p, m), G(p, m, p['year'])) for p in fair for m in ['abuse' if p['state'] in ('IL', 'GA', 'SC') else 'both']]
eb = [band(a, g) for a, g in ev]
RES['every_fair_pair'] = dict(n=len(ev), exact=eb.count('exact'), within10=sum(x in ('exact', 'w10') for x in eb), within25=sum(x in ('exact', 'w10', 'w25') for x in eb), from25to50=eb.count('w50'), over50=eb.count('over50'),
                             over50_audit_higher=sum(a > g for (a, g), x in zip(ev, eb) if x == 'over50'), over50_audit_lower=sum(a < g for (a, g), x in zip(ev, eb) if x == 'over50'),
                             within1=sum(abs(a - g) <= 1 for a, g in ev), audit_higher=sum(a > g for a, g in ev), audit_lower=sum(a < g for a, g in ev))
print(RES['every_fair_pair'])

# ---------- does the audit follow the right year, or only the size of the prison?
print('\n--- does the audit figure follow the matching year rather than an adjoining one? (sexual abuse, or both for PA)')
RES['year_test'] = {}
for l, s, m in ((T3, ALL3, 'abuse'), ('IL', ILo, 'abuse'), ('GA state-run', GAo, 'abuse'), ('SC', SCo, 'abuse'), ('PA', PAo, 'both')):
    c = t = o = 0
    near, far = 0.0, 0.0
    k = 0
    for p in s:
        for y in (p['year'] - 1, p['year'] + 1):
            g2 = G(p, m, y)
            g = G(p, m, p['year'])
            if g2 is None or g2 == g:
                continue
            a = A(p, m)
            d1, d2 = abs(a - g), abs(a - g2)
            k += 1
            near += d1; far += d2
            c += d1 < d2; t += d1 == d2; o += d1 > d2
    RES['year_test'][l] = dict(comparisons=k, closer_to_matching_year=c, tie=t, closer_to_other_year=o, mean_gap_matching=round(near / k, 2), mean_gap_other=round(far / k, 2))
    print(l, m, RES['year_test'][l])

# ---------- which 12 months fit best?
print('\n--- where the 12-month window best ends, in days before the first onsite day (mean absolute gap to the day-weighted agency figure)')
RES['window_shift'] = {}
for l, s, m in ((T3, ALL3, 'abuse'), ('IL', ILo, 'abuse'), ('GA state-run', GAo, 'abuse'), ('SC', SCo, 'abuse'), (T3, ALL3, 'both'), ('PA', PAo, 'both')):
    r = {}
    for sh in (0, 15, 30, 45, 60, 75, 90, 120, 150, 180):
        e, n = 0.0, 0
        for p in s:
            w = window(p, sh)
            if any(G(p, m, y) is None for y in w):
                continue
            n += 1
            e += abs(A(p, m) - sum(G(p, m, y) * d / days_in(y) for y, d in w.items()))
        r[sh] = (n, round(e / n, 2) if n else None)
    RES['window_shift']['%s | %s' % (l, m)] = r
    print(l, m, {k: v[1] for k, v in r.items()}, 'pairs with both years published', {k: v[0] for k, v in r.items()})

# ---------- closeness by overlap
print('\n--- closeness by months of overlap (sexual abuse, %s)' % T3)
RES['by_overlap'] = {}
for lo, hi in ((274, 304), (305, 334), (335, 366)):
    s = [p for p in ALL3 if lo <= p['overlap_days'][str(p['year'])] <= hi]
    d = [abs(A(p, 'abuse') - G(p, 'abuse', p['year'])) for p in s]
    tot = sum(G(p, 'abuse', p['year']) for p in s)
    RES['by_overlap']['%d-%d days' % (lo, hi)] = dict(n=len(s), sum_abs_gap=sum(d), sum_agency=tot, gap_per_100=round(100 * sum(d) / tot, 1))
    print(lo, hi, RES['by_overlap']['%d-%d days' % (lo, hi)])

# ---------- Georgia: "not PREA" cases
print('\n--- Georgia: with and without cases the agency later classed as not PREA (sexual abuse)')
g1 = g2 = 0
s1 = s2 = 0
for p in GAo:
    g = p['agency'][str(p['year'])]
    a = A(p, 'abuse')
    w = g['ii_abuse'] + g['si_abuse']
    wo = w - g['notprea_ii_abuse'] - g['notprea_si_abuse']
    s1 += abs(a - w); s2 += abs(a - wo)
    g1 += a == w; g2 += a == wo
RES['georgia_not_prea'] = dict(sum_abs_gap_all=s1, sum_abs_gap_without_not_prea=s2, exact_all=g1, exact_without=g2)
print(RES['georgia_not_prea'])

# ---------- reports whose own table does not add up
print('\n--- pairs whose audit table has a Total row that is not the sum of its rows (sexual abuse)')
fl = [p for p in ALL3 + GAc if p['flags'][0] != 'ok']
gap = [abs(A(p, 'abuse') - G(p, 'abuse', p['year'])) for p in fl]
RES['bad_arithmetic'] = dict(pairs=len(fl), of=len(ALL3 + GAc), typed_total_equals_agency=gap.count(0), typed_total_within_two_of_agency=sum(d <= 2 for d in gap), largest_gap=max(gap))
print(RES['bad_arithmetic'], [(A(p, 'abuse'), G(p, 'abuse', p['year'])) for p in fl])

# ---------- range test for the other audits
print('\n--- range test: audit figure between the two adjoining years (inclusive)')
RES['range'] = {}
for l, st, op, m in (('IL', 'IL', 'own', 'abuse'), ('GA state-run', 'GA', 'own', 'abuse'), ('GA private and county', 'GA', 'contract', 'abuse'), ('SC', 'SC', 'own', 'abuse'), ('IL', 'IL', 'own', 'both'), ('GA state-run', 'GA', 'own', 'both'), ('SC', 'SC', 'own', 'both'), ('PA', 'PA', 'own', 'both'), ('NY (closed cases)', 'NY', 'own', 'both')):
    s = [p for p in pairs if p['kind'] == 'range' and p['state'] == st and p['operator'] == op]
    inside, below, above, near1, exp = 0, 0, 0, 0, []
    for p in s:
        ys = [y for y in window(p)]
        lo, hi = min(G(p, m, y) for y in ys), max(G(p, m, y) for y in ys)
        a = A(p, m)
        inside += lo <= a <= hi; below += a < lo; above += a > hi; near1 += lo - 1 <= a <= hi + 1
        f = model(p, m)
        exp.append(sum(x for k, x in enumerate(f) if lo <= k <= hi))
    e = sumdist(exp)
    RES['range']['%s | %s' % (l, m)] = dict(n=len(s), inside=inside, below=below, above=above, inside_or_one_off=near1, expected_inside_window_only=[round(e[0], 1), e[1], e[2]])
    print(l, m, RES['range']['%s | %s' % (l, m)])

json.dump(RES, open(os.path.join(out, 'results.json'), 'w'), indent=1)

# ---------- numbered rows without names
rnd = random.Random(20261221)
order = {'IL': 0, 'GA': 1, 'SC': 2, 'PA': 3, 'NY': 4}
def rows_for(kind):
    s = [p for p in pairs if p['kind'] == kind]
    rnd.shuffle(s)
    return sorted(s, key=lambda p: (order[p['state']], p['operator'] != 'own', p['year']))
with open(os.path.join(out, 'pairs_numbered.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['row', 'state', 'run_by', 'agency_year', 'months_shared', 'measure', 'audit_inmate_on_inmate', 'agency_inmate_on_inmate', 'audit_staff_on_inmate', 'agency_staff_on_inmate',
                'audit_total_as_typed', 'agency_total', 'difference', 'band', 'audit_harassment_total', 'agency_harassment_total'])
    names = {'exact': 'exact', 'w10': 'within 10%', 'w25': 'within 25%', 'w50': '25% to 50%', 'over50': 'more than half'}
    for i, p in enumerate(rows_for('fair'), 1):
        y = p['year']
        mo = int(p['overlap_days'][str(y)] / 30.44)
        run = 'state' if p['operator'] == 'own' else 'private or county'
        if p['state'] in ('IL', 'GA', 'SC'):
            a, g = A(p, 'abuse'), G(p, 'abuse', y)
            w.writerow([i, p['state'], run, y, mo, 'sexual abuse', A(p, 'ii_abuse'), G(p, 'ii_abuse', y), A(p, 'si_abuse'), G(p, 'si_abuse', y), a, g, a - g, names[band(a, g)], A(p, 'harass'), G(p, 'harass', y)])
        else:
            a, g = A(p, 'both'), G(p, 'both', y)
            w.writerow([i, p['state'], run, y, mo, 'abuse and harassment' + (' (closed cases)' if p['state'] == 'NY' else ''), A(p, 'ii_both'), G(p, 'ii_both', y) if p['state'] == 'PA' else '', A(p, 'si_both'), G(p, 'si_both', y) if p['state'] == 'PA' else '', a, g, a - g, names[band(a, g)], '', ''])
with open(os.path.join(out, 'range_numbered.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['row', 'state', 'run_by', 'measure', 'audit_figure', 'agency_earlier_year', 'agency_later_year', 'result'])
    for i, p in enumerate(rows_for('range'), 1):
        m = 'abuse' if p['state'] in ('IL', 'GA', 'SC') else 'both'
        ys = sorted(window(p))
        a, g1, g2 = A(p, m), G(p, m, ys[0]), G(p, m, ys[1])
        w.writerow([i, p['state'], 'state' if p['operator'] == 'own' else 'private or county', 'sexual abuse' if m == 'abuse' else 'abuse and harassment' + (' (closed cases)' if p['state'] == 'NY' else ''), a, g1, g2,
                    'inside' if min(g1, g2) <= a <= max(g1, g2) else 'below' if a < min(g1, g2) else 'above'])

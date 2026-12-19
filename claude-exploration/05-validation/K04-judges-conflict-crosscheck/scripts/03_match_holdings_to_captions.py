#!/usr/bin/env python3
"""Holdings-to-caption match on a byte-range sample of CourtListener dockets. Aggregates only.
Usage: python3 -I 03_match_holdings_to_captions.py DL_DIR OUT_DIR [--show N]
  --show N prints N random strict matches to the terminal for hand review (never written to OUT_DIR).
Inputs: CourtListener bulk snapshot 2026-09-30 (disclosures, investments, positions, courts),
        DL_DIR/dockets_sample.tsv + dockets_sample_stats.json from 02_sample_dockets.py,
        DL_DIR/sp500_wikitext.json (Wikipedia "List of S&P 500 companies", section 1, fetched 2026-12-18).
Definitions are in README.md. No judge names, case names or company-judge pairs are written.
"""
import bz2, csv, io, json, re, sys, collections, random, os
csv.field_size_limit(10**9)
dl, out = sys.argv[1], sys.argv[2]
SHOW = int(sys.argv[sys.argv.index("--show") + 1]) if "--show" in sys.argv else 0
SNAP = "2026-09-30"; YEARS = range(2011, 2020)

def rows(name):
    f = io.TextIOWrapper(bz2.open(f"{dl}/{name}-{SNAP}.csv.bz2", "rb"), encoding="utf-8", newline="")
    return csv.DictReader(f, quotechar='"', escapechar="\\", doublequote=False)

def norm(s):
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[.'\u2019]", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

SUFFIX = {"inc","incorporated","corp","corporation","co","company","companies","plc","ltd","limited","holdings","holding","group","nv","sa","ag","se","lp","the"}
def core(name):
    t = norm(re.sub(r"\(.*?\)", "", name)).split()
    t = [x for x in t if not re.fullmatch(r"class|cl", x)]
    if t and t[0] == "the": t = t[1:]
    while len(t) > 1 and (t[-1] in SUFFIX or t[-1] == "and" or re.fullmatch(r"[abc]", t[-1])): t = t[:-1]
    return " ".join(t)

# ---------- issuer universe ----------
wt = json.load(open(f"{dl}/sp500_wikitext.json"))["parse"]["wikitext"]["*"]
issuers = {}   # ticker -> dict(name, sector, phrases=set)
for blk in wt.split("\n|-")[2:]:
    cells = [c.strip() for c in re.split(r"\n\|\|?", blk) if c.strip()]
    if len(cells) < 3: continue
    m = re.search(r"\|([A-Z.]+)\}\}", cells[0])
    if not m: continue
    tk = m.group(1)
    nm = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", cells[1])
    issuers[tk] = {"name": nm, "sector": cells[2], "phrases": {core(nm)}}
n_sp500 = len(issuers)
# hand-added former constituents active 2011-2019 (not on the 2026 list) -- analyst-curated, see README
FORMER = {"MON":("Monsanto","Materials"),"AET":("Aetna","Health Care"),"TWX":("Time Warner","Communication Services"),
 "AGN":("Allergan","Health Care"),"CELG":("Celgene","Health Care"),"S":("Sprint","Communication Services"),
 "TWTR":("Twitter","Communication Services"),"APC":("Anadarko Petroleum","Energy"),"ESRX":("Express Scripts","Health Care"),
 "XRX":("Xerox","Information Technology"),"AA":("Alcoa","Materials"),"CTL":("CenturyLink","Communication Services"),
 "M":("Macy's","Consumer Discretionary"),"JCP":("J. C. Penney","Consumer Discretionary"),"KSS":("Kohl's","Consumer Discretionary"),
 "UTX":("United Technologies","Industrials"),"RTN":("Raytheon","Industrials"),"STI":("SunTrust","Financials"),"BBT":("BB&T","Financials"),
 "WBA":("Walgreens Boots Alliance","Consumer Staples"),"DD":("DuPont","Materials"),"DOWX":("Dow Chemical","Materials"),
 "MRO":("Marathon Oil","Energy"),"YHOO":("Yahoo","Information Technology"),"EMC":("EMC Corporation","Information Technology")}
for tk,(nm,sec) in FORMER.items():
    if tk not in issuers: issuers[tk] = {"name": nm, "sector": sec, "phrases": {core(nm)}}
# aliases: phrase -> (ticker, is_subsidiary_or_brand)
ALIAS = {"google":("GOOGL",0),"facebook":("META",0),"jp morgan":("JPM",0),"jpmorgan":("JPM",0),"j p morgan":("JPM",0),"jp morgan chase":("JPM",0),
 "chase bank":("JPM",1),"citibank":("C",1),"exxonmobil":("XOM",0),"exxon mobil":("XOM",0),"exxon":("XOM",0),"wal mart":("WMT",0),"walmart":("WMT",0),
 "amazoncom":("AMZN",0),"amazon com":("AMZN",0),"amazon":("AMZN",0),"proctor and gamble":("PG",0),"international business machines":("IBM",0),"ibm":("IBM",0),
 "disney":("DIS",0),"walt disney":("DIS",0),"united parcel service":("UPS",0),"federal express":("FDX",1),"merrill lynch":("BAC",1),"us bank":("USB",1),
 "anthem":("ELV",0),"united healthcare":("UNH",1),"unitedhealthcare":("UNH",1),"walgreens":("WBA",0),"walgreen":("WBA",0),"dupont":("DD",0),
 "ei du pont de nemours":("DD",0),"macys":("M",0),"kohls":("KSS",0),"jc penney":("JCP",0),"mcdonalds":("MCD",0),"lowes":("LOW",0),
 "cvs":("CVS",0),"cvs pharmacy":("CVS",1),"ethicon":("JNJ",1),"geico":("BRK.B",1),"wells fargo bank":("WFC",1),"general electric":("GE",0),
 "verizon":("VZ",0),"comcast":("CMCSA",0),"att":("T",0),"at and t":("T",0),"bank of america":("BAC",0),"wells fargo":("WFC",0),"citigroup":("C",0)}
sub_alias = set()
for ph,(tk,sub) in ALIAS.items():
    if tk in issuers:
        issuers[tk]["phrases"].add(ph)
        if sub: sub_alias.add(ph)
# drop unusable cores
STOPCORE = {"", "news", "match", "block", "pool", "fox", "ge", "on", "ball", "gap", "target", "southern", "williams", "waters", "ross", "dover",
            "principal", "progressive", "public storage", "first solar", "universal health", "global payments", "discover", "carnival",
            "international paper", "general mills", "lincoln national", "republic services", "state street", "invesco", "franklin resources"}
dictwords = set()
for p in ("/usr/share/dict/words", "/usr/share/dict/propernames"):
    if os.path.exists(p): dictwords |= {w.strip().lower() for w in open(p, errors="replace")}
phrase2tk = {}
for tk, d in issuers.items():
    for ph in list(d["phrases"]):
        if ph in STOPCORE or len(ph) < 3: d["phrases"].discard(ph); continue
        phrase2tk[ph] = tk
amb = {ph for ph in phrase2tk if " " not in ph and (ph in dictwords or len(ph) < 6)}
first = collections.defaultdict(list)
for ph in phrase2tk: first[ph.split()[0]].append(ph.split())
tick_ok = {tk.replace(".", ""): tk for tk in issuers if len(tk.replace(".", "")) >= 3}
tick_any = {tk.replace(".", "").lower(): tk for tk in issuers}

fin = {tk for tk, d in issuers.items() if d["sector"].startswith("Financ")}

def find(tokens):
    """yield (phrase, start, end) whole-token phrase matches, longest first at each start"""
    i = 0; n = len(tokens)
    while i < n:
        best = None
        for cand in first.get(tokens[i], ()):
            L = len(cand)
            if tokens[i:i+L] == cand and (best is None or L > len(best)): best = cand
        if best: yield " ".join(best), i, i + len(best); i += len(best)
        else: i += 1

EQ_CUE = {"stock","stocks","common","com","shares","shs","corp","corporation","inc","co","company","plc","adr","call","put","option","options","ord","ltd","nv"}
FUND = {"fund","funds","fd","fds","etf","index","idx","portfolio","mutual","ishares","spdr","mm","mmf","mmkt","annuity","annuities","529","tips"}
ACCT = {"account","accounts","acct","accts","checking","savings","cd","cds","certificate","certificates","deposit","deposits","cash","sweep","loan","mortgage","money"}
WRAP = {"ira","roth","401k","brokerage","custodian","sep","keogh","managed","advisors","wealth","hsa","trust","retirement","pension"}
BOND = {"bond","bonds","note","notes","nt","nts","debenture","debentures","due","muni","municipal","maturity","matures","coupon","sr","senior","debt"}
INS = {"insurance","ins","policy","policies","life","whole","universal","term"}
CORP_CUE = SUFFIX | {"llc","na","bank","usa","stores","na.","national","motor","motors","pharmaceuticals","services","financial","wireless","mobility","mortgage","insurance","credit","capital","securities","home","products","america","us","international","technologies","systems","energy","healthcare","health","medical"}
PARTY_START = {"", "v", "vs", "the", "and", "re", "against"}
PARENT_NEXT = SUFFIX | {"and","et","al","v","vs","securities","derivative","shareholder","stockholder","erisa","litigation","sec"}

def classify_holding(desc_raw):
    """return list of (ticker, cls) with cls in equity_explicit|bare|fund|account|bond|insurance"""
    t = norm(desc_raw).split(); res = []
    tks = set(t)
    for m in re.finditer(r"\(([A-Z]{1,5})\)", desc_raw):          # (TICKER)
        if m.group(1).lower() in tick_any: res.append((tick_any[m.group(1).lower()], "equity_explicit"))
    raw = desc_raw.strip()
    if re.fullmatch(r"[A-Z]{3,5}", raw) and raw in tick_ok: res.append((tick_ok[raw], "equity_explicit"))
    for ph, i, j in find(t):
        tk = phrase2tk[ph]; rest = set(t[:i] + t[j:])
        if ph in amb and not (len(t) == j - i or (j < len(t) and t[j] in EQ_CUE)): continue
        cls = None
        if re.search(r"\d(\.\d+)?\s?%", desc_raw) and rest & BOND: cls = "bond"
        if cls is None:                                   # nearest cue in the 3 tokens after the name wins
            for w in t[j:j + 3]:
                if w in FUND: cls = "fund"
                elif w in ACCT: cls = "account"
                elif w in BOND: cls = "bond"
                elif w in INS: cls = "insurance"
                elif w in EQ_CUE: cls = "equity_explicit"
                if cls: break
        if cls is None:                                   # otherwise use cues anywhere in the description
            if rest & FUND: cls = "fund"
            elif rest & BOND: cls = "bond"
            elif rest & INS: cls = "insurance"
            elif rest & ACCT: cls = "account"
            elif rest & EQ_CUE: cls = "equity_explicit"
            elif rest & WRAP and tk in fin: cls = "account"   # e.g. a brokerage or IRA held at a financial firm
            else: cls = "bare"
        res.append((tk, cls))
    return res

# ---------- people: district judges ----------
fd = {r["id"] for r in rows("courts") if r["jurisdiction"] == "FD"}
pos = collections.defaultdict(list)
for r in rows("people-db-positions"):
    if r["court_id"] in fd and r["position_type"] in ("jud", "c-jud"):
        pos[r["person_id"]].append((r["date_start"][:4] or "0000", r["date_termination"][:4] or "9999"))
def district_judge_in(pid, y): return any(int(a) <= y <= int(b) for a, b in pos.get(pid, ()))

# ---------- disclosures and holdings ----------
disc = {}; filers = collections.defaultdict(set)
for d in rows("financial-disclosures"):
    y = int(d["year"]); disc[d["id"]] = (y, d["person_id"]); filers[y].add(d["person_id"])
RANK = {"equity_explicit": 5, "bare": 4, "account": 3, "insurance": 2, "bond": 1, "fund": 0}
hold = {}            # (person, year, ticker) -> (best class, held_at_year_end)
inv_rows = collections.Counter(); cls_rows = collections.Counter(); has_inv = collections.defaultdict(set)
for r in rows("financial-disclosure-investments"):
    y, pid = disc[r["financial_disclosure_id"]]
    if y not in YEARS and y != 2020: continue
    inv_rows[y] += 1; has_inv[y].add(pid)
    if r["redacted"] == "t": cls_rows[(y, "redacted_row")] += 1
    for tk, cls in classify_holding(r["description"]):
        cls_rows[(y, cls)] += 1
        k = (pid, y, tk); held = r["gross_value_code"] not in ("", "-1")
        old = hold.get(k)
        if old is None or RANK[cls] > RANK[old[0]] or (RANK[cls] == RANK[old[0]] and held and not old[1]): hold[k] = (cls, held or (old[1] if old and RANK[cls] == RANK[old[0]] else False))
def strict_hold(tk, cls): return cls == "equity_explicit" or (cls == "bare" and tk not in fin)

# holdings-side table (full data, not a sample)
hs = []
for y in list(YEARS) + [2020]:
    dj = {p for p in filers[y] if district_judge_in(p, y)}
    dj_inv = dj & has_inv[y]
    any_match = {p for (p, yy, tk) in hold if yy == y}
    strict = {p for (p, yy, tk), (c, h) in hold.items() if yy == y and strict_hold(tk, c)}
    npairs = sum(1 for (p, yy, tk), (c, h) in hold.items() if yy == y and p in dj and strict_hold(tk, c))
    hs.append({"report_year": y, "filers": len(filers[y]), "filers_with_investment_rows": len(has_inv[y]),
               "district_judge_filers": len(dj), "district_judge_filers_with_investment_rows": len(dj_inv),
               "district_judges_any_issuer_name_match": len(dj & any_match), "district_judges_strict_equity_match": len(dj & strict),
               "share_district_judges_with_strict_equity": round(len(dj & strict) / max(1, len(dj_inv)), 4),
               "strict_judge_issuer_pairs_district_judges": npairs})
with open(f"{out}/holdings_side_by_year.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(hs[0])); w.writeheader(); w.writerows(hs)

# ---------- dockets sample ----------
st = json.load(open(f"{dl}/dockets_sample_stats.json")); frac = st["byte_fraction_decoded"]
byjy = collections.defaultdict(dict)  # (person, year) -> ticker -> (cls, held)
for (p, y, tk), v in hold.items(): byjy[(p, y)][tk] = v
funnel = collections.Counter(); dstat = collections.Counter(); per_year = collections.defaultdict(collections.Counter)
examples = []; judges_hit = collections.defaultdict(set); issuer_hits = collections.Counter(); nos_hits = collections.Counter()
short_term = collections.Counter(); seen = set()
chunk_cases = collections.Counter(); chunk_strict = collections.Counter(); judge_strict = collections.Counter(); court_strict = collections.Counter()
with open(f"{dl}/dockets_sample.tsv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["id"] in seen: dstat["duplicate_ids_skipped"] += 1; continue
        seen.add(r["id"])
        dstat["fd_rows"] += 1
        y = r["date_filed"][:4]
        if not y.isdigit(): dstat["fd_no_date_filed"] += 1; continue
        y = int(y)
        civ = "-cv-" in r["docket_number"].lower()
        if y in (2016, 2017, 2018, 2019):
            dstat[f"fd_filed_{y}"] += 1
            if civ:
                dstat[f"fd_civil_filed_{y}"] += 1
                if r["assigned_to_id"]: dstat[f"fd_civil_filed_{y}_with_assigned_id"] += 1
                elif r["assigned_to_str"]: dstat[f"fd_civil_filed_{y}_assigned_str_only"] += 1
        if y not in YEARS or not civ or not r["assigned_to_id"]: continue
        pid = r["assigned_to_id"]
        dstat["civil_2011_2019_with_assigned_id"] += 1
        if pid not in filers[y]: dstat["civil_assigned_judge_no_disclosure_that_year"] += 1; continue
        dstat["civil_assigned_judge_has_disclosure_that_year"] += 1
        chunk_cases[r["chunk"]] += 1
        per_year[y]["cases_judge_has_disclosure"] += 1
        if not district_judge_in(pid, y): dstat["civil_cases_assigned_filer_not_in_district_judge_denominator"] += 1
        H = byjy.get((pid, y))
        if not H: continue
        t = norm(r["case_name"]).split()
        hits = []
        for ph, i, j in find(t):
            tk = phrase2tk[ph]
            if tk not in H: continue
            nxt = t[j] if j < len(t) else ""
            prev = t[i - 1] if i > 0 else ""
            party_start = prev in PARTY_START          # phrase must begin a party name
            collision_ok = party_start and ((ph not in amb) or (nxt in CORP_CUE))
            parent_named = (ph not in sub_alias) and (nxt == "" or nxt in PARENT_NEXT)
            hits.append((tk, ph, H[tk][0], H[tk][1], collision_ok, parent_named))
        if not hits: continue
        funnel["1_raw_name_overlap"] += 1; per_year[y]["raw"] += 1
        h2 = [h for h in hits if strict_hold(h[0], h[2])]
        for h in hits:
            if not strict_hold(h[0], h[2]): funnel[f"1x_dropped_holding_class_{h[2]}{'_financial' if h[2]=='bare' else ''}"] += 1
        if not h2: continue
        funnel["2_after_holding_type_check"] += 1
        h3 = [h for h in h2 if h[4]]
        if not h3: funnel["2x_dropped_name_collision"] += 1; continue
        funnel["3_after_name_collision_check"] += 1; per_year[y]["strict"] += 1
        chunk_strict[r["chunk"]] += 1; judge_strict[pid] += 1; court_strict[r["court_id"]] += 1
        if not district_judge_in(pid, y): funnel["3x_strict_assigned_filer_not_in_district_judge_denominator"] += 1
        judges_hit[y].add(pid); issuer_hits[h3[0][0]] += 1; nos_hits[r["nature_of_suit"][:3]] += 1
        if any(h[5] for h in h3): funnel["4a_parent_named_in_caption"] += 1; per_year[y]["strict_parent_named"] += 1
        else: funnel["4b_affiliate_or_subsidiary_named_only"] += 1
        if any(h[3] for h in h3): funnel["5_holding_has_year_end_value"] += 1
        if any(h[3] and h[5] for h in h3): funnel["6_parent_named_and_year_end_value"] += 1; per_year[y]["strictest"] += 1
        dt = r["date_terminated"]
        if dt and r["date_filed"]:
            from datetime import date
            a = date.fromisoformat(r["date_filed"]); b = date.fromisoformat(dt)
            short_term["terminated_within_30_days" if (b - a).days <= 30 else ("terminated_31_180_days" if (b - a).days <= 180 else "terminated_after_180_days")] += 1
        else: short_term["no_termination_date"] += 1
        examples.append((y, r["court_id"], r["case_name"][:90], h3[0][1], h3[0][2], h3[0][3], h3[0][5], r["nature_of_suit"][:30], r["docket_number"]))

# judge-years denominators: district-judge filers per year
jy = {y: len({p for p in filers[y] if district_judge_in(p, y)}) for y in YEARS}
res_year = []
for y in YEARS:
    c = per_year[y]
    res_year.append({"year": y, "district_judge_years": jy[y], "sample_civil_cases_judge_has_disclosure": c["cases_judge_has_disclosure"],
        "raw_overlaps_in_sample": c["raw"], "strict_overlaps_in_sample": c["strict"], "strict_parent_named_in_sample": c["strict_parent_named"],
        "strictest_in_sample": c["strictest"], "distinct_judges_with_strict_overlap_in_sample": len(judges_hit[y]),
        "est_raw_per_100_judge_years": round(c["raw"] / frac / jy[y] * 100, 1),
        "est_strict_per_100_judge_years": round(c["strict"] / frac / jy[y] * 100, 1),
        "est_strictest_per_100_judge_years": round(c["strictest"] / frac / jy[y] * 100, 1),
        "strict_per_10000_sample_cases": round(1e4 * c["strict"] / max(1, c["cases_judge_has_disclosure"]), 1)})
with open(f"{out}/match_by_year.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(res_year[0])); w.writeheader(); w.writerows(res_year)
tot = lambda k: sum(per_year[y][k] for y in YEARS); JY = sum(jy.values())
top5 = sum(c for _, c in issuer_hits.most_common(5))
# leave-one-chunk-out jackknife for the strict rate per 10,000 cases (chunks are the sampling clusters)
ks = sorted(chunk_cases); S = sum(chunk_strict.values()); C = sum(chunk_cases.values())
theta = [1e4 * (S - chunk_strict[k]) / (C - chunk_cases[k]) for k in ks]; g = len(ks); mean = sum(theta) / g
se = ((g - 1) / g * sum((x - mean) ** 2 for x in theta)) ** 0.5
rate = 1e4 * S / C
nj = len(judge_strict); top5j = sum(c for _, c in judge_strict.most_common(5)); topc = court_strict.most_common(1)[0][1] if court_strict else 0
concentration = {"distinct_judges_with_strict_overlap": nj, "share_of_strict_overlaps_from_top5_judges": round(top5j / max(1, S), 3),
                 "judges_with_one_strict_overlap": sum(1 for c in judge_strict.values() if c == 1),
                 "distinct_courts": len(court_strict), "share_from_single_largest_court": round(topc / max(1, S), 3)}
jk = {"clusters": g, "strict_per_10000_cases": round(rate, 2), "jackknife_se": round(se, 2),
      "approx_95pct_interval": [round(rate - 1.96 * se, 2), round(rate + 1.96 * se, 2)]}
summary = {"sample": st, "cluster_jackknife_strict_rate": jk, "concentration_strict": concentration, "sampling_fraction_used": frac, "issuer_universe": {"sp500_rows_parsed": n_sp500, "hand_added_former": len(issuers) - n_sp500,
            "phrases": len(phrase2tk), "ambiguous_single_token_phrases": len(amb), "financial_sector_issuers": len(fin)},
  "docket_sample_counts": dict(sorted(dstat.items())), "funnel_2011_2019": dict(sorted(funnel.items())),
  "strict_overlap_time_to_termination": dict(short_term),
  "strict_overlap_nature_of_suit_top": dict(nos_hits.most_common(8)),
  "strict_overlaps_distinct_issuers": len(issuer_hits), "strict_overlaps_share_top5_issuers": round(top5 / max(1, sum(issuer_hits.values())), 3),
  "pooled_2011_2019": {"district_judge_years": JY, "raw_in_sample": tot("raw"), "strict_in_sample": tot("strict"), "strictest_in_sample": tot("strictest"),
      "est_raw_per_100_judge_years": round(tot("raw") / frac / JY * 100, 1), "est_strict_per_100_judge_years": round(tot("strict") / frac / JY * 100, 1),
      "est_strictest_per_100_judge_years": round(tot("strictest") / frac / JY * 100, 1),
      "share_raw_surviving_to_strict": round(tot("strict") / max(1, tot("raw")), 3), "share_raw_surviving_to_strictest": round(tot("strictest") / max(1, tot("raw")), 3),
      "strict_per_10000_cases_with_disclosing_judge": round(1e4 * tot("strict") / max(1, dstat["civil_assigned_judge_has_disclosure_that_year"]), 2)},
  "holding_row_classes_2018": {k[1]: v for k, v in sorted(cls_rows.items()) if k[0] == 2018}, "investment_rows_2018": inv_rows[2018]}
json.dump(summary, open(f"{out}/match_summary.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
for r in res_year: print(r)
for r in hs: print(r)
if SHOW:
    random.seed(7); random.shuffle(examples)
    print("\n--- terminal-only hand-review sample (not written to disk) ---")
    for e in examples[:SHOW]: print(e)

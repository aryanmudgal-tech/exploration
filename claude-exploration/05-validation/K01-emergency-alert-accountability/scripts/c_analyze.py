#!/usr/bin/env python3
"""Join FEMA's list of IPAWS alerting authorities to their use of the public IPAWS archive.

Inputs (all kept OUTSIDE the repository):
  MONTHS_DIR   folder(s), comma separated, of gzip JSONL files of reduced non-NWS archive records
               written by a_pull_non_nws.py (records are de-duplicated on the archive's record id)
  AUTH_TSV     FEMA list parsed by b_parse_authorities.py (cog, name, state, region, type)
  GAZ_TXT      Census 2024 county gazetteer (tab separated)
  NRI_ZIP      FEMA National Risk Index v1.20 county table (zip holding NRI_Table_Counties.csv)
  SNAP_DIR     folder of snap_*.tsv files: earlier copies of the FEMA list (Internet Archive)
  OUT_DIR      aggregate outputs (safe to publish)
  PRIV_DIR     per-authority outputs that name agencies (NOT for publication)

Run with: python3 -I c_analyze.py MONTHS_DIR AUTH_TSV GAZ_TXT NRI_ZIP SNAP_DIR OUT_DIR PRIV_DIR
Standard library only.
"""
import sys, os, re, csv, gzip, json, glob, io, zipfile, random, collections, statistics

MONTHS_DIR, AUTH_TSV, GAZ_TXT, NRI_ZIP, SNAP_DIR, OUT_DIR, PRIV_DIR = sys.argv[1:8]
os.makedirs(OUT_DIR, exist_ok=True); os.makedirs(PRIV_DIR, exist_ok=True)
NWS_COG = 200032                 # National Weather Service; not in the pull, handled explicitly
SEED = 20261221
TEST_CODES = {"RWT", "RMT", "DMO", "NPT"}   # required weekly/monthly test, practice/demo, national periodic test
PEOPLE_CODES = {"CAE", "MEP"}               # child abduction emergency, missing and endangered persons
LAST24_START = "2024-12-21"                 # 24 months before the newest record in the pull (2026-12-20)

# ---------------------------------------------------------------- wording rules
EXPLICIT_TEST = re.compile(
    r"\bthis is (only |just |not an? emergency[.,;: ]+this is )?(a|an) (\w+ ){0,4}(test|drill|exercise)\b"
    r"|\bonly a test\b|\b(test|testing) (message|alert|of the|only)\b"
    r"|\b(required|monthly|weekly|quarterly|annual|system|siren|wea|eas|ipaws) test\b"
    r"|\bexercise[,.! ]+exercise\b|\btest[,.! -]+test\b"
    r"|\besto es (solo |s[oó]lo |solamente )?una prueba\b|\bmensaje de prueba\b|\breceipt of this test\b")
LOOSE_TEST = re.compile(r"\b(test|tests|tested|testing|drill|drills|exercise|exercises|demo|demonstration|practice|prueba|simulacro)\b")
PEOPLE_TEXT = re.compile(
    r"\b(amber alert|silver alert|ashanti alert|feather alert|ebony alert|golden alert|purple alert|clear alert"
    r"|missing (person|persons|child|children|adult|juvenile|endangered|elderly|senior|man|woman|girl|boy|teen|teenager)"
    r"|endangered (missing|person|child|adult)|child abduction|abducted|last seen)\b")

def norm(s):
    s = (s or "").lower().replace("saint ", "st ").replace("ste. ", "ste ")
    return re.sub(r"\s+", " ", re.sub(r"[.'’`]", "", s)).strip()

# ---------------------------------------------------------------- authorities
ST_FIX = {"Ga": "GA", "American Samoa": "AS"}
auth = {}
for r in csv.DictReader(open(AUTH_TSV, encoding="utf-8"), delimiter="\t"):
    r["cog"] = int(r["cog"]); r["state"] = ST_FIX.get(r["state"], r["state"]); auth[r["cog"]] = r

def klass(a):
    t, n = a["type"], a["name"]
    if t == "State": return "state"
    if t in ("Federal", "National", "Territory"): return "federal_national_territory"
    if t == "Military": return "military"
    if t == "Tribal": return "tribal"
    if re.search(r"\b(University|College|School|Schools|Campus)\b", n) and not re.search(r"^\w\w (City|Town|Village) of\b", n): return "university_school"
    if re.search(r"\b(County|Counties|Parish)\b", n) or (a["state"] == "AK" and re.search(r"\bBorough\b", n)):
        if not re.search(r"^\w\w (City|Town|Village) of (?!.*\band County\b)", n): return "county"
    if re.search(r"\b(City|Town|Village|Township|Municipality|Borough)\b", n) or re.search(r"\b(Police|Fire) Department\b", n):
        return "city_town"
    return "other_local"
for a in auth.values(): a["klass"] = klass(a)

# county resolution against the Census gazetteer
gaz = {}                      # state -> list of (fips, base name normalised, full name)
cpoint = {}                   # fips -> (lat, lon) internal point
cname = {}
with open(GAZ_TXT, encoding="utf-8", errors="replace") as f:
    rd = csv.reader(f, delimiter="\t"); hdr = [h.strip() for h in next(rd)]
    for row in rd:
        d = dict(zip(hdr, [x.strip() for x in row]))
        full = d["NAME"]
        base = re.sub(r"\s+(County|Parish|Borough|Census Area|Municipality|City and Borough|city|Municipio)$", "", full)
        gaz.setdefault(d["USPS"], []).append((d["GEOID"], norm(base), full))
        cpoint[d["GEOID"]] = (float(d["INTPTLAT"]), float(d["INTPTLONG"])); cname[d["GEOID"]] = (d["USPS"], norm(base))

def resolve_county(a):
    """Return list of county FIPS named in the authority name (same state only)."""
    n = norm(re.sub(r"^\w\w\s+", "", a["name"]))
    hits = []
    for fips, base, full in gaz.get(a["state"], []):
        for pat in (rf"\b{re.escape(base)} (county|parish|borough)\b", rf"\b(county|parish|city and county) of {re.escape(base)}\b"):
            m = re.search(pat, n)
            if m: hits.append((m.start(), m.end(), fips)); break
    keep = [h for h in hits if not any(o is not h and o[0] <= h[0] and o[1] >= h[1] and (o[1] - o[0]) > (h[1] - h[0]) for o in hits)]
    return sorted({h[2] for h in keep})
for a in auth.values():
    a["fips"] = resolve_county(a) if a["klass"] == "county" else []

# ---------------------------------------------------------------- messages
DEFS = [  # key, label
    ("A0", "any archived record (any message type, tests included)"),
    ("A1", "message type Alert (tests included)"),
    ("L1", "any message type (Alert/Update/Cancel) with no test/demo event code"),
    ("B",  "Alert with an event code that is not a test/demo code (RWT, RMT, DMO, NPT)"),
    ("C",  "BASELINE 'real alert': B, and no WEAHandling 'WEA Test', and no explicit test wording"),
    ("D",  "C and no loose test word anywhere (test, drill, exercise, demo, practice, prueba)"),
    ("E",  "C and event code is not ADR (administrative message)"),
    ("F",  "C and not an alert about a missing/abducted person"),
    ("G",  "C and sent on or after 2022-01-01"),
    ("H",  "C and sent on or after " + LAST24_START + " (last 24 months of the pull)"),
    ("W0", "any Alert (tests included) not blocked from WEA and carrying WEA text"),
    ("W1", "C and WEA channel not blocked"),
    ("W2", "BASELINE 'real WEA': C, WEA channel not blocked, and a WEA text parameter present"),
    ("W3", "W2 and (WEAHandling set, or CAE, or urgency/severity/certainty meet the WEA thresholds)"),
    ("W4", "W2 and not about a missing/abducted person (closest to GAO-20-294's exclusions)"),
    ("S",  "C and a Spanish-language info block"),
]
per = {k: collections.defaultdict(lambda: [0, "9999", "0000"]) for k, _ in DEFS}   # cog -> [n, first, last]
nmsg = collections.Counter()
year_counts = collections.Counter(); year_real = collections.Counter(); year_cogs = collections.defaultdict(set)
cov_msgs = []     # real alerts (C) kept for the coverage test
w4_before_gao = set(); w2_before_gao = set(); w4_count_before_gao = collections.Counter()
noinfo_alerts = 0; c_people = 0; newest = ""
flag_examples = collections.Counter()
total = 0

def add(k, cog, sent):
    p = per[k][cog]; p[0] += 1
    if sent < p[1]: p[1] = sent
    if sent > p[2]: p[2] = sent
    nmsg[k] += 1

seen_ids = set()
for fn in sorted(f for d in MONTHS_DIR.split(",") for f in glob.glob(os.path.join(d, "*.jsonl.gz"))):
    with gzip.open(fn, "rt", encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if r["id"] in seen_ids: continue
            seen_ids.add(r["id"]); total += 1
            cog, sent, mt = r["cog"], r["sent"] or "", r["msgType"]
            if sent > newest: newest = sent
            year_counts[sent[:4]] += 1
            infos = r["info"] or []
            ecs = {e for i in infos for e in (i.get("ec") or []) if e}
            texts = []; weah = set(); wea_open = False; wea_text = False; thresh = False; spanish = False
            for i in infos:
                par = {(k or "").lower(): v for k, v in (i.get("par") or {}).items()}
                bc = {(x or "").strip().upper() for x in par.get("blockchannel", [])}
                blocked = bool(bc & {"CMAS", "WEA", "CMAM"})
                cm = [x for k in ("cmamtext", "cmamlongtext") for x in par.get(k, []) if (x or "").strip()]
                weah |= {(x or "").strip() for x in par.get("weahandling", []) if (x or "").strip()}
                if not blocked:
                    wea_open = True
                    if cm: wea_text = True
                if i.get("urg") in ("Immediate", "Expected") and i.get("sev") in ("Extreme", "Severe") and i.get("cert") in ("Observed", "Likely"):
                    thresh = True
                if (i.get("lang") or "").lower().startswith("es"): spanish = True
                texts += [i.get("event"), i.get("head"), i.get("desc"), i.get("instr")] + cm
            text = " ".join(t for t in texts if t).lower()
            add("A0", cog, sent)
            if mt == "Alert":
                add("A1", cog, sent)
                if not infos: noinfo_alerts += 1
                if wea_open and wea_text: add("W0", cog, sent)
            has_code = bool(ecs); test_code = bool(ecs & TEST_CODES)
            if has_code and not test_code: add("L1", cog, sent)
            if not (mt == "Alert" and has_code and not test_code): continue
            add("B", cog, sent)
            wea_test = any(w.lower() == "wea test" for w in weah)
            explicit = bool(EXPLICIT_TEST.search(text))
            if wea_test or explicit:
                flag_examples["B_dropped_wea_test" if wea_test else "B_dropped_test_wording"] += 1
                continue
            add("C", cog, sent); year_real[sent[:4]] += 1; year_cogs[sent[:4]].add(cog)
            people = bool(ecs & PEOPLE_CODES) or any(w.lower() in ("amber", "amber alert") for w in weah) or bool(PEOPLE_TEXT.search(text))
            if people: c_people += 1
            if not LOOSE_TEST.search(text): add("D", cog, sent)
            if "ADR" not in ecs: add("E", cog, sent)
            if not people: add("F", cog, sent)
            if sent >= "2022-01-01": add("G", cog, sent)
            if sent >= LAST24_START: add("H", cog, sent)
            w2 = wea_open and wea_text
            if wea_open: add("W1", cog, sent)
            if w2:
                add("W2", cog, sent)
                if (weah - {"WEA Test"}) or "CAE" in ecs or thresh: add("W3", cog, sent)
                if not people:
                    add("W4", cog, sent)
                    if "2012-04-01" <= sent < "2019-10-01": w4_before_gao.add(cog); w4_count_before_gao[cog] += 1
                if "2012-04-01" <= sent < "2019-10-01": w2_before_gao.add(cog)
            if spanish: add("S", cog, sent)
            same = set(); polys = []; descs = []
            for i in infos:
                for ar in (i.get("area") or []):
                    same |= {s for s in (ar.get("same") or []) if s}
                    if ar.get("poly"): polys.append(ar["poly"])
                    if ar.get("desc"): descs.append(ar["desc"])
            snames = " ".join((i.get("sname") or "") for i in infos)
            cov_msgs.append((cog, sent, people, w2, same, polys, norm(snames), norm(" ".join(descs)), ecs))

listed = set(auth)
arch_cogs = set(per["A0"])
has_nws_listed = NWS_COG in listed
def with_set(k):
    s = set(per[k]) & listed
    if has_nws_listed and k != "S": s = s | {NWS_COG}     # NWS is listed and does send real WEA alerts; it is not in the pull
    return s
W = {k: with_set(k) for k, _ in DEFS}
N = len(listed)

# ---------------------------------------------------------------- ladder
with open(os.path.join(OUT_DIR, "definition_ladder.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["definition", "meaning", "non_nws_messages", "distinct_ids_in_archive", "listed_authorities_with", "listed_authorities_without", "pct_of_listed_without"])
    for k, lab in DEFS:
        w.writerow([k, lab, nmsg[k], len(per[k]), len(W[k]), N - len(W[k]), round(100 * (N - len(W[k])) / N, 1)])

# ---------------------------------------------------------------- group tables
def group_table(fname, keyfun, pool_under=0, pool_label="pooled (fewer than %d listed)"):
    groups = collections.defaultdict(list)
    for c, a in auth.items(): groups[keyfun(a)].append(c)
    if pool_under:
        small = [g for g, v in groups.items() if len(v) < pool_under]
        if small:
            lab = pool_label % pool_under + " [" + str(len(small)) + " groups]"
            for g in small: groups[lab] += groups.pop(g)
    with open(os.path.join(OUT_DIR, fname), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["group", "listed", "no_archived_record_A0", "no_real_alert_C", "pct_no_real_alert_C", "no_real_alert_since_2022_G",
                    "no_real_alert_last_24_months_H", "no_real_wea_W2", "pct_no_real_wea_W2", "no_real_wea_excl_missing_persons_W4"])
        for g in sorted(groups):
            v = set(groups[g]); n = len(v)
            row = [g, n, len(v - W["A0"]), len(v - W["C"]), round(100 * len(v - W["C"]) / n, 1), len(v - W["G"]), len(v - W["H"]),
                   len(v - W["W2"]), round(100 * len(v - W["W2"]) / n, 1), len(v - W["W4"])]
            w.writerow(row)
    return groups
group_table("by_fema_type.csv", lambda a: a["type"] if a["type"] in ("Local", "State", "Military", "Tribal") else "Federal/National/Territory (pooled)")
group_table("by_class.csv", lambda a: a["klass"])
group_table("by_state.csv", lambda a: a["state"], pool_under=10)
group_table("by_fema_region.csv", lambda a: a["region"])

# ---------------------------------------------------------------- WEA vs GAO
slt = {c for c, a in auth.items() if a["type"] in ("State", "Local", "Territory")}
wea = {"gao_20_294": {"authorities_that_sent_wea": 236, "state_territorial_local_authorities": 1372, "pct": 17.2,
                       "window": "2012-04-01 to 2019-10-01", "exclusions": "tests, 155 missing-children alerts, 90 other missing-person alerts"}}
for k in ("W0", "W1", "W2", "W3", "W4"):
    wea[k] = {"listed_all_types": len(W[k]), "pct_of_listed": round(100 * len(W[k]) / N, 1),
              "listed_state_local_territory": len(W[k] & slt), "state_local_territory_listed": len(slt),
              "pct_state_local_territory": round(100 * len(W[k] & slt) / len(slt), 1)}
wea["gao_window_replication"] = {
    "note": "distinct non-NWS authority IDs with a real WEA in 2012-04-01..2019-09-30, from today's archive",
    "W4_ids_any": len(w4_before_gao), "W4_ids_currently_listed_state_local_territory": len(w4_before_gao & slt),
    "W2_ids_any_incl_missing_persons": len(w2_before_gao),
    "W4_messages": sum(w4_count_before_gao.values()),
}
tot = sum(w4_count_before_gao.values()); acc = 0; k80 = 0
for c, n in w4_count_before_gao.most_common():
    acc += n; k80 += 1
    if acc >= 0.8 * tot: break
wea["gao_window_replication"]["ids_accounting_for_80pct_of_messages"] = k80
# concentration, whole period
cnt = sorted((v[0] for c, v in per["W4"].items()), reverse=True); tot = sum(cnt); acc = 0; k80 = 0
for n in cnt:
    acc += n; k80 += 1
    if acc >= 0.8 * tot: break
wea["W4_whole_period"] = {"messages": tot, "ids": len(cnt), "ids_accounting_for_80pct": k80}
last_w2 = collections.Counter(per["W2"][c][2][:4] for c in (set(per["W2"]) & listed))
wea["W2_listed_last_real_wea_by_year"] = dict(sorted(last_w2.items()))
json.dump(wea, open(os.path.join(OUT_DIR, "wea_summary.json"), "w"), indent=1)

# ---------------------------------------------------------------- cohorts (earlier copies of the list)
cohorts = []
for fn in sorted(glob.glob(os.path.join(SNAP_DIR, "snap_*.tsv"))):
    ids = {int(r["cog"]) for r in csv.DictReader(open(fn, encoding="utf-8"), delimiter="\t")}
    old = listed & ids; new = listed - ids
    cohorts.append({"snapshot": os.path.basename(fn).replace("snap_aa_", "").replace(".tsv", ""), "ids_in_snapshot": len(ids),
                    "still_listed": len(old), "dropped_since": len(ids - listed),
                    "still_listed_no_real_alert_C": len(old - W["C"]), "pct": round(100 * len(old - W["C"]) / len(old), 1),
                    "still_listed_no_real_alert_since_2022_G": len(old - W["G"]),
                    "still_listed_no_real_wea_W2": len(old - W["W2"]),
                    "added_since": len(new), "added_since_no_real_alert_C": len(new - W["C"]),
                    "pct_added_since_no_real_alert": round(100 * len(new - W["C"]) / len(new), 1) if new else None})

# ---------------------------------------------------------------- coverage test (objection: someone else alerts for the county)
county_auth = [c for c, a in auth.items() if a["klass"] == "county"]
single = [c for c in county_auth if len(auth[c]["fips"]) == 1]
silent = sorted(c for c in single if c not in W["C"])
rng = random.Random(SEED); sample = sorted(rng.sample(silent, 20))

def pip(lat, lon, ring):
    inside = False; n = len(ring); j = n - 1
    for i in range(n):
        xi, yi = ring[i][0], ring[i][1]; xj, yj = ring[j][0], ring[j][1]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / ((yj - yi) or 1e-12) + xi): inside = not inside
        j = i
    return inside

by_same = collections.defaultdict(list)       # '0SSCCC' -> message indexes
poly_idx = []                                 # (minlon, maxlon, minlat, maxlat, ring, idx)
for idx, m in enumerate(cov_msgs):
    for s in m[4]: by_same[s].append(idx)
    for ring in m[5]:
        try:
            xs = [p[0] for p in ring]; ys = [p[1] for p in ring]
            poly_idx.append((min(xs), max(xs), min(ys), max(ys), ring, idx))
        except Exception: pass

def sender_group(cog):
    a = auth.get(cog)
    if a is None: return "unlisted"
    if a["type"] in ("State", "Territory"): return "state_level"
    if a["type"] in ("Federal", "National"): return "federal_national"
    return "other_local_tribal_military"

def coverage(c):
    a = auth[c]; fips = a["fips"][0]; st, base = cname[fips]; lat, lon = cpoint[fips]
    hits = {}     # idx -> how
    for idx in by_same.get("0" + fips, []): hits.setdefault(idx, set()).add("county_code")
    for idx in by_same.get("0" + fips[:2] + "000", []): hits.setdefault(idx, set()).add("statewide_code")
    for (x0, x1, y0, y1, ring, idx) in poly_idx:
        if x0 <= lon <= x1 and y0 <= lat <= y1 and pip(lat, lon, ring): hits.setdefault(idx, set()).add("polygon")
    res = collections.Counter(); relay_name = 0
    pat = re.compile(rf"\b{re.escape(base)} (county|parish|borough|co)\b")
    for idx, how in hits.items():
        cog, sent, people, w2, same, polys, sname, desc, ecs = cov_msgs[idx]
        if cog == c: continue
        g = sender_group(cog)
        ncounty = len({s for s in same if not s.endswith("000")})
        targeted = ("polygon" in how) or ("county_code" in how and ncounty <= 5)
        for tag, ok in (("any", True), ("hazard", not people), ("hazard_targeted", (not people) and targeted),
                        ("hazard_targeted_wea", (not people) and targeted and w2),
                        ("hazard_targeted_since_2022", (not people) and targeted and sent >= "2022-01-01")):
            if ok: res[tag + "|" + g] += 1; res[tag + "|anyone"] += 1
        if (not people) and targeted and g == "state_level" and pat.search(sname): relay_name += 1
    # sender-name relay evidence regardless of geography: a state-level real alert whose senderName names this county
    res["relay_sender_name|state_level"] = relay_name
    return res

TAGS = ["any", "hazard", "hazard_targeted", "hazard_targeted_wea", "hazard_targeted_since_2022"]
GROUPS = ["state_level", "other_local_tribal_military", "federal_national", "unlisted", "anyone"]
def summarise(cogs):
    out = {}; allres = {c: coverage(c) for c in cogs}
    for t in TAGS:
        for g in GROUPS: out[f"{t}|{g}"] = sum(1 for c in cogs if allres[c].get(f"{t}|{g}", 0) > 0)
    out["relay_sender_name|state_level"] = sum(1 for c in cogs if allres[c].get("relay_sender_name|state_level", 0) > 0)
    return out, allres
samp_sum, samp_res = summarise(sample)
all_sum, all_res = summarise(silent)
# other listed authority of any local kind resolved to the same county, with a real alert
by_fips = collections.defaultdict(list)
for c in single: by_fips[auth[c]["fips"][0]].append(c)
same_county_other = sum(1 for c in silent if any(o != c for o in by_fips[auth[c]["fips"][0]]))
same_county_other_real = sum(1 for c in silent if any(o != c and o in W["C"] for o in by_fips[auth[c]["fips"][0]]))
cov = {"seed": SEED, "definition_of_silent": "county-level listed authority resolved to exactly one county, with no real alert (C)",
       "n_silent_county_authorities": len(silent), "sample_size": len(sample),
       "columns": "authorities for which at least one REAL alert (C) from another sender covered the county, by content/target and sender group",
       "targeted_means": "polygon contains the county's Census internal point, or the alert lists this county's code among at most 5 county codes",
       "sample_20": samp_sum, "all_silent": all_sum,
       "sample_rows_anonymised": [{"row": i + 1, **{t: int(samp_res[c].get(t + "|anyone", 0) > 0) for t in TAGS},
                                   "hazard_targeted_by_state_level": int(samp_res[c].get("hazard_targeted|state_level", 0) > 0),
                                   "n_hazard_targeted_alerts": samp_res[c].get("hazard_targeted|anyone", 0)} for i, c in enumerate(sample)],
       "silent_with_another_listed_county_level_authority_in_same_county": same_county_other,
       "of_which_that_other_authority_has_a_real_alert": same_county_other_real}
st_tab = collections.defaultdict(lambda: [0, 0, 0])
for c in silent:
    t = st_tab[auth[c]["state"]]; t[0] += 1
    t[1] += int(all_res[c].get("hazard_targeted|state_level", 0) > 0); t[2] += int(all_res[c].get("hazard_targeted|anyone", 0) > 0)
cov["by_state_where_at_least_10_silent"] = {s: {"silent_county_authorities": v[0], "with_targeted_hazard_alert_from_state_level_sender": v[1],
                                               "with_targeted_hazard_alert_from_anyone_else": v[2]} for s, v in sorted(st_tab.items()) if v[0] >= 10}
json.dump(cov, open(os.path.join(OUT_DIR, "coverage_test.json"), "w"), indent=1)

# ---------------------------------------------------------------- NRI join
nri = {}
with zipfile.ZipFile(NRI_ZIP) as z:
    with z.open("NRI_Table_Counties.csv") as fh:
        for r in csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8-sig")):
            nri[r["STCOFIPS"]] = (r["RISK_RATNG"], float(r["POPULATION"] or 0))
HIGH = {"Relatively High", "Very High"}
def nri_block(cogs):
    rat = collections.Counter(); pops = []
    for c in cogs:
        f = auth[c]["fips"][0]; rr = nri.get(f)
        rat[rr[0] if rr else "not in NRI table"] += 1
        if rr: pops.append(rr[1])
    return {"n": len(cogs), "by_rating": dict(rat), "high_risk": sum(v for k, v in rat.items() if k in HIGH),
            "median_county_population": statistics.median(pops) if pops else None}
no_w2 = [c for c in single if c not in W["W2"]]; yes_w2 = [c for c in single if c in W["W2"]]
# county as the unit
cty_any = collections.defaultdict(bool); cty_listed = set()
for c in single:
    f = auth[c]["fips"][0]; cty_listed.add(f); cty_any[f] = cty_any[f] or (c in W["W2"])
high_counties = {f for f, v in nri.items() if v[0] in HIGH}
nri_out = {"source": "FEMA National Risk Index v1.20 (December 2025), NRI_Table_Counties.csv, fields RISK_RATNG and POPULATION",
           "high_risk_means": "RISK_RATNG is 'Relatively High' or 'Very High' (composite natural-hazard risk, which scales with population and building value)",
           "nri_counties_by_rating": dict(collections.Counter(v[0] for v in nri.values())),
           "county_level_authorities": len(county_auth), "resolved_to_one_county": len(single),
           "resolved_to_several": sum(1 for c in county_auth if len(auth[c]["fips"]) > 1),
           "unresolved": sum(1 for c in county_auth if len(auth[c]["fips"]) == 0),
           "authorities_no_real_wea_W2": nri_block(no_w2), "authorities_with_real_wea_W2": nri_block(yes_w2),
           "authorities_no_real_alert_C": nri_block(silent),
           "county_as_unit": {"nri_high_risk_counties": len(high_counties),
                              "with_a_listed_county_level_authority": len(high_counties & cty_listed),
                              "of_which_no_listed_county_level_authority_has_a_real_wea_W2": sum(1 for f in high_counties & cty_listed if not cty_any[f]),
                              "with_no_listed_county_level_authority_resolved": len(high_counties - cty_listed)}}
# of the silent-on-WEA authorities in high-risk counties: how many had a targeted hazard WEA from someone else
hi_no_w2 = [c for c in no_w2 if nri.get(auth[c]["fips"][0], ("",))[0] in HIGH]
hs, _ = summarise(hi_no_w2)
nri_out["high_risk_no_real_wea_covered_by_someone_elses_targeted_hazard_wea"] = hs["hazard_targeted_wea|anyone"]
nri_out["high_risk_no_real_wea_covered_by_state_level_targeted_hazard_wea"] = hs["hazard_targeted_wea|state_level"]
json.dump(nri_out, open(os.path.join(OUT_DIR, "nri_join.json"), "w"), indent=1)

# ---------------------------------------------------------------- identity checks (does the listed ID capture the agency's alerts?)
# (i) a listed authority with no real alert under its own ID whose full listed name appears as the senderName
#     of a real alert sent under a DIFFERENT ID; (ii) a silent county authority whose county is named in the
#     senderName of a real alert sent under a different ID by a sender in the same state (or an unlisted ID).
sn_by_cog = collections.defaultdict(set)
for m in cov_msgs:
    if m[6]: sn_by_cog[m[0]].add(m[6])
all_sn = [(c, sn) for c, v in sn_by_cog.items() for sn in v]
name_under_other_id = set()
for c in sorted(listed - W["C"]):
    full = norm(auth[c]["name"]); bare = norm(re.sub(r"^\w\w\s+", "", auth[c]["name"]))
    for oc, sn in all_sn:
        same_state = oc not in auth or auth[oc]["state"] == auth[c]["state"]
        if oc != c and (full in sn or (same_state and len(bare) >= 25 and bare in sn)): name_under_other_id.add(c); break
county_in_sender_name = set()
for c in silent:
    st, base = cname[auth[c]["fips"][0]]
    pat = re.compile(rf"\b{re.escape(base)} (county|parish|borough|co)\b")
    for oc, sn in all_sn:
        if oc == c: continue
        if (oc not in auth or auth[oc]["state"] == st) and pat.search(sn): county_in_sender_name.add(c); break
identity = {"listed_no_real_alert_whose_full_name_is_the_senderName_of_a_real_alert_under_another_id": len(name_under_other_id),
            "of_which_by_fema_type": dict(collections.Counter(auth[c]["type"] for c in name_under_other_id)),
            "silent_county_authorities_whose_county_is_named_in_a_senderName_under_another_id_same_state": len(county_in_sender_name),
            "ids_with_more_than_5_distinct_sender_names_in_real_alerts": sum(1 for c, v in sn_by_cog.items() if len(v) > 5)}

# ---------------------------------------------------------------- summary
unlisted = arch_cogs - listed
summary = {
    "pull": {"non_nws_records_read": total, "newest_sent_in_pull": newest, "by_year_all_non_nws": dict(sorted(year_counts.items())),
             "by_year_real_alerts_C": dict(sorted(year_real.items())),
             "by_year_distinct_ids_with_real_alert_C": {y: len(s) for y, s in sorted(year_cogs.items())},
             "alerts_with_no_info_block": noinfo_alerts},
    "listed_authorities": N, "nws_is_on_the_list": has_nws_listed,
    "listed_ids_with_any_non_nws_record": len(arch_cogs & listed),
    "no_archived_record_A0": N - len(W["A0"]), "no_real_alert_B_codes_only": N - len(W["B"]), "no_real_alert_C_baseline": N - len(W["C"]),
    "records_but_none_real_C": len(W["A0"]) - len(W["C"]), "tests_only_under_B": len(W["A0"]) - len(W["B"]),
    "if_nws_wrongly_treated_as_silent": {"no_archived_record": N - len(W["A0"]) + 1, "no_real_alert_B": N - len(W["B"]) + 1},
    "B_alerts_dropped_as_tests_by_wording": dict(flag_examples),
    "listed_ids_whose_only_B_alerts_are_test_worded": len(W["B"] - W["C"]),
    "real_alerts_C": nmsg["C"], "real_alerts_C_about_missing_persons": c_people, "pct_people": round(100 * c_people / nmsg["C"], 1),
    "real_alerts_C_with_spanish_block": nmsg["S"], "listed_with_spanish_block_in_real_alert": len(W["S"]),
    "ids_in_archive_not_on_list": len(unlisted), "of_which_with_real_alert_C": len(unlisted & set(per["C"])),
    "messages_from_ids_not_on_list": sum(per["A0"][c][0] for c in unlisted),
    "identity_checks": identity,
    "cohorts_from_earlier_copies_of_the_list": cohorts,
    "class_counts": dict(collections.Counter(a["klass"] for a in auth.values())),
}
json.dump(summary, open(os.path.join(OUT_DIR, "summary.json"), "w"), indent=1)

# per-authority table (names agencies; private)
with open(os.path.join(PRIV_DIR, "per_authority_PRIVATE.tsv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["cog", "name", "state", "type", "klass", "fips"] + [k for k, _ in DEFS] + ["first_real", "last_real", "last_real_wea"])
    for c, a in sorted(auth.items()):
        w.writerow([c, a["name"], a["state"], a["type"], a["klass"], ";".join(a["fips"])] + [per[k][c][0] if c in per[k] else 0 for k, _ in DEFS] +
                   [per["C"][c][1] if c in per["C"] else "", per["C"][c][2] if c in per["C"] else "", per["W2"][c][2] if c in per["W2"] else ""])
json.dump({"sample": sample, "silent": silent, "name_under_other_id": sorted(name_under_other_id),
           "county_in_sender_name": sorted(county_in_sender_name)}, open(os.path.join(PRIV_DIR, "coverage_ids_PRIVATE.json"), "w"))
print(json.dumps(summary, indent=1)[:6000])
print(open(os.path.join(OUT_DIR, "definition_ladder.csv")).read())

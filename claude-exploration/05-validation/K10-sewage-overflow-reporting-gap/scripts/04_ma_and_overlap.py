#!/usr/bin/env python3
"""Massachusetts counts (AMEND archive of the MassDEP/EEA data portal sewage notifications)
and event-level overlap between EPA's ECHO file and the state sources for jurisdictions
present in both (MA, TX, NC).

Usage: python3 -I 04_ma_and_overlap.py <dl dir> <output dir>
Outputs aggregate counts only (no per-utility rows).
"""
import csv, sys, os, json, glob, collections, datetime, math, re

dl, out = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
S = {}


def rd(p):
    with open(os.path.join(dl, p), encoding="utf-8", errors="replace", newline="") as f:
        return list(csv.DictReader(f))


def pdate(s):
    try:
        return datetime.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


# ---------------- Massachusetts ----------------
ma = rd("ma/EEADP_CSO.csv")
m = {"rows": len(ma)}
m["reporter_class"] = dict(collections.Counter(r["reporterClass"] for r in ma))
m["permittee_class"] = dict(collections.Counter(r["permiteeClass"] or "(blank)" for r in ma))
m["rows_by_year"] = dict(sorted(collections.Counter((r["incidentDate"] or "none")[:4] for r in ma).items()))
m["min_date"] = min(r["incidentDate"] for r in ma if r["incidentDate"])[:10]
m["max_date"] = max(r["incidentDate"] for r in ma if r["incidentDate"])[:10]
m25 = [r for r in ma if (r["incidentDate"] or "")[:4] == "2025"]
m["y2025_rows_all_classes"] = len(m25)
m["y2025_by_reporter_class"] = dict(collections.Counter(r["reporterClass"] for r in m25))
pn = [r for r in m25 if r["reporterClass"] == "Public Notification Report"]
vd = [r for r in m25 if r["reporterClass"] == "Verified Data Report"]
m["y2025_public_notification_by_reporting_type"] = dict(collections.Counter(r["reportingType"] or "(blank)" for r in pn))
m["y2025_public_notification_initial_only"] = sum(1 for r in pn if r["reportingType"].startswith("Initial"))
m["y2025_verified_rows"] = len(vd)
m["y2025_verified_by_event_type"] = dict(collections.Counter(re.sub(r"\s+", " ", r["eventType"]) for r in vd))
m["y2025_public_by_event_type"] = dict(collections.Counter(re.sub(r"\s+", " ", r["eventType"]) for r in pn))
key = lambda r: (r["permiteeId"], r["outfallId"], (r["incidentDate"] or "")[:10])
m["y2025_distinct_permit_outfall_day_public"] = len({key(r) for r in pn})
m["y2025_distinct_permit_outfall_day_verified"] = len({key(r) for r in vd})
m["y2025_distinct_permit_outfall_day_union"] = len({key(r) for r in m25})
m["y2025_distinct_permit_day_union"] = len({(r["permiteeId"], (r["incidentDate"] or "")[:10]) for r in m25})
m["y2025_sso_rows_all_classes"] = sum(1 for r in m25 if r["eventType"].startswith("SSO"))
m["y2025_distinct_permittees"] = len({r["permiteeId"] for r in m25})
pc = collections.Counter(r["permiteeId"] for r in m25)
m["y2025_top5_permittee_share_rows"] = round(sum(n for _, n in pc.most_common(5)) / len(m25), 4)
S["MA"] = m

# ---------------- ECHO current events ----------------
ev = [e for e in rd("echo/sewer_overflow_bypass_event.csv") if e["current_report_form_flag"] == "Y"]
by_state = collections.defaultdict(list)
for e in ev:
    by_state[e["permit_identifier"][:2]].append(e)

O = {}

# --- MA overlap: same NPDES permit id, same calendar day (and +-1 day) ---
ma_by_permit_day = collections.defaultdict(list)
for r in ma:
    d = pdate(r["incidentDate"])
    if d:
        ma_by_permit_day[(r["permiteeId"].strip().upper(), d)].append(r)
ma_permits = {r["permiteeId"].strip().upper() for r in ma}
res = {"echo_events": len(by_state["MA"]), "echo_permits": len({e["permit_identifier"] for e in by_state["MA"]}),
       "echo_permits_also_in_state_file": 0, "echo_events_at_permits_in_state_file": 0,
       "matched_same_day": 0, "matched_within_1_day": 0, "echo_events_before_state_file_start": 0}
res["echo_permits_also_in_state_file"] = len({e["permit_identifier"] for e in by_state["MA"]} & ma_permits)
ma_start = pdate(m["min_date"])
for e in by_state["MA"]:
    d = pdate(e["sewer_overflow_bypass_start_datetime"])
    p = e["permit_identifier"]
    if p in ma_permits:
        res["echo_events_at_permits_in_state_file"] += 1
    if d and d < ma_start:
        res["echo_events_before_state_file_start"] += 1
    if d and ma_by_permit_day.get((p, d)):
        res["matched_same_day"] += 1
        res["matched_within_1_day"] += 1
    elif d and any(ma_by_permit_day.get((p, d + datetime.timedelta(days=k))) for k in (-1, 1)):
        res["matched_within_1_day"] += 1
# reverse direction: state-file rows 2023+ at permits that appear in ECHO
echo_ma_permits = {e["permit_identifier"] for e in by_state["MA"]}
echo_days = {(e["permit_identifier"], pdate(e["sewer_overflow_bypass_start_datetime"])) for e in by_state["MA"]}
st_days = {(p, d) for (p, d) in ma_by_permit_day if p in echo_ma_permits}
res["state_permit_days_at_echo_permits"] = len(st_days)
res["state_permit_days_at_echo_permits_found_in_echo_same_day"] = len(st_days & echo_days)
res["state_permit_days_all_permits"] = len(ma_by_permit_day)
O["MA"] = res

# --- TX overlap: the Texas portal has no coordinates; match on date and county/entity text ---
tx = rd("tx/tx_8kc5-95uk.csv")
tx_max = max(pdate(r["start_date"]) for r in tx if r["start_date"])
tx_by_day = collections.defaultdict(list)
for r in tx:
    d = pdate(r["start_date"])
    if d:
        tx_by_day[d].append(r)
cs = {r["permit_identifier"]: r for r in rd("echo/collection_system_permit.csv")}
res = {"echo_events": len(by_state["TX"]), "echo_permits": len({e["permit_identifier"] for e in by_state["TX"]}),
       "echo_events_after_portal_last_date": 0, "echo_events_in_portal_window": 0,
       "matched_same_day_permit_string": 0, "matched_same_day_same_volume": 0, "matched_pm1_day_same_volume": 0,
       "portal_last_start_date": str(tx_max)}
for e in by_state["TX"]:
    d = pdate(e["sewer_overflow_bypass_start_datetime"])
    if d is None:
        continue
    if d > tx_max:
        res["echo_events_after_portal_last_date"] += 1
        continue
    res["echo_events_in_portal_window"] += 1
    p = e["permit_identifier"]
    try:
        vol = float(e["sewer_overflow_bypass_discharge_volume_gallons"])
    except ValueError:
        vol = None
    cands = tx_by_day.get(d, [])
    if any(p in (r.get("list_of_permits") or "").upper().replace(" ", "") for r in cands):
        res["matched_same_day_permit_string"] += 1

    def samevol(r):
        try:
            return vol is not None and abs(float(r["amount"]) - vol) < 0.5
        except ValueError:
            return False

    if any(samevol(r) for r in cands):
        res["matched_same_day_same_volume"] += 1
    if any(samevol(r) for k in (-1, 0, 1) for r in tx_by_day.get(d + datetime.timedelta(days=k), [])):
        res["matched_pm1_day_same_volume"] += 1
    # strongest test: NPDES id appears in the portal permit list, within 3 days, same volume
    if any(samevol(r) and p in (r.get("list_of_permits") or "").upper() for k in range(-3, 4) for r in tx_by_day.get(d + datetime.timedelta(days=k), [])):
        res["matched_permit_string_pm3_days_same_volume"] = res.get("matched_permit_string_pm3_days_same_volume", 0) + 1
res["portal_rows_with_any_TX00_permit_string"] = sum(1 for r in tx if re.search(r"TX0\d{6}", (r.get("list_of_permits") or "").upper()))
res["portal_permit_string_examples_format"] = dict(collections.Counter(re.sub(r"\d", "9", (r.get("list_of_permits") or "")[:12]) for r in tx if r.get("list_of_permits")).most_common(5))
O["TX"] = res

# --- NC overlap: both have coordinates; match within 1 km and +-1 day ---
nc = []
for f in sorted(glob.glob(os.path.join(dl, "nc/nc_*.json"))):
    nc += [x["attributes"] for x in json.load(open(f))["features"]]


def hav(a, b, c, d):
    R = 6371.0
    p1, p2 = math.radians(a), math.radians(c)
    x = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(d - b) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(x))


res = {"echo_events": len(by_state["NC"]), "echo_permits": len({e["permit_identifier"] for e in by_state["NC"]}),
       "matched_within_1km_and_1_day": 0, "matched_within_5km_and_3_days": 0, "state_rows_same_county_name_as_echo_system": 0}
for e in by_state["NC"]:
    d = pdate(e["sewer_overflow_bypass_start_datetime"])
    try:
        la, lo = float(e["latitude_measure"]), float(e["longitude_measure"])
    except ValueError:
        continue
    a = b = False
    for r in nc:
        if r["start_date"] is None or r["latitude"] is None or r["longitude"] is None:
            continue
        rdte = datetime.datetime.fromtimestamp(r["start_date"] / 1000, datetime.timezone.utc).date()
        dd = abs((rdte - d).days)
        if dd > 3:
            continue
        km = hav(la, lo, r["latitude"], r["longitude"])
        if km <= 1 and dd <= 1:
            a = True
        if km <= 5:
            b = True
    res["matched_within_1km_and_1_day"] += a
    res["matched_within_5km_and_3_days"] += b
res["state_permit_prefixes"] = dict(collections.Counter((r["permit_with_name"] or "")[:4] for r in nc))
res["echo_permit_prefix_note"] = "ECHO NC rows carry an NPDES id (NC00...); the state layer carries only state collection-system ids (WQCS...)"
O["NC"] = res

# --- which other ECHO jurisdictions have state portals examined here ---
O["jurisdictions_in_echo_with_no_rows"] = {s: len(by_state.get(s, [])) for s in ("MD", "NY", "CT", "CA", "FL", "NJ", "PA", "OH", "MI", "VT", "TN")}
S["overlap"] = O
json.dump(S, open(os.path.join(out, "ma_and_overlap_summary.json"), "w"), indent=1, sort_keys=True)
print(json.dumps(S, indent=1, sort_keys=True))

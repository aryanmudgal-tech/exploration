#!/usr/bin/env python3
"""Data tests behind the expert objections.

Usage: python3 -I 05_objection_tests.py <dl dir> <output dir>
Needs the JSON summaries written by scripts 01 to 04 in <output dir>.
"""
import csv, sys, os, json, glob, collections, datetime

dl, out = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
T = {}


def rd(p):
    with open(os.path.join(dl, p), encoding="utf-8", errors="replace", newline="") as f:
        return list(csv.DictReader(f))


def med(v):
    v = sorted(v)
    return v[len(v) // 2] if v else None


ev_all = rd("echo/sewer_overflow_bypass_event.csv")
ev = [e for e in ev_all if e["current_report_form_flag"] == "Y"]
rep = {(r["permit_identifier"], r["program_report_form_set_id"], r["program_report_form_id"]): r for r in rd("echo/sewer_overflow_bypass_report.csv")}
typ = collections.defaultdict(set)
for t in rd("echo/sewer_overflow_bypass_type.csv"):
    typ[t["sewer_overflow_bypass_event_key"]].add(t["sewer_overflow_bypass_type_code"])


def yr(e):
    return (e["sewer_overflow_bypass_start_datetime"] or "")[:4]


def vol(e):
    try:
        return float(e["sewer_overflow_bypass_discharge_volume_gallons"])
    except ValueError:
        return None


# --- 1. Unit of count: what "7,080" contains ---
T["unit_of_count"] = {
    "echo_rows_all_versions": len(ev_all),
    "echo_rows_superseded_versions": len(ev_all) - len(ev),
    "echo_current_events": len(ev),
    "echo_current_anticipated_bypass_notices": sum(1 for e in ev if e["sewer_overflow_reporting_requirement_desc"] == "Anticipated bypass notice"),
    "echo_current_wet_weather_cso_not_noncompliance": sum(1 for e in ev if e["sewer_overflow_reporting_requirement_desc"].startswith("Wet-weather CSO")),
    "echo_current_no_start_date": sum(1 for e in ev if not yr(e)),
    "echo_current_2025_start": sum(1 for e in ev if yr(e) == "2025"),
    "echo_current_2025_start_excl_anticipated_bypass": sum(1 for e in ev if yr(e) == "2025" and e["sewer_overflow_reporting_requirement_desc"] != "Anticipated bypass notice"),
    "echo_current_2025_SSO_type": sum(1 for e in ev if yr(e) == "2025" and "SSO" in typ[e["sewer_overflow_bypass_event_key"]]),
}

# --- 2. Stability of the 2025 figure: when were 2025 events received? ---
rc = collections.Counter()
for e in ev:
    if yr(e) != "2025":
        continue
    r = rep.get((e["permit_identifier"], e["program_report_form_set_id"], e["program_report_form_id"]))
    rc[(r["program_report_received_date"] or "none")[:4] if r else "no_report_row"] += 1
T["echo_2025_events_by_year_report_received"] = dict(rc)

# --- 3. Onboarding: first quarter in which each jurisdiction has a current report ---
first = {}
for r in rep.values():
    if r["current_report_form_flag"] != "Y" or not r["program_report_received_date"]:
        continue
    s = r["permit_identifier"][:2]
    d = r["program_report_received_date"]
    if s not in first or d < first[s]:
        first[s] = d
T["echo_first_report_received_by_jurisdiction"] = dict(sorted(first.items(), key=lambda x: x[1]))
T["echo_jurisdictions_first_reporting_in_2025_or_later"] = sorted(s for s, d in first.items() if d >= "2025-01-01")
ev25 = [e for e in ev if yr(e) == "2025"]
late = set(T["echo_jurisdictions_first_reporting_in_2025_or_later"])
T["echo_2025_events_from_jurisdictions_onboarded_2025_or_later"] = sum(1 for e in ev25 if e["permit_identifier"][:2] in late)

# --- 4. Scope: volume distribution, ECHO versus state portals (2025) ---
v = [x for x in (vol(e) for e in ev25) if x and x > 0]
scope = {"ECHO_2025": {"n_with_volume": len(v), "median_gal": med(v), "share_lt_1000_gal": round(sum(1 for x in v if x < 1000) / len(v), 4), "share_lt_100_gal": round(sum(1 for x in v if x < 100) / len(v), 4)}}
tx = rd("tx/tx_8kc5-95uk.csv")
v = []
for r in tx:
    if r["start_date"][:4] == "2025":
        try:
            a = float(r["amount"])
            if a > 0:
                v.append(a)
        except ValueError:
            pass
scope["TX_2025"] = {"n_with_volume": len(v), "median_gal": med(v), "share_lt_1000_gal": round(sum(1 for x in v if x < 1000) / len(v), 4), "share_lt_100_gal": round(sum(1 for x in v if x < 100) / len(v), 4)}
md = rd("md/md_stgj-u72u.csv")
v = []
for r in md:
    if r["start_date"][:4] == "2025":
        try:
            a = float(r["discharge_volume"])
            if a > 0:
                v.append(a)
        except ValueError:
            pass
scope["MD_2025"] = {"n_with_volume": len(v), "median_gal": med(v), "share_lt_1000_gal": round(sum(1 for x in v if x < 1000) / len(v), 4), "share_lt_100_gal": round(sum(1 for x in v if x < 100) / len(v), 4)}
nc = []
for f in sorted(glob.glob(os.path.join(dl, "nc/nc_*.json"))):
    nc += [x["attributes"] for x in json.load(open(f))["features"]]
n25 = [r for r in nc if r["start_date"] is not None and datetime.datetime.fromtimestamp(r["start_date"] / 1000, datetime.timezone.utc).year == 2025]
v = [r["volume"] for r in n25 if (r["volume"] or 0) > 0]
scope["NC_2025"] = {"n_with_volume": len(v), "median_gal": med(v), "share_lt_1000_gal": round(sum(1 for x in v if x < 1000) / len(v), 4), "share_lt_100_gal": round(sum(1 for x in v if x < 100) / len(v), 4),
                    "rows_volume_ge_1000_gal": sum(1 for x in v if x >= 1000), "rows_waterbody_not_impacted": sum(1 for r in n25 if r["waterbody_type"] == "Not Impacted")}
T["scope_volume_distribution"] = scope
T["state_2025_counts_at_1000_gal_threshold"] = {
    "TX_rows_ge_1000": sum(1 for r in tx if r["start_date"][:4] == "2025" and r["amount"].replace(".", "", 1).isdigit() and float(r["amount"]) >= 1000),
    "MD_rows_ge_1000": sum(1 for r in md if r["start_date"][:4] == "2025" and r["discharge_volume"].replace(".", "", 1).isdigit() and float(r["discharge_volume"]) >= 1000),
    "NC_rows_ge_1000": scope["NC_2025"]["rows_volume_ge_1000_gal"],
    "ECHO_rows_ge_1000": sum(1 for e in ev25 if (vol(e) or 0) >= 1000),
}

# --- 5. Like-for-like window: 2026-01-01 to 2026-08-29 (last Texas start date) ---
def in_win(s):
    return "2026-01-01" <= s[:10] <= "2026-08-29"

T["window_2026_01_01_to_2026_08_29"] = {
    "ECHO_current_events": sum(1 for e in ev if in_win(e["sewer_overflow_bypass_start_datetime"] or "")),
    "TX_rows": sum(1 for r in tx if in_win(r["start_date"])),
    "MD_rows": sum(1 for r in md if in_win(r["start_date"])),
    "NC_features": sum(1 for r in nc if r["start_date"] is not None and in_win(datetime.datetime.fromtimestamp(r["start_date"] / 1000, datetime.timezone.utc).strftime("%Y-%m-%d"))),
}
w = T["window_2026_01_01_to_2026_08_29"]
w["three_states_total"] = w["TX_rows"] + w["MD_rows"] + w["NC_features"]
w["ratio_three_states_to_ECHO"] = round(w["three_states_total"] / w["ECHO_current_events"], 2)

# --- 6. (per-capita rates are computed in 06_ca_and_population.py from the Census estimates file) ---
c25 = collections.Counter(e["permit_identifier"][:2] for e in ev25)

# --- 7. Concentration inside ECHO 2025 ---
pc = collections.Counter(e["permit_identifier"] for e in ev25)
T["echo_2025_concentration"] = {"permits": len(pc), "top10_permit_share": round(sum(n for _, n in pc.most_common(10)) / len(ev25), 4),
                                "top3_jurisdiction_share": round(sum(n for _, n in c25.most_common(3)) / len(ev25), 4)}

json.dump(T, open(os.path.join(out, "objection_tests.json"), "w"), indent=1, sort_keys=True)
print(json.dumps(T, indent=1, sort_keys=True))

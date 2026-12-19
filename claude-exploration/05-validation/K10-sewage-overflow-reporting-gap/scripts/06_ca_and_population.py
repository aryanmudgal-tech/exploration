#!/usr/bin/env python3
"""California flat-file counts, the cross-source comparison table, and population shares.

Usage: python3 -I 06_ca_and_population.py <dl dir> <output dir>
CA:     https://www.waterboards.ca.gov/water_issues/programs/sso/docs/data_files/Cat1-2-3-Spills.txt
Census: https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/state/totals/NST-EST2025-ALLDATA.csv
Needs the JSON summaries written by scripts 01 to 05 in <output dir>.
"""
import csv, sys, os, json, collections, datetime, re

dl, out = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)


def J(name):
    return json.load(open(os.path.join(out, name)))


# ---------------- California ----------------
with open(os.path.join(dl, "ca/Cat1-2-3-Spills.txt"), encoding="utf-8", errors="replace", newline="") as f:
    ca = list(csv.DictReader(f, delimiter="\t"))


def cdate(s):
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", (s or "").strip())
    if not m:
        return None
    try:
        return datetime.date(int(m[3]), int(m[1]), int(m[2]))
    except ValueError:
        return None


def num(s):
    try:
        return float((s or "").replace(",", ""))
    except ValueError:
        return None


C = {"rows": len(ca), "distinct_spill_event_ids": len({r["SPILL_EVENT_ID"] for r in ca})}
ds = [cdate(r["ESTIMATED_SPILL_START_DATE_AND_TIME"]) for r in ca]
C["rows_without_start_date"] = sum(1 for d in ds if d is None)
C["min_start"] = str(min(d for d in ds if d)); C["max_start"] = str(max(d for d in ds if d))
C["rows_by_start_year"] = dict(sorted(collections.Counter(str(d.year) if d else "none" for d in ds).items()))
c25 = [r for r, d in zip(ca, ds) if d and d.year == 2025]
C["y2025_rows"] = len(c25)
C["y2025_distinct_spill_event_ids"] = len({r["SPILL_EVENT_ID"] for r in c25})
C["y2025_by_spill_type"] = dict(collections.Counter(r["SPILL_TYPE"] for r in c25))
C["y2025_by_spill_status"] = dict(collections.Counter(r["SPILL_STATUS"] for r in c25))
v = sorted(x for x in (num(r["ESTIMATED_TOTAL_SPILL_VOLUME_EXITING_THE_SYSTEM_(GAL)"]) for r in c25) if x and x > 0)
C["y2025_rows_with_volume"] = len(v)
C["y2025_median_volume_gal"] = v[len(v) // 2] if v else None
C["y2025_share_volume_lt_1000_gal"] = round(sum(1 for x in v if x < 1000) / len(v), 4) if v else None
C["y2025_rows_ge_1000_gal"] = sum(1 for x in v if x >= 1000)
C["y2025_rows_volume_to_surface_water_gt0"] = sum(1 for r in c25 if (num(r["ESTIMATED_SPILL_VOLUME_THAT_DISCHARGED_TO_SURFACE_WATERS_(GAL)"]) or 0) > 0)
C["y2025_distinct_systems"] = len({r["WDID"] for r in c25})
C["note"] = "File holds Category 1 to 3 spills only; Category 4 (smallest) spills are reported separately. Dates begin June 2023 (current general order)."

# ---------------- Comparison table (2025 start dates) ----------------
E = J("echo_summary.json")
A = J("states_md_tx_nc_summary.json")
B = J("states_ny_ct_summary.json")
M = J("ma_and_overlap_summary.json")
T = J("objection_tests.json")
ct_sso = B["CT_by_calendar_year"]["SSO_bypass"].get("2025", 0)
ct_cso = B["CT_by_calendar_year"]["CSO"].get("2025", 0)
echo25 = E["y2025_current"]
echo_by_state = {}
with open(os.path.join(out, "echo_by_state_year.csv")) as f:
    for r in csv.DictReader(f):
        echo_by_state[r["jurisdiction"]] = int(r["y2025"])
rows = [
    # source, unit, raw rows 2025, de-duplicated events 2025, EPA current events 2025 for same state, notes
    ("TX", "Texas TCEQ SSO dataset (Socrata 8kc5-95uk)", "incident rows", A["TX"]["y2025_rows"], A["TX"]["y2025_distinct_incidents"], "SSO only; no CSO or bypass; data end 2026-08-29"),
    ("MD", "Maryland MDE reported sewer overflows (Socrata stgj-u72u)", "overflow rows", A["MD"]["y2025_rows"], A["MD"]["y2025_rows"] - A["MD"]["y2025_exact_dup_rows_beyond_first"], "SSO, CSO, bypass and 'unauthorized discharge' together"),
    ("NC", "North Carolina DWR SSO layer (ArcGIS)", "incident features", A["NC"]["y2025_features"], A["NC"]["y2025_distinct_incident_number"], "SSO only; layer rebuilt November 2026"),
    ("NY", "New York DEC SPRTK workbook", "notification rows", B["NY"]["y2025_notification_rows"], B["NY"]["y2025_pseudo_incidents"], "New/Update/Close notices; incidents reconstructed; December 2025 almost absent; includes permitted CSO discharges"),
    ("CT", "Connecticut DEEP Right-to-Know annual workbooks", "event rows", ct_sso + ct_cso, ct_sso + ct_cso, "%d sewage bypass/SSO rows + %d CSO outfall-group rows" % (ct_sso, ct_cso)),
    ("MA", "Massachusetts EEA portal sewage notifications (AMEND archive)", "report rows", M["MA"]["y2025_rows_all_classes"], M["MA"]["y2025_distinct_permit_outfall_day_union"], "public notification and verified report for the same discharge; de-duplicated = permit-outfall-days; about 97 percent of rows in the file come from CSO permittees"),
    ("CA", "California Water Boards Cat 1-3 spill flat file", "spill report rows", C["y2025_rows"], C["y2025_distinct_spill_event_ids"], "sanitary sewer spills, Category 1 to 3"),
]
with open(os.path.join(out, "comparison_2025.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["state", "state_source", "state_unit", "state_rows_2025", "state_deduplicated_2025", "epa_echo_current_events_2025_same_state", "notes"])
    for s, src, unit, raw, dd, note in rows:
        w.writerow([s, src, unit, raw, dd, echo_by_state.get(s, 0), note])
    w.writerow(["ALL", "EPA ECHO current-version file, all 24 jurisdictions", "events", echo25, echo25, echo25, "includes %d anticipated-bypass notices in all years; 16 jurisdictions have 2025 events" % E["current_anticipated_bypass_notices"]])

tot3_raw = sum(r[3] for r in rows[:3]); tot3_dd = sum(r[4] for r in rows[:3])
tot7_raw = sum(r[3] for r in rows); tot7_dd = sum(r[4] for r in rows)
head = {
    "echo_current_events_2025": echo25,
    "three_states_TX_MD_NC_rows_2025": tot3_raw, "three_states_dedup_2025": tot3_dd,
    "ratio_three_states_rows_to_echo": round(tot3_raw / echo25, 2), "ratio_three_states_dedup_to_echo": round(tot3_dd / echo25, 2),
    "seven_states_rows_2025": tot7_raw, "seven_states_dedup_2025": tot7_dd,
    "ratio_seven_states_dedup_to_echo": round(tot7_dd / echo25, 2),
    "echo_2025_events_in_those_seven_states": sum(echo_by_state.get(s, 0) for s in ("TX", "MD", "NC", "NY", "CT", "MA", "CA")),
    "threshold_1000_gal_three_states_2025": T["state_2025_counts_at_1000_gal_threshold"]["TX_rows_ge_1000"] + T["state_2025_counts_at_1000_gal_threshold"]["MD_rows_ge_1000"] + T["state_2025_counts_at_1000_gal_threshold"]["NC_rows_ge_1000"],
    "threshold_1000_gal_echo_2025": T["state_2025_counts_at_1000_gal_threshold"]["ECHO_rows_ge_1000"],
}
head["ratio_threshold_1000_gal"] = round(head["threshold_1000_gal_three_states_2025"] / head["threshold_1000_gal_echo_2025"], 2)

# ---------------- Population shares (Census Vintage 2025 estimates, July 1 2025) ----------------
pop = {}
with open(os.path.join(dl, "census/NST-EST2025-ALLDATA.csv"), encoding="latin-1", newline="") as f:
    for r in csv.DictReader(f):
        pop[r["NAME"]] = int(r["POPESTIMATE2025"])
US = pop["United States"]  # 50 states + DC
NAMES = {"TX": "Texas", "MD": "Maryland", "NC": "North Carolina", "NY": "New York", "CT": "Connecticut", "MA": "Massachusetts", "CA": "California",
         "IL": "Illinois", "GA": "Georgia", "MS": "Mississippi", "AZ": "Arizona", "RI": "Rhode Island", "SD": "South Dakota", "NH": "New Hampshire",
         "NE": "Nebraska", "DC": "District of Columbia", "KY": "Kentucky", "AK": "Alaska", "WA": "Washington", "IN": "Indiana", "VT": "Vermont",
         "FL": "Florida", "TN": "Tennessee", "NM": "New Mexico", "ID": "Idaho", "MN": "Minnesota", "UT": "Utah"}


def share(codes):
    return round(sum(pop[NAMES[c]] for c in codes) / US, 4)


verified = ["TX", "MD", "NC", "NY", "CT", "MA", "CA"]
echo_tot = {}
with open(os.path.join(out, "echo_by_state_year.csv")) as f:
    for r in csv.DictReader(f):
        echo_tot[r["jurisdiction"]] = (int(r["events_current_total"]), int(r["permits"]))
echo_broad = [s for s, (n, p) in echo_tot.items() if s in NAMES and n >= 100 and p >= 20]  # more than a handful of permits
echo_any = [s for s in echo_tot if s in NAMES]
P = {
    "us_population_2025_50_states_dc": US,
    "verified_state_portals_opened_today": verified,
    "share_us_pop_in_verified_state_portal_states": share(verified),
    "share_us_pop_TX_MD_NC_only": share(["TX", "MD", "NC"]),
    "echo_states_with_100plus_events_and_20plus_permits": sorted(echo_broad),
    "share_us_pop_in_those_echo_states": share(echo_broad),
    "share_us_pop_union_verified_portals_and_broad_echo": share(sorted(set(verified) | set(echo_broad))),
    "share_us_pop_any_state_with_any_echo_event": share(echo_any),
    "candidate_states_not_verified_today": ["WA", "VT", "FL", "GA", "TN", "IN"],
    "share_if_unverified_candidates_WA_VT_FL_TN_added": share(sorted(set(verified) | set(echo_broad) | {"WA", "VT", "FL", "TN"})),
    "note": "Population living in a state is not population served by a sewer system that reports; shares are an upper bound on coverage. Puerto Rico and territories are outside the denominator.",
}
per = {}
for s, src, unit, raw, dd, note in rows:
    per[s + "_state_dedup_per_100k"] = round(dd / pop[NAMES[s]] * 1e5, 1)
for s in ("IL", "GA", "RI", "SD", "NH", "NE", "DC", "AZ"):
    per[s + "_echo_per_100k"] = round(echo_by_state.get(s, 0) / pop[NAMES[s]] * 1e5, 1)
P["events_2025_per_100k_residents"] = per

R = {"CA": C, "headline": head, "population": P}
json.dump(R, open(os.path.join(out, "ca_comparison_population.json"), "w"), indent=1, sort_keys=True)
print(json.dumps(R, indent=1, sort_keys=True))
print(open(os.path.join(out, "comparison_2025.csv")).read())

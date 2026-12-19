#!/usr/bin/env python3
"""Tabulate EPA ECHO sewer overflow / bypass event file by jurisdiction and year.

Usage: python3 -I 01_echo.py <dir with unzipped ECHO CSVs> <output dir>
Source zip: https://echo.epa.gov/files/echodownloads/all_sewer_overflow_and_collection_systems_tables.zip
"""
import csv, sys, json, os, collections

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
csv.field_size_limit(10**9)


def rows(name):
    with open(os.path.join(src, name), encoding="utf-8", errors="replace", newline="") as f:
        yield from csv.DictReader(f)


ev = list(rows("sewer_overflow_bypass_event.csv"))
rep = list(rows("sewer_overflow_bypass_report.csv"))
typ = list(rows("sewer_overflow_bypass_type.csv"))

# type codes per event key (an event can carry more than one type)
types = collections.defaultdict(set)
for t in typ:
    types[t["sewer_overflow_bypass_event_key"]].add(t["sewer_overflow_bypass_type_code"])

repidx = {(r["permit_identifier"], r["program_report_form_set_id"], r["program_report_form_id"]): r for r in rep}

S = {}
S["event_rows_all_versions"] = len(ev)
S["report_rows_all_versions"] = len(rep)
S["unique_event_keys"] = len({e["sewer_overflow_bypass_event_key"] for e in ev})
cur = [e for e in ev if e["current_report_form_flag"] == "Y"]
S["event_rows_current_flag_Y"] = len(cur)
S["event_rows_current_flag_N_superseded"] = len(ev) - len(cur)
S["report_rows_current_flag_Y"] = sum(1 for r in rep if r["current_report_form_flag"] == "Y")
S["permits_all"] = len({e["permit_identifier"] for e in ev})
S["permits_current"] = len({e["permit_identifier"] for e in cur})
S["jurisdictions_all"] = len({e["permit_identifier"][:2] for e in ev})
S["jurisdictions_current"] = len({e["permit_identifier"][:2] for e in cur})
S["transaction_type_all"] = dict(collections.Counter(e["transaction_type"] for e in ev))
S["reporting_requirement_current"] = dict(collections.Counter(e["sewer_overflow_reporting_requirement_desc"] or "(blank)" for e in cur))


def yr(e):
    return (e["sewer_overflow_bypass_start_datetime"] or "")[:4] or "none"


def tclass(e):
    t = types.get(e["sewer_overflow_bypass_event_key"], set())
    return "+".join(sorted(t)) if t else "none"


S["type_current"] = dict(collections.Counter(tclass(e) for e in cur))
S["start_year_all_versions"] = dict(sorted(collections.Counter(yr(e) for e in ev).items()))
S["start_year_current"] = dict(sorted(collections.Counter(yr(e) for e in cur).items()))
S["current_with_coordinates"] = sum(1 for e in cur if e["latitude_measure"] and e["longitude_measure"])
S["current_with_volume"] = sum(1 for e in cur if e["sewer_overflow_bypass_discharge_volume_gallons"])
S["all_with_coordinates"] = sum(1 for e in ev if e["latitude_measure"] and e["longitude_measure"])
S["all_with_volume"] = sum(1 for e in ev if e["sewer_overflow_bypass_discharge_volume_gallons"])
S["max_start_datetime_current"] = max(e["sewer_overflow_bypass_start_datetime"] for e in cur)

# anticipated bypass notices are notices of planned work, not spills
# use the description: in the file, code 4 carries "Anticipated bypass notice" and code 3 the wet-weather CSO label,
# the reverse of the numbering in the column metadata file
ant = [e for e in cur if (e["sewer_overflow_reporting_requirement_desc"] or "") == "Anticipated bypass notice"]
S["current_anticipated_bypass_notices"] = len(ant)

# 2025 figures under several definitions
S["y2025_all_versions"] = sum(1 for e in ev if yr(e) == "2025")
S["y2025_current"] = sum(1 for e in cur if yr(e) == "2025")
antk = {e["sewer_overflow_bypass_event_key"] for e in ant}
S["y2025_current_excl_anticipated"] = sum(1 for e in cur if yr(e) == "2025" and e["sewer_overflow_bypass_event_key"] not in antk)
S["reporting_requirement_code_vs_desc_all_rows"] = {"%s|%s" % k: v for k, v in collections.Counter((e["sewer_overflow_bypass_reporting_requirement_code"], e["sewer_overflow_reporting_requirement_desc"]) for e in ev).items()}
c25 = [e for e in cur if yr(e) == "2025"]
S["y2025_current_by_type"] = dict(collections.Counter(tclass(e) for e in c25))
S["y2025_current_jurisdictions"] = len({e["permit_identifier"][:2] for e in c25})
S["y2025_current_permits"] = len({e["permit_identifier"] for e in c25})
S["y2025_current_SSO_only_or_incl"] = sum(1 for e in c25 if "SSO" in types.get(e["sewer_overflow_bypass_event_key"], set()))

# state x year (current versions)
st = collections.defaultdict(collections.Counter)
stp = collections.defaultdict(set)
for e in cur:
    s = e["permit_identifier"][:2]
    st[s][yr(e)] += 1
    st[s]["total"] += 1
    stp[s].add(e["permit_identifier"])
    for t in types.get(e["sewer_overflow_bypass_event_key"], {"none"}):
        st[s]["type_" + t] += 1
years = sorted({y for s in st for y in st[s] if y[:2] == "20" or y == "none"})
with open(os.path.join(out, "echo_by_state_year.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["jurisdiction", "permits", "events_current_total"] + ["y" + y for y in years] + ["type_SSO", "type_CSO", "type_BYP"])
    for s in sorted(st, key=lambda s: -st[s]["total"]):
        w.writerow([s, len(stp[s]), st[s]["total"]] + [st[s][y] for y in years] + [st[s]["type_SSO"], st[s]["type_CSO"], st[s]["type_BYP"]])

# concentration: share of current events in top jurisdictions and top permits
tot = len(cur)
top = sorted(st, key=lambda s: -st[s]["total"])
S["top5_jurisdictions_current"] = {s: st[s]["total"] for s in top[:5]}
S["top5_share_current"] = round(sum(st[s]["total"] for s in top[:5]) / tot, 4)
pc = collections.Counter(e["permit_identifier"] for e in cur)
S["top10_permits_share_current"] = round(sum(n for _, n in pc.most_common(10)) / tot, 4)
S["permits_per_jurisdiction_current"] = {s: len(stp[s]) for s in top}

# quarterly reports received (current reports, by received date)
q = collections.Counter()
qj = {}
for r in rep:
    if r["current_report_form_flag"] != "Y":
        continue
    d = r["program_report_received_date"]
    if not d:
        continue
    k = d[:4] + "Q" + str((int(d[5:7]) - 1) // 3 + 1)
    q[k] += 1
    qj.setdefault(k, set()).add(r["permit_identifier"][:2])
with open(os.path.join(out, "echo_reports_by_quarter.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["quarter_received", "current_reports", "jurisdictions_reporting_in_quarter", "cumulative_jurisdictions"])
    seen = set()
    for k in sorted(q):
        seen |= qj[k]
        w.writerow([k, q[k], len(qj[k]), len(seen)])

# submission channel
S["electronic_submission_type_current_reports"] = dict(collections.Counter(r["electr_submission_type_desc"] or "(blank)" for r in rep if r["current_report_form_flag"] == "Y"))

json.dump(S, open(os.path.join(out, "echo_summary.json"), "w"), indent=1, sort_keys=True)
print(json.dumps(S, indent=1, sort_keys=True))
print(open(os.path.join(out, "echo_by_state_year.csv")).read())
print(open(os.path.join(out, "echo_reports_by_quarter.csv")).read())

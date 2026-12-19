#!/usr/bin/env python3
"""Count Maryland, Texas and North Carolina state-portal sewer overflow records by year and type.

Usage: python3 -I 02_states_md_tx_nc.py <dl dir> <output dir>
Inputs (fetched by fetch.sh):
  md/md_stgj-u72u.csv   https://opendata.maryland.gov/resource/stgj-u72u.csv
  tx/tx_8kc5-95uk.csv   https://data.texas.gov/resource/8kc5-95uk.csv
  nc/nc_*.json          ArcGIS FeatureServer pages (personal-name fields not requested)
"""
import csv, sys, json, os, glob, collections, datetime

dl, out = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
S = {}
by_year = collections.defaultdict(dict)


def num(x):
    try:
        return float(x)
    except Exception:
        return None


# ---------------- Maryland ----------------
md = list(csv.DictReader(open(os.path.join(dl, "md/md_stgj-u72u.csv"), encoding="utf-8", errors="replace", newline="")))
m = {}
m["rows"] = len(md)
m["min_start"] = min(r["start_date"] for r in md if r["start_date"])[:10]
m["max_start"] = max(r["start_date"] for r in md if r["start_date"])[:10]
m["by_year"] = dict(sorted(collections.Counter(r["start_date"][:4] or "none" for r in md).items()))
m["by_type_all"] = dict(collections.Counter(r["overflow_type"] or "(blank)" for r in md))
m25 = [r for r in md if r["start_date"][:4] == "2025"]
m["y2025_rows"] = len(m25)
m["y2025_by_type"] = dict(collections.Counter(r["overflow_type"] or "(blank)" for r in m25))
m["y2025_with_volume"] = sum(1 for r in m25 if num(r["discharge_volume"]) is not None)
m["y2025_volume_gt0"] = sum(1 for r in m25 if (num(r["discharge_volume"]) or 0) > 0)
m["y2025_distinct_npdes"] = len({r["npdes_no"] for r in m25})
m["y2025_distinct_owners"] = len({r["owner_name"].strip().upper() for r in m25})
# duplicates: same permit, date, time, address
k = collections.Counter((r["npdes_no"], r["start_date"], r["start_time"], r["overflow_address"].strip().upper()) for r in m25)
m["y2025_exact_dup_rows_beyond_first"] = sum(n - 1 for n in k.values() if n > 1)
m["y2025_distinct_permit_day"] = len({(r["npdes_no"], r["start_date"][:10]) for r in m25})
m["with_coordinates_all"] = sum(1 for r in md if r.get("overflow_latitude"))
# concentration by owner
oc = collections.Counter(r["owner_name"].strip().upper() for r in m25)
m["y2025_top1_owner_share"] = round(oc.most_common(1)[0][1] / len(m25), 4)
m["y2025_top5_owner_share"] = round(sum(n for _, n in oc.most_common(5)) / len(m25), 4)
vols = sorted(num(r["discharge_volume"]) for r in m25 if (num(r["discharge_volume"]) or 0) > 0)
m["y2025_median_volume_gal"] = vols[len(vols) // 2] if vols else None
m["y2025_share_volume_lt_1000_gal"] = round(sum(1 for v in vols if v < 1000) / len(vols), 4) if vols else None
m["y2025_total_volume_gal"] = sum(vols)
m["y2025_npdes_prefix"] = dict(collections.Counter((r["npdes_no"] or "(blank)")[:3] for r in m25).most_common(8))
S["MD"] = m

# ---------------- Texas ----------------
tx = list(csv.DictReader(open(os.path.join(dl, "tx/tx_8kc5-95uk.csv"), encoding="utf-8", errors="replace", newline="")))
t = {}
t["rows"] = len(tx)
t["distinct_incident_numbers"] = len({r["incident_number"] for r in tx})
t["min_start"] = min(r["start_date"] for r in tx if r["start_date"])[:10]
t["max_start"] = max(r["start_date"] for r in tx if r["start_date"])[:10]
t["max_received"] = max(r["received_date"] for r in tx if r["received_date"])[:10]
t["by_year"] = dict(sorted(collections.Counter(r["start_date"][:4] or "none" for r in tx).items()))
t25 = [r for r in tx if r["start_date"][:4] == "2025"]
t["y2025_rows"] = len(t25)
t["y2025_distinct_incidents"] = len({r["incident_number"] for r in t25})
t["y2025_by_month"] = dict(sorted(collections.Counter(r["start_date"][:7] for r in t25).items()))
t["y2026_by_month"] = dict(sorted(collections.Counter(r["start_date"][:7] for r in tx if r["start_date"][:4] == "2026").items()))
t["y2025_material_type"] = dict(collections.Counter(r["material_type"] or "(blank)" for r in t25).most_common(6))
t["y2025_status"] = dict(collections.Counter(r["status_code"] or "(blank)" for r in t25))
t["y2025_amount_unit"] = dict(collections.Counter(r["amount_unit"] or "(blank)" for r in t25))
t["y2025_distinct_entities"] = len({r["regulated_entity_number"] for r in t25})
ec = collections.Counter(r["regulated_entity_number"] for r in t25)
t["y2025_top1_entity_share"] = round(ec.most_common(1)[0][1] / len(t25), 4)
t["y2025_top5_entity_share"] = round(sum(n for _, n in ec.most_common(5)) / len(t25), 4)
vols = sorted(num(r["amount"]) for r in t25 if (num(r["amount"]) or 0) > 0 and r["amount_unit"].upper().startswith("GAL"))
t["y2025_rows_volume_gt0_gallons"] = len(vols)
t["y2025_median_volume_gal"] = vols[len(vols) // 2] if vols else None
t["y2025_share_volume_lt_1000_gal"] = round(sum(1 for v in vols if v < 1000) / len(vols), 4) if vols else None
t["y2025_total_volume_gal"] = sum(vols)
t["y2025_water_body_not_provided"] = sum(1 for r in t25 if "NO WATER BODY" in (r["receiving_water_body"] or "").upper() or not r["receiving_water_body"])
# received lag (days) for 2025 incidents
lags = []
for r in t25:
    try:
        a = datetime.date.fromisoformat(r["start_date"][:10]); b = datetime.date.fromisoformat(r["received_date"][:10])
        lags.append((b - a).days)
    except Exception:
        pass
lags.sort()
t["y2025_received_lag_days_median"] = lags[len(lags) // 2] if lags else None
t["y2025_received_lag_days_p90"] = lags[int(len(lags) * 0.9)] if lags else None
# rows that share entity + start date (possible multi-location reports)
t["y2025_distinct_entity_day"] = len({(r["regulated_entity_number"], r["start_date"][:10]) for r in t25})
t["y2025_rows_with_permit_listed"] = sum(1 for r in t25 if r.get("list_of_permits"))
S["TX"] = t

# ---------------- North Carolina ----------------
nc = []
for f in sorted(glob.glob(os.path.join(dl, "nc/nc_*.json"))):
    nc += [x["attributes"] for x in json.load(open(f))["features"]]


def d(ms):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc) if ms is not None else None


n = {}
n["features"] = len(nc)
n["distinct_objectid"] = len({r["objectid"] for r in nc})
n["distinct_incident_number"] = len({r["incident_number"] for r in nc if r["incident_number"]})
n["blank_incident_number"] = sum(1 for r in nc if not r["incident_number"])
n["blank_start_date"] = sum(1 for r in nc if r["start_date"] is None)
sd = [d(r["start_date"]) for r in nc if r["start_date"] is not None]
n["min_start"] = str(min(sd).date()); n["max_start"] = str(max(sd).date())
n["by_year_start_utc"] = dict(sorted(collections.Counter(str(x.year) for x in sd).items()))
# Eastern-time sensitivity: shift by -5h
n["by_year_start_utc_minus5"] = dict(sorted(collections.Counter(str((x - datetime.timedelta(hours=5)).year) for x in sd).items()))
n["by_year_incident_number_prefix"] = dict(sorted(collections.Counter((r["incident_number"] or "none")[:4] for r in nc).items()))
n25 = [r for r in nc if r["start_date"] is not None and d(r["start_date"]).year == 2025]
n["y2025_features"] = len(n25)
n["y2025_distinct_incident_number"] = len({r["incident_number"] for r in n25 if r["incident_number"]})
n["y2025_blank_incident_number"] = sum(1 for r in n25 if not r["incident_number"])
dupc = collections.Counter(r["incident_number"] for r in n25 if r["incident_number"])
n["y2025_rows_beyond_first_per_incident_number"] = sum(c - 1 for c in dupc.values() if c > 1)
n["y2025_by_month"] = dict(sorted(collections.Counter(d(r["start_date"]).strftime("%Y-%m") for r in n25).items()))
n["y2025_storm_named"] = dict(collections.Counter(r["storm"] or "(none)" for r in n25).most_common(6))
vols = sorted(r["volume"] for r in n25 if (r["volume"] or 0) > 0)
n["y2025_rows_volume_gt0"] = len(vols)
n["y2025_median_volume_gal"] = vols[len(vols) // 2] if vols else None
n["y2025_share_volume_lt_1000_gal"] = round(sum(1 for v in vols if v < 1000) / len(vols), 4) if vols else None
n["y2025_total_volume_gal"] = sum(vols)
n["y2025_waterbody_type"] = dict(collections.Counter(r["waterbody_type"] or "(blank)" for r in n25))
n["y2025_distinct_permits"] = len({(r["permit_with_name"] or "").split(" - ")[0] for r in n25})
n["permit_prefix_all"] = dict(collections.Counter((r["permit_with_name"] or "(blank)")[:4] for r in nc).most_common(6))
cd = [d(r["CreationDate"]) for r in nc if r["CreationDate"]]
n["min_creation"] = str(min(cd).date()); n["max_creation"] = str(max(cd).date())
n["creation_by_year"] = dict(sorted(collections.Counter(str(x.year) for x in cd).items()))
S["NC"] = n

S["sum_2025_MD_TX_NC"] = m["y2025_rows"] + t["y2025_rows"] + n["y2025_features"]
json.dump(S, open(os.path.join(out, "states_md_tx_nc_summary.json"), "w"), indent=1, sort_keys=True)
print(json.dumps(S, indent=1, sort_keys=True))

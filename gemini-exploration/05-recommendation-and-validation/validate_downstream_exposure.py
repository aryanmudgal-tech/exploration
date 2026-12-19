#!/usr/bin/env python3
"""
Empirical Validation Stage 2: Live Geospatial Downhill-Exposure Screening Probe
Tests 10 real overdue/uninspected material-storage non-High-Hazard U.S. dams from
the live 2026-12-17 USACE NID dataset using two authoritative U.S. government APIs:
  1. USGS 3DEP Elevation Point Query Service (https://epqs.nationalmap.gov/v1/json)
     to determine dam elevation and the steepest downhill drainage azimuth (8 compass bearings
     at 400m and 900m), excluding uphill ridges/bluffs, plus physical elevation verification
     of downstream structures.
  2. USACE National Structure Inventory (NSI 2022) REST API
     (https://nsi.sec.usace.army.mil/nsiapi/structures)
     to enumerate real U.S. structures (residential, mobile homes, schools, commercial),
     estimated daytime/nighttime population, replacement value, median year built, and
     ground elevation within 1.5 km of each dam and specifically inside the downhill valley sector.

NOTE: This is an empirical viability screening probe (proof-of-concept). It is NOT
a 2D hydrodynamic dam-breach inundation model or official Emergency Action Plan (EAP).
"""

import json
import math
import time
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SAMPLE_DAMS = [
    {
        "nid_id": "VA059052",
        "name": "Fox Lair Regional Pond Embankment",
        "state": "Virginia",
        "county": "Fairfax",
        "hazard": "Undetermined",
        "height_ft": 27.0,
        "storage_acft": 216.0,
        "last_inspection": "None/Blank",
        "condition": "Not Rated",
        "eap": "No",
        "lat": 38.7938,
        "lon": -77.2625,
    },
    {
        "nid_id": "VA107111",
        "name": "Tarara Winery Dam",
        "state": "Virginia",
        "county": "Loudoun",
        "hazard": "Undetermined",
        "height_ft": 60.0,
        "storage_acft": 312.6,
        "last_inspection": "None/Blank",
        "condition": "Not Rated",
        "eap": "No",
        "lat": 39.2379,
        "lon": -77.4813,
    },
    {
        "nid_id": "TX00612",
        "name": "Hickory Creek WS SCS Site 14 Dam",
        "state": "Texas",
        "county": "Denton",
        "hazard": "Low",
        "height_ft": 28.0,
        "storage_acft": 1576.0,
        "last_inspection": "2013-05-16",
        "condition": "Not Rated",
        "eap": "Not Required",
        "lat": 33.159393,
        "lon": -97.218012,
    },
    {
        "nid_id": "TX01136",
        "name": "East Fork Above Lavon WS SCS Site 8b1 Dam",
        "state": "Texas",
        "county": "Collin",
        "hazard": "Low",
        "height_ft": 45.0,
        "storage_acft": 1512.0,
        "last_inspection": "2013-05-23",
        "condition": "Not Rated",
        "eap": "Not Required",
        "lat": 33.352551,
        "lon": -96.72144,
    },
    {
        "nid_id": "TX00604",
        "name": "Little Elm Laterals WS SCS Site 17 Dam",
        "state": "Texas",
        "county": "Denton",
        "hazard": "Low",
        "height_ft": 29.0,
        "storage_acft": 1156.0,
        "last_inspection": "None/Blank",
        "condition": "Not Rated",
        "eap": "Not Required",
        "lat": 33.360916,
        "lon": -96.837812,
    },
    {
        "nid_id": "GA00558",
        "name": "Settingdown Creek WS Str # 11",
        "state": "Georgia",
        "county": "Forsyth",
        "hazard": "Low",
        "height_ft": 34.0,
        "storage_acft": 1967.0,
        "last_inspection": "2005-06-01",
        "condition": "Not Rated",
        "eap": "Not Required",
        "lat": 34.265833,
        "lon": -84.140556,
    },
    {
        "nid_id": "GA00035",
        "name": "Mill - Canton Creek W/S Str. #4 Dam",
        "state": "Georgia",
        "county": "Cherokee",
        "hazard": "Low",
        "height_ft": 32.0,
        "storage_acft": 1155.0,
        "last_inspection": "1999-01-01",
        "condition": "Not Rated",
        "eap": "Not Required",
        "lat": 34.210278,
        "lon": -84.377222,
    },
    {
        "nid_id": "GA01520",
        "name": "Cowart Lake Dam",
        "state": "Georgia",
        "county": "Fulton",
        "hazard": "Low",
        "height_ft": 33.0,
        "storage_acft": 3401.0,
        "last_inspection": "2017-05-11",
        "condition": "Not Rated",
        "eap": "Not Required",
        "lat": 33.67,
        "lon": -84.542222,
    },
    {
        "nid_id": "TX06947",
        "name": "Lower Greens Bayou Regional Detention Facility",
        "state": "Texas",
        "county": "Harris",
        "hazard": "Low",
        "height_ft": 47.0,
        "storage_acft": 4684.0,
        "last_inspection": "2011-02-18",
        "condition": "Not Rated",
        "eap": "Not Required",
        "lat": 29.85948,
        "lon": -95.231671,
    },
    {
        "nid_id": "NC00760",
        "name": "Williams Lake Dam #4",
        "state": "North Carolina",
        "county": "Moore",
        "hazard": "Low",
        "height_ft": 35.0,
        "storage_acft": 222.0,
        "last_inspection": "2019-12-12",
        "condition": "Not Rated",
        "eap": "No",
        "lat": 35.2928,
        "lon": -79.6737,
    },
]


def dest_point(lat: float, lon: float, bearing_deg: float, dist_m: float):
    r = 6371000.0
    lat1 = math.radians(lat)
    lon1 = math.radians(lon)
    brng = math.radians(bearing_deg)
    d = dist_m / r
    lat2 = math.asin(math.sin(lat1) * math.cos(d) + math.cos(lat1) * math.sin(d) * math.cos(brng))
    lon2 = lon1 + math.atan2(
        math.sin(brng) * math.sin(d) * math.cos(lat1),
        math.cos(d) - math.sin(lat1) * math.sin(lat2),
    )
    return math.degrees(lat2), math.degrees(lon2)


def haversine_m_and_bearing(lat1: float, lon1: float, lat2: float, lon2: float):
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    dist = 2 * r * math.asin(math.sqrt(a))
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    brng = (math.degrees(math.atan2(y, x)) + 360.0) % 360.0
    return dist, brng


def angle_diff(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return 360.0 - d if d > 180.0 else d


def query_usgs_elev_m(lat: float, lon: float):
    url = f"https://epqs.nationalmap.gov/v1/json?x={lon:.6f}&y={lat:.6f}&wkid=4326&units=Meters"
    req = urllib.request.Request(url, headers={"User-Agent": "DamCreepValidationPoC/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                val = data.get("value")
                if val is not None and float(val) > -1000:
                    return float(val)
        except Exception:
            time.sleep(0.5 * (attempt + 1))
    return None


def query_nsi_structures(lat: float, lon: float, radius_m: float = 1600.0):
    dlat = radius_m / 111320.0
    dlon = radius_m / (111320.0 * math.cos(math.radians(lat)))
    minx, maxx = lon - dlon, lon + dlon
    miny, maxy = lat - dlat, lat + dlat
    # USACE NSI bbox takes a closed 5-vertex polygon ring of lon,lat pairs
    ring = f"{minx:.6f},{miny:.6f},{minx:.6f},{maxy:.6f},{maxx:.6f},{maxy:.6f},{maxx:.6f},{miny:.6f},{minx:.6f},{miny:.6f}"
    url = f"https://nsi.sec.usace.army.mil/nsiapi/structures?bbox={ring}&fmt=fc"
    req = urllib.request.Request(url, headers={"User-Agent": "DamCreepValidationPoC/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
                return payload.get("features", [])
        except Exception:
            time.sleep(1.0 * (attempt + 1))
    return []


def safe_float(val, default=0.0):
    try:
        return float(val) if val is not None else default
    except (TypeError, ValueError):
        return default


def main():
    results = []
    printed_schema = False

    with ThreadPoolExecutor(max_workers=6) as pool:
        for dam in SAMPLE_DAMS:
            lat, lon = dam["lat"], dam["lon"]

            # Query dam elevation + 16 radial elevation points in parallel via USGS 3DEP
            radial_points = [(lat, lon)]
            bearings = list(range(0, 360, 45))
            for b in bearings:
                radial_points.append(dest_point(lat, lon, b, 400.0))
                radial_points.append(dest_point(lat, lon, b, 900.0))

            elev_futs = [pool.submit(query_usgs_elev_m, p[0], p[1]) for p in radial_points]
            nsi_fut = pool.submit(query_nsi_structures, lat, lon, 1600.0)

            elevs = [f.result() for f in elev_futs]
            features = nsi_fut.result()

            dam_elev = elevs[0]
            bearing_drops = {}
            for idx, b in enumerate(bearings):
                e1 = elevs[1 + 2 * idx]
                e2 = elevs[2 + 2 * idx]
                if dam_elev is not None and e1 is not None and e2 is not None:
                    drop = (dam_elev - e1) + 0.7 * (dam_elev - e2)
                    bearing_drops[b] = {
                        "elev_400m": round(e1, 2),
                        "elev_900m": round(e2, 2),
                        "drop_score_m": round(drop, 2),
                    }

            downhill_azimuth = None
            max_drop = None
            if bearing_drops:
                downhill_azimuth = max(bearing_drops, key=lambda k: bearing_drops[k]["drop_score_m"])
                max_drop = bearing_drops[downhill_azimuth]

            if features and not printed_schema:
                sample_props = features[0].get("properties", {})
                print("Verified NSI Feature Property Keys:", sorted(sample_props.keys()), flush=True)
                printed_schema = True

            total_within_1500m = 0
            downhill_all = []
            downhill_physically_lower = []
            occ_counts_lower = Counter()

            dam_elev_ft = dam_elev * 3.28084 if dam_elev is not None else None

            for feat in features:
                geom = feat.get("geometry", {})
                coords = geom.get("coordinates", [])
                if len(coords) < 2:
                    continue
                slon, slat = float(coords[0]), float(coords[1])
                dist, brng = haversine_m_and_bearing(lat, lon, slat, slon)
                if dist > 1500.0 or dist < 40.0:
                    continue
                total_within_1500m += 1

                if downhill_azimuth is not None and angle_diff(brng, downhill_azimuth) <= 50.0:
                    props = feat.get("properties", {})
                    # NSI ground_elv is in feet (NAVD88) — verify physically lower than dam by >= 3 ft (~1m)
                    g_elv_ft = safe_float(props.get("ground_elv"), default=None)
                    pop_night = safe_float(props.get("pop2amu65")) + safe_float(props.get("pop2amo65"))
                    pop_day = safe_float(props.get("pop2pmu65")) + safe_float(props.get("pop2pmo65"))
                    val_struct = safe_float(props.get("val_struct"))
                    occtype = str(props.get("occtype") or "UNKNOWN")
                    med_yr_blt = props.get("med_yr_blt")

                    rec = {
                        "dist_m": round(dist, 1),
                        "lat": round(slat, 6),
                        "lon": round(slon, 6),
                        "occtype": occtype,
                        "pop_night": round(pop_night, 1),
                        "pop_day": round(pop_day, 1),
                        "val_struct_usd": round(val_struct, 0),
                        "ground_elv_ft": round(g_elv_ft, 1) if g_elv_ft is not None else None,
                        "med_yr_blt": med_yr_blt,
                    }
                    downhill_all.append(rec)

                    if dam_elev_ft is not None and g_elv_ft is not None and g_elv_ft < (dam_elev_ft - 3.0):
                        rec["drop_below_dam_ft"] = round(dam_elev_ft - g_elv_ft, 1)
                        downhill_physically_lower.append(rec)
                        occ_counts_lower[occtype] += 1

            downhill_physically_lower.sort(key=lambda r: r["dist_m"])

            # Cross-check up to 5 closest physically-lower NSI structures directly via live USGS 3DEP EPQS
            spot_checks = []
            if downhill_physically_lower:
                sample_5 = downhill_physically_lower[:5]
                epqs_futs = [pool.submit(query_usgs_elev_m, s["lat"], s["lon"]) for s in sample_5]
                for s, fut in zip(sample_5, epqs_futs):
                    epqs_m = fut.result()
                    spot_checks.append({
                        **s,
                        "usgs_3dep_elev_m": round(epqs_m, 2) if epqs_m is not None else None,
                        "usgs_3dep_drop_below_dam_m": round(dam_elev - epqs_m, 2)
                        if (epqs_m is not None and dam_elev is not None) else None,
                    })

            pop_night_lower = round(sum(r["pop_night"] for r in downhill_physically_lower), 0)
            pop_day_lower = round(sum(r["pop_day"] for r in downhill_physically_lower), 0)
            val_total_lower = round(sum(r["val_struct_usd"] for r in downhill_physically_lower), 0)
            yr_vals = [int(r["med_yr_blt"]) for r in downhill_physically_lower if r["med_yr_blt"] and int(r["med_yr_blt"]) > 1800]
            median_yr_built_lower = sorted(yr_vals)[len(yr_vals) // 2] if yr_vals else None

            vol_m3 = dam["storage_acft"] * 1233.48184
            est_corridor_depth_m = round(vol_m3 / (250.0 * 1500.0), 2)

            res = {
                **dam,
                "usgs_dam_elev_m": round(dam_elev, 2) if dam_elev is not None else None,
                "usgs_dam_elev_ft": round(dam_elev_ft, 1) if dam_elev_ft is not None else None,
                "steepest_downhill_azimuth_deg": downhill_azimuth,
                "downhill_profile": max_drop,
                "nsi_structures_within_1500m_total": total_within_1500m,
                "nsi_structures_in_downhill_sector_1500m": len(downhill_all),
                "nsi_structures_downhill_and_physically_lower": len(downhill_physically_lower),
                "nsi_est_nighttime_pop_lower": int(pop_night_lower),
                "nsi_est_daytime_pop_lower": int(pop_day_lower),
                "nsi_est_structure_value_usd_lower": int(val_total_lower),
                "nsi_median_yr_built_lower": median_yr_built_lower,
                "nsi_occ_breakdown_lower_top6": dict(occ_counts_lower.most_common(6)),
                "nearest_physically_lower_m": downhill_physically_lower[0]["dist_m"] if downhill_physically_lower else None,
                "vol_conserving_corridor_depth_proxy_m": est_corridor_depth_m,
                "closest_5_usgs_verified_structures": spot_checks,
            }
            results.append(res)
            print(
                f"[{dam['nid_id']}] {dam['name']} ({dam['county']}, {dam['state']}) | "
                f"Haz={dam['hazard']} H={dam['height_ft']}ft V={dam['storage_acft']}ac-ft LastInsp={dam['last_inspection']} | "
                f"DamElev={res['usgs_dam_elev_m']}m Az={downhill_azimuth}deg | "
                f"NSI_1.5km={total_within_1500m} DownhillLower={len(downhill_physically_lower)} "
                f"(NightPop={int(pop_night_lower)}, Val=${int(val_total_lower):,}, MedYr={median_yr_built_lower}, Nearest={res['nearest_physically_lower_m']}m)",
                flush=True,
            )

    out_path = Path(__file__).parent / "live_downstream_exposure_results.json"
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved full results to {out_path}", flush=True)


if __name__ == "__main__":
    main()

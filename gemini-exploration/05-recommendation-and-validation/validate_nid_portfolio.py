#!/usr/bin/env python3
"""
Empirical Validation Stage 1: National Audit of Live USACE National Inventory of Dams (NID)
Source: https://nid.sec.usace.army.mil/api/nation/csv

Computes exact nationwide counts of material-storage non-High-Hazard dams
(Low, Significant, Undetermined) with missing/stale inspections, missing EAPs,
missing NID inundation maps, and proximity to cities — addressing Red-Team Audit 03's
hydrologic filtering requirements (excluding small farm ponds).
"""

import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


def parse_float(val: str):
    if not val:
        return None
    try:
        return float(val.replace(",", "").strip())
    except ValueError:
        return None


def parse_year(date_str: str):
    if not date_str or not date_str.strip():
        return None
    s = date_str.strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d", "%Y"):
        try:
            return datetime.strptime(s[:10], fmt).year
        except ValueError:
            continue
    # Fallback: extract 4-digit year if present
    for token in s.replace("/", "-").split("-"):
        if len(token) == 4 and token.isdigit():
            y = int(token)
            if 1800 <= y <= 2030:
                return y
    return None


def froehlich_2008_peak_q_cfs(height_ft: float, storage_acft: float) -> float:
    """
    Froehlich (1995/2008) empirical peak breach discharge estimate in cubic feet/sec (cfs).
    Formula (SI): Qp = 0.607 * Vw^0.295 * Hw^1.24  (m^3/s), where Vw in m^3, Hw in m.
    Returns cfs (1 m^3/s = 35.3147 cfs). Note: carries ~2x-3x empirical uncertainty (Wahl, USBR).
    """
    hw_m = height_ft * 0.3048
    vw_m3 = storage_acft * 1233.48184
    if hw_m <= 0 or vw_m3 <= 0:
        return 0.0
    qp_m3s = 0.607 * (vw_m3 ** 0.295) * (hw_m ** 1.24)
    return qp_m3s * 35.3147


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 validate_nid_portfolio.py <path_to_nid_nation.csv> [output_json]")
        sys.exit(1)

    csv_path = Path(sys.argv[1])
    out_json = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    with csv_path.open("r", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.reader(f)
        meta_row = next(reader)
        headers = next(reader)
        dict_reader = csv.DictReader(f, fieldnames=headers)

        total = 0
        hazard_counts = Counter()
        non_high_total = 0
        non_high_missing_height = 0
        non_high_missing_storage = 0
        non_high_missing_coords = 0
        non_high_missing_insp = 0

        # Material-storage non-High-Hazard dams (Red-Team filter: >=100 ac-ft AND >=20 ft)
        material_100 = []
        # Stricter tier: >=250 ac-ft AND >=25 ft
        material_250 = []

        state_material_100 = Counter()
        owner_material_100 = Counter()
        condition_material_100 = Counter()
        eap_material_100 = Counter()
        inundation_material_100 = Counter()
        insp_buckets_100 = Counter()

        high_poor_unsat = 0
        high_total = 0
        nrcs_total = 0
        nrcs_sig_high_stale5 = 0

        ref_year = 2026

        for row in dict_reader:
            total += 1
            haz = (row.get("Hazard Potential Classification") or "").strip() or "Blank/Missing"
            hazard_counts[haz] += 1

            cond = (row.get("Condition Assessment") or "").strip() or "Not Rated/Blank"
            eap = (row.get("EAP Prepared") or "").strip() or "Blank"
            inund = (row.get("Inundation Maps Added to NID?") or "").strip() or "Blank"
            lat = parse_float(row.get("Latitude", ""))
            lon = parse_float(row.get("Longitude", ""))
            h_ft = parse_float(row.get("NID Height (Ft)", "")) or parse_float(row.get("Dam Height (Ft)", ""))
            stor = parse_float(row.get("NID Storage (Acre-Ft)", "")) or parse_float(row.get("Max Storage (Acre-Ft)", ""))
            dist_city = parse_float(row.get("Distance to Nearest City (Miles)", ""))
            insp_year = parse_year(row.get("Last Inspection Date", ""))
            yr_comp = parse_year(row.get("Year Completed", ""))
            state = (row.get("State") or "").strip()
            owner_type = (row.get("Primary Owner Type") or "").strip() or "Unknown"
            nrcs_auth = (row.get("NRCS Watershed Dam Authorization") or "").strip()

            if haz == "High":
                high_total += 1
                if cond in ("Poor", "Unsatisfactory"):
                    high_poor_unsat += 1

            if nrcs_auth and nrcs_auth.lower() not in ("no", "none", "n/a"):
                nrcs_total += 1
                if haz in ("High", "Significant") and (insp_year is None or insp_year <= ref_year - 5):
                    nrcs_sig_high_stale5 += 1

            if haz in ("Low", "Significant", "Undetermined", "Blank/Missing"):
                non_high_total += 1
                if h_ft is None or h_ft <= 0:
                    non_high_missing_height += 1
                if stor is None or stor <= 0:
                    non_high_missing_storage += 1
                if lat is None or lon is None or lat == 0 or lon == 0:
                    non_high_missing_coords += 1
                if insp_year is None:
                    non_high_missing_insp += 1

                if (
                    lat is not None and lon is not None and lat != 0 and lon != 0
                    and h_ft is not None and h_ft >= 20.0
                    and stor is not None and stor >= 100.0
                ):
                    if insp_year is None:
                        insp_bucket = "Never/Blank"
                    elif insp_year <= 2016:
                        insp_bucket = "Stale (>10 yrs, <=2016)"
                    elif insp_year <= 2021:
                        insp_bucket = "Aging (5-10 yrs, 2017-2021)"
                    else:
                        insp_bucket = "Recent (2022-2026)"

                    rec = {
                        "nid_id": (row.get("NID ID") or "").strip(),
                        "name": (row.get("Dam Name") or "").strip(),
                        "state": state,
                        "county": (row.get("County") or "").strip(),
                        "city": (row.get("City") or "").strip(),
                        "dist_city_mi": dist_city,
                        "river": (row.get("River or Stream Name") or "").strip(),
                        "lat": lat,
                        "lon": lon,
                        "hazard": haz,
                        "height_ft": h_ft,
                        "storage_acft": stor,
                        "year_completed": yr_comp,
                        "last_inspection_date": (row.get("Last Inspection Date") or "").strip(),
                        "last_inspection_year": insp_year,
                        "insp_bucket": insp_bucket,
                        "condition": cond,
                        "eap": eap,
                        "inundation_map": inund,
                        "owner_type": owner_type,
                        "primary_dam_type": (row.get("Primary Dam Type") or "").strip(),
                        "froehlich_qp_cfs": round(froehlich_2008_peak_q_cfs(h_ft, stor), 1),
                    }
                    material_100.append(rec)
                    state_material_100[state] += 1
                    owner_material_100[owner_type] += 1
                    condition_material_100[cond] += 1
                    eap_material_100[eap] += 1
                    inundation_material_100[inund] += 1
                    insp_buckets_100[insp_bucket] += 1

                    if h_ft >= 25.0 and stor >= 250.0:
                        material_250.append(rec)

    # Identify suburban-proximate overdue/uninspected priority candidates
    suburban_priority = [
        d for d in material_250
        if d["dist_city_mi"] is not None and 0.0 < d["dist_city_mi"] <= 3.0
        and (d["last_inspection_year"] is None or d["last_inspection_year"] <= 2019)
        and d["eap"].lower() != "yes"
        and d["inundation_map"].lower() != "yes"
    ]
    suburban_priority.sort(key=lambda x: (-x["storage_acft"], -x["height_ft"]))

    # Also find suburban Low/Undetermined specifically in fast-growing Sunbelt/suburban states
    sunbelt_states = {"Texas", "North Carolina", "Georgia", "South Carolina", "Florida", "Tennessee", "Virginia", "Colorado", "Utah", "Arizona", "Alabama", "Ohio", "Indiana", "Missouri"}
    sunbelt_low_candidates = [
        d for d in material_100
        if d["state"] in sunbelt_states
        and d["hazard"] in ("Low", "Undetermined", "Significant")
        and d["dist_city_mi"] is not None and 0.0 < d["dist_city_mi"] <= 2.5
        and d["storage_acft"] >= 200.0
        and d["height_ft"] >= 25.0
        and (d["last_inspection_year"] is None or d["last_inspection_year"] <= 2019)
        and d["eap"].lower() != "yes"
    ]
    # Sort by hazard priority (Low/Undetermined first) then proximity + storage
    sunbelt_low_candidates.sort(
        key=lambda x: (0 if x["hazard"] in ("Low", "Undetermined") else 1, x["dist_city_mi"], -x["storage_acft"])
    )

    summary = {
        "nid_data_last_updated": meta_row[1] if len(meta_row) > 1 else "unknown",
        "total_dams": total,
        "hazard_counts": dict(hazard_counts),
        "high_hazard_total": high_total,
        "high_hazard_poor_or_unsatisfactory": high_poor_unsat,
        "non_high_total": non_high_total,
        "non_high_data_completeness": {
            "missing_height": non_high_missing_height,
            "missing_height_pct": round(100.0 * non_high_missing_height / max(non_high_total, 1), 2),
            "missing_storage": non_high_missing_storage,
            "missing_storage_pct": round(100.0 * non_high_missing_storage / max(non_high_total, 1), 2),
            "missing_coords": non_high_missing_coords,
            "missing_inspection_date": non_high_missing_insp,
            "missing_inspection_date_pct": round(100.0 * non_high_missing_insp / max(non_high_total, 1), 2),
        },
        "material_storage_non_high_100acft_20ft": {
            "count": len(material_100),
            "by_hazard": dict(Counter(d["hazard"] for d in material_100)),
            "by_inspection_bucket": dict(insp_buckets_100),
            "by_eap": dict(eap_material_100),
            "by_inundation_map": dict(inundation_material_100),
            "by_condition": dict(condition_material_100),
            "by_owner_type_top8": dict(owner_material_100.most_common(8)),
            "by_state_top15": dict(state_material_100.most_common(15)),
            "without_eap_and_stale_or_never_inspected_5yr": sum(
                1 for d in material_100
                if d["eap"].lower() != "yes" and (d["last_inspection_year"] is None or d["last_inspection_year"] <= 2021)
            ),
            "without_inundation_map": sum(
                1 for d in material_100 if d["inundation_map"].lower() != "yes"
            ),
            "within_3mi_of_city": sum(
                1 for d in material_100 if d["dist_city_mi"] is not None and 0 < d["dist_city_mi"] <= 3.0
            ),
        },
        "material_storage_non_high_250acft_25ft": {
            "count": len(material_250),
            "by_hazard": dict(Counter(d["hazard"] for d in material_250)),
            "without_eap_and_stale_or_never_inspected_5yr": sum(
                1 for d in material_250
                if d["eap"].lower() != "yes" and (d["last_inspection_year"] is None or d["last_inspection_year"] <= 2021)
            ),
            "suburban_priority_count_3mi_stale_no_eap_no_fim": len(suburban_priority),
        },
        "sample_suburban_candidates_top25": sunbelt_low_candidates[:25],
    }

    print(json.dumps(summary, indent=2))
    if out_json:
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

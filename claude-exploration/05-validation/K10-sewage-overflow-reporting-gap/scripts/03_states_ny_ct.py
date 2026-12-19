#!/usr/bin/env python3
"""Count New York (SPRTK workbook) and Connecticut (annual Right-to-Know workbooks) records.

Usage: python3 -I 03_states_ny_ct.py <dl dir> <output dir>
NY: https://www.dec.ny.gov/fs/data/SPRTK_Data.xlsx  (rows are notifications; several per incident)
CT: files linked from https://portal.ct.gov/deep/municipal-wastewater/ct-sewage-right-to-know
    (file named for the publication year N holds calendar year N-1 events)
"""
import sys, os, json, re, glob, collections, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xlsx_min

dl, out = sys.argv[1], sys.argv[2]
S = {}


def to_date(v):
    if v is None:
        return None
    if isinstance(v, float):
        d = xlsx_min.excel_date(v)
        return d.date() if d else None
    s = str(v).strip()
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        try:
            return datetime.date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            return None
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        try:
            return datetime.date(int(m[3]), int(m[1]), int(m[2]))
        except ValueError:
            return None
    try:
        d = xlsx_min.excel_date(float(s))
        return d.date() if d else None
    except ValueError:
        return None


# ---------------- New York ----------------
# The workbook has 28 sheets and six header layouts (two sheets have no notification id,
# seven have no incident id, one legacy sheet "May _website" has neither and is skipped). Rows are notifications
# (New / Update / Close), several per discharge. Sheets from April 2025 onward carry no
# incident id, so a pseudo-incident key (facility id + start timestamp + street) is built
# for every row and validated against the real incident id where both exist.
ALIASES = {
    "nid": ["notification id", "notificationid"],
    "inc": ["incident id", "incidentid"],
    "status": ["notification status", "notificationstatus"],
    "permit": ["potw/poss id", "facility id", "facilityid"],
    "start": ["discharge start date", "start date", "sprtkstartdischargedatetime", "sprtkstartdischargedate"],
    "comp": ["system component", "systemcomponent"],
    "qty": ["quantity/volume", "quantity"],
    "treated": ["treated state", "treatedstate"],
    "stno": ["street number", "streetnumber"],
    "stname": ["street name", "streetname", "sprtkstreetname"],
}
MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}


def ny_date(v):
    d = to_date(v)
    if d:
        return d
    m = re.match(r"(\d{1,2})/([A-Za-z]{3})/(\d{4})", str(v or "").strip())
    if m and m[2].upper() in MON:
        try:
            return datetime.date(int(m[3]), MON[m[2].upper()], int(m[1]))
        except ValueError:
            return None
    return None


def sid(v):
    if v is None:
        return ""
    if isinstance(v, float):
        return str(int(v)) if v == int(v) else str(v)
    return str(v).strip()


wb = xlsx_min.Workbook(os.path.join(dl, "ny/SPRTK_Data.xlsx"))
ny = {"sheets": len(wb.sheets), "sheet_profile": {}}
notif = {}
raw_rows = 0
unparsed_sheets = []
for name, _, _ in wb.sheets:
    hdr = None
    n = 0
    nodate = 0
    for r in wb.rows(name):
        if hdr is None:
            cells = [str(x).strip().lower() if x is not None else "" for x in r]
            if any(c in cells for c in ALIASES["nid"] + ALIASES["inc"]):
                hdr = {}
                for key, names in ALIASES.items():
                    for i, c in enumerate(cells):
                        if c in names:
                            hdr[key] = i
                            break
            continue
        n += 1
        raw_rows += 1

        def g(key):
            i = hdr.get(key)
            return r[i] if i is not None and i < len(r) else None

        start = ny_date(g("start"))
        if start is None:
            nodate += 1
        rec = {
            "inc": sid(g("inc")),
            "start": start,
            "start_raw": sid(g("start")),
            "status": sid(g("status")),
            "permit": sid(g("permit")).upper(),
            "comp": sid(g("comp")),
            "treated": sid(g("treated")),
            "qty": sid(g("qty")),
            "sheet": name,
        }
        rec["pseudo"] = "|".join([rec["permit"], rec["start_raw"], sid(g("stno")).upper(), sid(g("stname")).upper()])
        notif[sid(g("nid")) or ("row%d" % raw_rows)] = rec
    if hdr is None:
        unparsed_sheets.append(name)
    ny["sheet_profile"][name] = {"rows": n, "has_incident_id": bool(hdr and "inc" in hdr), "rows_start_date_unparsed": nodate}
ny["sheets_without_recognised_header"] = unparsed_sheets
ny["notification_rows_raw"] = raw_rows
ny["distinct_notification_ids"] = len(notif)
ny["rows_start_date_unparsed"] = sum(1 for x in notif.values() if x["start"] is None)
alls = [x["start"] for x in notif.values() if x["start"]]
ny["min_start"], ny["max_start"] = str(min(alls)), str(max(alls))
ny["implausible_start_years"] = sum(1 for d in alls if d.year < 2019 or d.year > 2026)

# validate pseudo key against the real incident id where present (2021 to March 2025 sheets)
withid = [x for x in notif.values() if x["inc"]]
ny["validation_rows_with_incident_id"] = len(withid)
ny["validation_distinct_incident_ids"] = len({x["inc"] for x in withid})
ny["validation_distinct_pseudo_keys"] = len({x["pseudo"] for x in withid})

by_year = collections.defaultdict(lambda: {"notifications": 0, "inc": set(), "pseudo": set(), "pseudo_noncso": set(), "permits": collections.Counter(), "status": collections.Counter()})
for x in notif.values():
    y = str(x["start"].year) if x["start"] else "none"
    b = by_year[y]
    b["notifications"] += 1
    b["status"][x["status"] or "(blank)"] += 1
    if x["inc"]:
        b["inc"].add(x["inc"])
    b["pseudo"].add(x["pseudo"])
    if "CSO" not in x["comp"].upper() and not x["permit"].startswith("NYCDEPCSO"):
        b["pseudo_noncso"].add(x["pseudo"])
ny["by_start_year"] = {y: {"notification_rows": b["notifications"], "distinct_incident_ids_where_present": len(b["inc"]),
                           "pseudo_incidents": len(b["pseudo"]), "pseudo_incidents_non_cso_component": len(b["pseudo_noncso"]),
                           "status": dict(b["status"])}
                       for y, b in sorted(by_year.items())}
r25 = [x for x in notif.values() if x["start"] and x["start"].year == 2025]
ny["y2025_notification_rows"] = len(r25)
ny["y2025_pseudo_incidents"] = len({x["pseudo"] for x in r25})
ny["y2025_rows_status_New"] = sum(1 for x in r25 if x["status"].lower() == "new")
ny["y2025_citywide_nyc_cso_notification_rows"] = sum(1 for x in r25 if x["permit"].startswith("NYCDEPCSO"))
ny["y2025_citywide_nyc_cso_pseudo_incidents"] = len({x["pseudo"] for x in r25 if x["permit"].startswith("NYCDEPCSO")})
ny["y2025_distinct_facility_ids"] = len({x["permit"] for x in r25})
pc = collections.Counter()
seen = set()
for x in r25:
    if x["pseudo"] not in seen:
        seen.add(x["pseudo"]); pc[x["permit"]] += 1
ny["y2025_top1_facility_share_of_pseudo_incidents"] = round(pc.most_common(1)[0][1] / len(seen), 4)
ny["y2025_top5_facility_share_of_pseudo_incidents"] = round(sum(n for _, n in pc.most_common(5)) / len(seen), 4)
last = {}
for x in r25:
    last[x["pseudo"]] = x
ny["y2025_pseudo_incident_volume_form"] = dict(collections.Counter(
    "rate (gallons per minute/hour/day)" if re.search(r"per (minute|hour|day)", v["qty"], re.I) else ("total gallons" if re.search(r"gallon", v["qty"], re.I) else "other/blank")
    for v in last.values()))
ny["y2025_pseudo_incidents_by_month"] = dict(sorted(collections.Counter(v["start"].strftime("%Y-%m") for v in last.values()).items()))
ny["y2025_rows_by_sheet"] = dict(collections.Counter(x["sheet"] for x in r25))
S["NY"] = ny

# ---------------- Connecticut ----------------
ct = {}
for f in sorted(glob.glob(os.path.join(dl, "ct/*-sso-*.xlsx")) + glob.glob(os.path.join(dl, "ct/*-cso-*.xlsx"))):
    base = os.path.basename(f)
    kind = "CSO" if "-cso-" in base else "SSO_bypass"
    wbk = xlsx_min.Workbook(f)
    rows = 0
    years = collections.Counter()
    reach = collections.Counter()
    itype = collections.Counter()
    sheets = 0
    for name, _, _ in wbk.sheets:
        if "SUMMARY" in name.upper():
            continue
        sheets += 1
        hdr = None
        for r in wbk.rows(name):
            cells = [str(x).strip() if x is not None else "" for x in r]
            if hdr is None:
                if "Status" in cells:
                    hdr = {c: i for i, c in enumerate(cells) if c}
                    dcol = next((i for c, i in hdr.items() if c.startswith("Date Bypass Began") or c == "Date Activated"), None)
                continue
            if dcol is None or dcol >= len(r):
                continue
            d = to_date(r[dcol])
            if d is None:
                continue  # total lines and blank rows
            rows += 1
            years[str(d.year)] += 1
            if "Reach Waterbody" in hdr and hdr["Reach Waterbody"] < len(r):
                reach[str(r[hdr["Reach Waterbody"]] or "(blank)").strip()] += 1
            if "Incident Type" in hdr and hdr["Incident Type"] < len(r):
                itype[str(r[hdr["Incident Type"]] or "(blank)").strip()] += 1
    ct[base] = {"kind": kind, "utility_sheets": sheets, "event_rows": rows, "by_start_year": dict(sorted(years.items())),
                "reach_waterbody": dict(reach), "incident_type": dict(itype.most_common(5))}
S["CT"] = ct
tot = collections.defaultdict(lambda: collections.Counter())
for base, v in ct.items():
    for y, n in v["by_start_year"].items():
        tot[v["kind"]][y] += n
S["CT_by_calendar_year"] = {k: dict(sorted(v.items())) for k, v in tot.items()}

json.dump(S, open(os.path.join(out, "states_ny_ct_summary.json"), "w"), indent=1, sort_keys=True, default=str)
print(json.dumps(S, indent=1, sort_keys=True, default=str))

#!/usr/bin/env python3
"""Sample the CourtListener dockets bulk file with HTTP Range requests and keep federal-district rows.
Usage: python3 -I 02_sample_dockets.py DL_DIR N_CHUNKS CHUNK_BYTES
The dockets file (5.1 GB bz2) is too large for the 500 MB download limit, so this fetches N evenly spaced
byte ranges, splits each into bzip2 blocks with the stock `bzip2recover` tool (blocks are independently
decodable), decompresses complete blocks, re-synchronises on the first row start and parses the CSV.
Rows are stored in heap order (not id order), so byte ranges are approximately a random slice of the table.
Output: DL_DIR/dockets_sample.tsv (federal district rows only, selected columns) and DL_DIR/dockets_sample_stats.json.
Raw chunks are deleted after parsing.
"""
import bz2, csv, glob, io, json, os, re, subprocess, sys, collections, shutil
csv.field_size_limit(10**9)
dl, n_chunks, chunk = os.path.abspath(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
URL = "https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/bulk-data/dockets-2026-09-30.csv.bz2"
TOTAL = 5144011100
HDR = "id,date_created,date_modified,source,appeal_from_str,assigned_to_str,referred_to_str,panel_str,date_last_index,date_cert_granted,date_cert_denied,date_argued,date_reargued,date_reargument_denied,date_filed,date_terminated,date_last_filing,case_name_short,case_name,case_name_full,slug,docket_number,docket_number_core,pacer_case_id,cause,nature_of_suit,jury_demand,jurisdiction_type,appellate_fee_status,appellate_case_type_information,mdl_status,filepath_local,filepath_ia,filepath_ia_json,ia_upload_failure_count,ia_needs_upload,ia_date_first_change,view_count,date_blocked,blocked,appeal_from_id,assigned_to_id,court_id,idb_data_id,originating_court_information_id,referred_to_id,federal_dn_case_type,federal_dn_office_code,federal_dn_judge_initials_assigned,federal_dn_judge_initials_referred,federal_defendant_number,parent_docket_id,docket_number_raw,docket_number_source".split(",")
KEEP = ["id","court_id","date_filed","date_terminated","assigned_to_id","assigned_to_str","case_name","nature_of_suit","docket_number","federal_dn_case_type","source","idb_data_id","federal_dn_judge_initials_assigned","jurisdiction_type"]
ROWSTART = re.compile(r'\n"\d+","\d{4}-\d\d-\d\d \d\d:\d\d:\d\d')

# federal district courts
fd = set()
with io.TextIOWrapper(bz2.open(f"{dl}/courts-2026-09-30.csv.bz2"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f, escapechar="\\", doublequote=False):
        if r["jurisdiction"] == "FD": fd.add(r["id"])

stats = collections.Counter(); bytes_fetched = 0
tmp = f"{dl}/chunktmp"
out = open(f"{dl}/dockets_sample.tsv", "w", newline="", encoding="utf-8")
w = csv.writer(out, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
w.writerow(KEEP + ["chunk"])
step = (TOTAL - chunk) // (n_chunks - 1) if n_chunks > 1 else 0
for k in range(n_chunks):
    start = k * step
    # offset the first chunk so that every chunk begins mid-file like the others except k=0 (header skipped below)
    end = min(start + chunk, TOTAL) - 1
    shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    fn = f"{tmp}/c.bz2"
    rc = subprocess.run(["curl", "-s", "-r", f"{start}-{end}", "-o", fn, "-w", "%{http_code}", URL], capture_output=True, text=True)
    if rc.stdout.strip() not in ("206", "200"): raise SystemExit(f"HTTP {rc.stdout} for chunk {k}")
    bytes_fetched += os.path.getsize(fn)
    subprocess.run(["bzip2recover", fn], capture_output=True, cwd=tmp)
    parts = sorted(glob.glob(f"{tmp}/rec*c.bz2"))
    text_parts = []; bad = 0
    for i, p in enumerate(parts):
        try:
            raw = open(p, "rb").read()
            text_parts.append(bz2.decompress(raw)); stats["bytes_decoded_blocks"] += len(raw)
        except Exception:
            bad += 1
            if i not in (0, len(parts) - 1):  # a bad middle block breaks row continuity: stop this chunk here
                break
    blob = b"".join(text_parts).decode("utf-8", errors="replace")
    stats["blocks_ok"] += len(text_parts); stats["blocks_bad"] += bad
    m = ROWSTART.search(blob)
    if not m: raise SystemExit("no row start found")
    body = blob[m.start() + 1:]
    last = body.rfind("\n")
    body = body[:last + 1]
    rdr = csv.reader(io.StringIO(body, newline=""), quotechar='"', escapechar="\\", doublequote=False)
    nrow = 0
    for row in rdr:
        if len(row) != len(HDR):
            stats["rows_bad_width"] += 1; continue
        nrow += 1
        d = dict(zip(HDR, row))
        stats["rows_all"] += 1
        if d["court_id"] in fd:
            stats["rows_fd"] += 1
            w.writerow([d[c].replace("\t", " ").replace("\n", " ").replace("\r", " ") for c in KEEP] + [k])
    print(f"chunk {k} start {start} bytes {os.path.getsize(fn)} blocks {len(parts)} bad {bad} rows {nrow}", flush=True)
    shutil.rmtree(tmp, ignore_errors=True)
out.close()
stats["bytes_fetched"] = bytes_fetched; stats["total_bytes"] = TOTAL
stats["byte_fraction_fetched"] = bytes_fetched / TOTAL
stats["byte_fraction_decoded"] = stats["bytes_decoded_blocks"] / TOTAL  # effective sampling fraction
stats["n_chunks"] = n_chunks; stats["chunk_bytes"] = chunk
json.dump(stats, open(f"{dl}/dockets_sample_stats.json", "w"), indent=1)
print(json.dumps(stats, indent=1))

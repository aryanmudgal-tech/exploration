#!/usr/bin/env python3
"""List every object under bulk-data/ in CourtListener's public S3 bucket; write file types, counts and latest sizes.
Usage: python3 -I 00_list_bulk_files.py OUT_DIR      (needs curl)
"""
import collections, csv, re, subprocess, sys, urllib.parse
out = sys.argv[1]
base = "https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/?list-type=2&prefix=bulk-data/"
tok = None; stems = collections.Counter(); latest = {}; n = 0; changes = {}
while True:
    u = base + ("&continuation-token=" + urllib.parse.quote(tok, safe="") if tok else "")
    x = subprocess.run(["curl", "-s", u], capture_output=True, text=True).stdout
    for k, sz in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", x):
        n += 1; name = k.split("/", 1)[1]; st = re.sub(r"-?\d{4}-\d\d-\d\d.*", "", name); stems[st] += 1
        m = re.search(r"(\d{4}-\d\d-\d\d)", name)
        if m and (st not in latest or m.group(1) >= latest[st][0]): latest[st] = (m.group(1), int(sz))
        if m and st in ("financial-disclosures", "financial-disclosure-investments"): changes.setdefault(st, []).append((m.group(1), int(sz)))
    m = re.search(r"<NextContinuationToken>(.*?)</NextContinuationToken>", x)
    if not m: break
    tok = m.group(1)
with open(f"{out}/bulk_file_types.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["file_type", "snapshots_listed", "latest_snapshot", "latest_bytes", "last_snapshot_where_size_changed"])
    for s in sorted(stems):
        last = ""
        if s in changes:
            prev = None
            for d, z in sorted(changes[s]):
                if z != prev: last = d
                prev = z
        w.writerow([s, stems[s], latest.get(s, ("", ""))[0], latest.get(s, ("", ""))[1], last])
print(n, "objects;", "party/attorney file types:", [s for s in stems if re.search(r"part|attorn", s)])

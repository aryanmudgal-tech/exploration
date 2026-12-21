#!/usr/bin/env python3
"""Parse FEMA's public "List of Alerting Agencies and Organizations" page (saved HTML) into a
TSV with one row per listed alerting authority. The TSV names agencies and is kept OUTSIDE
the repository. Usage: b_parse_authorities.py PAGE.html OUT.tsv"""
import sys, csv
from html.parser import HTMLParser

class T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0; self.rows = []; self.row = None; self.cell = None
    def handle_starttag(self, tag, attrs):
        if tag == "table": self.depth += 1
        elif tag == "tr" and self.depth == 1: self.row = []
        elif tag in ("td", "th") and self.row is not None: self.cell = []
    def handle_endtag(self, tag):
        if tag == "table": self.depth -= 1
        elif tag in ("td", "th") and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split())); self.cell = None
        elif tag == "tr" and self.row is not None:
            if self.row: self.rows.append(self.row)
            self.row = None
    def handle_data(self, d):
        if self.cell is not None: self.cell.append(d)

p = T(); p.feed(open(sys.argv[1], encoding="utf-8", errors="replace").read())
hdr, rows = p.rows[0], p.rows[1:]
hdr = [h.lstrip("\ufeff") for h in hdr]
assert all(len(r) == len(hdr) for r in rows), "ragged table"
ids = [r[0] for r in rows]
assert all(i.isdigit() for i in ids), "non-numeric id"
print("header", hdr, "rows", len(rows), "distinct ids", len(set(ids)), file=sys.stderr)
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter="\t"); w.writerow(["cog", "name", "state", "region", "type"]); w.writerows(rows)

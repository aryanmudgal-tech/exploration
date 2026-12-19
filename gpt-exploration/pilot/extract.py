"""Rebuild samples.csv from text of five fixed 2025 tables, or from local PDFs.

Usage: python3 extract.py DIRECTORY > rebuilt.csv
Provide fisher.txt, barringer.txt, jarvis.txt, cva.txt and retest.txt, or the
originally named PDF files (Poppler's pdftotext required for the PDF option).
This parser assumes the district's 2025 table layout and refuses a changed row count.
"""
import csv
from datetime import datetime
from pathlib import Path
import re
import subprocess
import sys

DOCS = [
    ("fisher", "2025_lead_table_fisher.pdf", 118),
    ("barringer", "2025_lead_table_barringer_2.pdf", 113),
    ("jarvis", "2025_lead_table_jarvis.pdf", 172),
    ("cva", "2025_lead_table_cva_1.pdf", 137),
    ("retest", "2025_lead_table_retest.pdf", 7),
]
ROW = re.compile(
    r"(CV[A-Z \d\-/.#()]+?)\s+(\d+/\d+/2025)\s+\d+:\d+"
    r"\s+\d+/\d+/2025\s+\d+:\d+\s+(\d{11})\s+Lead\b"
)


def extract(directory):
    rows = []
    seen = set()
    for doc, filename, size in DOCS:
        source = directory / f"{doc}.txt"
        if source.is_file():
            text = source.read_text(encoding="utf-8")
        else:
            text = subprocess.check_output(
                ["pdftotext", "-layout", str(directory / filename), "-"], encoding="utf-8")
        found = ROW.findall(text)
        if len(found) != size or len(re.findall(r"\d{11}\s+Lead\b", text)) != size:
            raise ValueError(f"{doc}: expected {size} samples, parsed {len(found)}. Review layout.")
        for label, taken, container in found:
            if container in seen:
                raise ValueError(f"Duplicate container {container}")
            seen.add(container)
            rows.append([doc, container, datetime.strptime(taken, "%m/%d/%Y").date().isoformat(),
                         " ".join(label.split())])
    return rows


if __name__ == "__main__":
    data = extract(Path(sys.argv[1]))
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["document", "container_id", "collected", "sample_id"])
    out.writerows(data)

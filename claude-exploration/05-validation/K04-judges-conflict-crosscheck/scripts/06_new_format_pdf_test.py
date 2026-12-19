#!/usr/bin/env python3
"""Do post-2020 annual reports have a text layer and a recognisable Part VII table?
Usage: python3 -I 06_new_format_pdf_test.py WORK_DIR OUT_DIR
Source: public copies of circuit judges' 2021-2025 reports republished by Fix the Court
(https://fixthecourt.com/seventh-circuit-judges-financial-disclosure-reports-2021-present/). The judiciary's own
portal was NOT used (it requires registration). Two reports per report year are drawn with a fixed seed.
Only per-file aggregates are written (year, size, pages, characters, row counts); no names. Needs curl, pdftotext, pdfinfo.
"""
import json, os, random, re, subprocess, sys
work, out = sys.argv[1], sys.argv[2]
os.makedirs(f"{work}/fdr", exist_ok=True)
page = subprocess.run(["curl", "-sL", "https://fixthecourt.com/seventh-circuit-judges-financial-disclosure-reports-2021-present/"], capture_output=True, text=True).stdout
pdfs = re.findall(r'href="([^"]+\.pdf)"', page, flags=re.I)
byy = {}
for p in pdfs:
    m = re.search(r"20(2[1-5])", p.rsplit("/", 1)[-1])
    if m: byy.setdefault("20" + m.group(1), []).append(p)
random.seed(11); res = []
for y in sorted(byy):
    for p in random.sample(byy[y], 2):
        fn = f"{work}/fdr/{y}_{len(res)}.pdf"
        code = subprocess.run(["curl", "-sL", "-o", fn, "-w", "%{http_code}", p], capture_output=True, text=True).stdout
        txt = subprocess.run(["pdftotext", "-layout", fn, "-"], capture_output=True, text=True).stdout
        info = subprocess.run(["pdfinfo", fn], capture_output=True, text=True).stdout
        pages = int(re.search(r"Pages:\s+(\d+)", info).group(1)); prod = re.search(r"Producer:\s+(.*)", info)
        res.append({"report_year": y, "http": code, "bytes": os.path.getsize(fn), "pages": pages, "text_chars": len(txt.strip()),
                    "chars_per_page": round(len(txt.strip()) / max(1, pages)),
                    "numbered_rows_old_layout_regex": len(re.findall(r"^\s*(\d{1,4})\.\s+(\S.{3,60}?)\s{2,}", txt, flags=re.M)),
                    "has_part_vii_heading": bool(re.search(r"VII\.\s*INVESTMENTS", txt, flags=re.I)),
                    "layout": "2025 form (dollar ranges, per-asset transaction sub-tables)" if "Financial Disclosure Report (AO Form 10)" in txt else "2021-2024 form (letter codes)",
                    "pdf_producer": prod.group(1)[:40] if prod else None})
json.dump({"links_on_page": len(pdfs), "links_by_report_year": {y: len(v) for y, v in sorted(byy.items())}, "files": res}, open(f"{out}/new_format_pdf_test.json", "w"), indent=1)
print(json.dumps(res, indent=1))

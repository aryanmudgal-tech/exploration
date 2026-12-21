"""Official device names for the product codes used in the tables (openFDA device classification endpoint).
Usage: python3 -I code_names.py SCRIPT_DIR OUT_DIR"""
import sys; sys.path.insert(0, sys.argv[1])
import csv, os
from ofda import *
CODES = "QBJ OSR QLG PZE ITJ OZP HBE IOR LLI DXN INM QFG BZD NAY CBK MNS MNT DSP".split()
res = get(search="product_code:(" + " OR ".join(CODES) + ")", limit=50, endpoint="device/classification")["results"]
with open(os.path.join(sys.argv[2], "product_code_names.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["product_code", "device_name", "device_class", "medical_specialty"])
    for r in sorted(res, key=lambda r: CODES.index(r["product_code"])):
        w.writerow([r["product_code"], r["device_name"], r["device_class"], r.get("medical_specialty_description")])
        print(r["product_code"], "|", r["device_name"], "|", r["device_class"])
print("missing", set(CODES) - {r["product_code"] for r in res})

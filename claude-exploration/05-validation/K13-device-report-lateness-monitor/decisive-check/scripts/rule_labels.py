"""Step 3b. A second, mechanical labelling of the same sampled narratives, to test the hand labels.
The rules use only generic terms. Reads the sample and the hand labels from WORK_DIR (outside the repository).
Usage: python3 -I rule_labels.py WORK_DIR OUT_DIR"""
import collections, csv, json, os, re, sys
WORK, OUT = sys.argv[1], sys.argv[2]
hand = {r["id"]: r for r in csv.DictReader(open(os.path.join(WORK, "labels.csv")))}


def rule(text):
    t = text.lower()
    if re.search(r"fda action plan|fda inspection|form 483|warning letter|requested by (the )?fda", t):
        return "C"
    if "retrospective review for literature" in t or (re.search(r"\bregistry\b", t) and "retrospective" not in t):
        return "E"
    if "retrospective reporting" in t and "retrospective review" not in t:
        return "B"
    if re.search(r"retrospective (complaint|data|mdr)?\s*(remediation\s*)?(/ )?review|retrospective review|review of records|quality system activities|reviewed as part of capa", t):
        return "A"
    return "H"


tab, wrong = collections.Counter(), []
for l in open(os.path.join(WORK, "sample.jsonl")):
    r = json.loads(l)
    text = " ".join(t.get("text", "") for t in r.get("mdr_text", []))
    a, b = hand[r["_id"]]["label"], rule(text)
    tab[(a, b)] += 1
    if a != b:
        wrong.append(r["_id"])
n = sum(tab.values())
print("compared", n, "agree", n - len(wrong), "differ", wrong)
with open(os.path.join(OUT, "label_agreement_hand_vs_rule.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["hand_label", "rule_label", "reports"])
    for (a, b), c in sorted(tab.items()):
        w.writerow([a, b, c])
        print(a, b, c)

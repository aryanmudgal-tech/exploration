"""Offline historical comparisons only. Never use these snapshots for care or safety decisions."""
from collections import Counter, defaultdict
import csv
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).parent


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def terms(text):
    """Small exploratory lexicon specific to these notices, not a clinical ontology."""
    words = re.findall(r"\b(?:lidocaine|bupivacaine|sodium chloride|saline)\b",
                       " ".join(text.lower().split()))
    return {w if w != "saline" else "sodium chloride" for w in words}


def section_check(headline, action):
    if not headline or not action:
        return "abstain"
    return "same terms" if headline == action else "review"


def notices(folder=None):
    outcomes = {}
    for r in read("kit-notices.csv"):
        name = r["case"]
        a, b = (set(filter(None, r[key].split("|"))) for key in ("headline", "action"))
        if folder:
            # Input format: first line is the heading, followed by the named section.
            raw = (Path(folder) / f"{name}.txt").read_text(encoding="utf-8")
            lines = [line.strip() for line in raw.splitlines() if line.strip()]
            start = lines.index("What to Do")
            stop = next(i for i, line in enumerate(lines)
                        if i > start and line.startswith("Reason for "))
            parsed = terms(lines[0]), terms(" ".join(lines[start+1:stop]))
            if parsed != (a, b):
                raise ValueError(f"New text differs from saved terms for {name}: {parsed}")
        outcomes[name] = section_check(a, b)
    return outcomes


def lots(rows, initiated):
    bulletin, database = set(), {}
    for r in rows:
        key = tuple(r[k] for k in ("model", "device_id", "lot"))
        if not all(key):
            raise ValueError("Incomplete row")
        if r["source"] == "bulletin":
            if key in bulletin:
                raise ValueError("Duplicate bulletin row")
            bulletin.add(key)
        else:
            if r["source"] not in {"Z-3106-2026", "Z-3107-2026"} or key in database:
                raise ValueError("Unexpected recall number or duplicate database row")
            database[key] = date.fromisoformat(r["expires"])
    if not bulletin or not database:
        raise ValueError("Both sources are required")
    extra = database.keys() - bulletin
    return {"shared": len(bulletin.intersection(database)),
            "bulletin only": len(bulletin - database.keys()),
            "database only": len(extra),
            "of those, dated before initiation": sum(database[k] < initiated for k in extra)}


def weather(rows):
    pairs = defaultdict(dict)
    for r in rows:
        key = r["storm"], r["number"]
        if r["language"] in pairs[key]:
            raise ValueError(f"Ambiguous version for {key}")
        pairs[key][r["language"]] = r
    fields = ("utc", "latitude", "longitude", "wind_mph", "pressure_mb")
    result = Counter()
    for key, pair in pairs.items():
        if set(pair) != {"en", "es"}:
            raise ValueError(f"Missing language for {key}")
        for field in fields:
            a, b = pair["en"][field], pair["es"][field]
            if not a or not b:
                result["missing"] += 1
            elif a == b:
                result["equal"] += 1
            else:
                result["review"] += 1
    return len(pairs), dict(result)


if __name__ == "__main__":
    findings = notices(sys.argv[1] if len(sys.argv) > 1 else None)
    print("Kit notices", dict(Counter(findings.values())))
    print("For review", [name for name, result in findings.items() if result == "review"])
    print("Event 99613", lots(read("recall-99613.csv"), date(2026, 7, 23)))
    print("NHC advisory pairs and field comparisons", weather(read("weather.csv")))

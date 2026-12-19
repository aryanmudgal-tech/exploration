"""Compare the five Central Valley tables. No remediation or safety inference."""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Sample:
    document: str
    container_id: str
    collected: date
    sample_id: str

    @property
    def key(self):
        return "".join(self.sample_id.upper().split())


def load_samples(file):
    with Path(file).open(encoding="utf-8", newline="") as source:
        rows = [Sample(**{**r, "collected": date.fromisoformat(r["collected"])})
                for r in csv.DictReader(source)]
    if len({r.container_id for r in rows}) != len(rows):
        raise ValueError("A laboratory container appears more than once")
    if any(not r.key or not r.container_id for r in rows):
        raise ValueError("Missing identifier")
    return rows


def compare(retest, originals):
    """Require an earlier collection. A label is never proof of physical identity."""
    pool = [r for r in originals if r.collected < retest.collected]
    hits = [r for r in pool if r.key == retest.key]
    if len(hits) > 1:
        return "duplicate label", hits
    if hits:
        return "unique label", hits

    # Hints below are exploratory. Never upgrade them to a match.
    qualified = [r for r in pool if re.fullmatch(re.escape(retest.key) + r"[A-Z]+", r.key)]
    if qualified:
        return "qualifier missing", qualified
    tokens = re.fullmatch(r"([A-Z]+)([0-9]+)", retest.key)
    if tokens:
        prefix, number = tokens.groups()
        longer = [r for r in pool
                  if re.fullmatch(re.escape(prefix) + r"[A-Z]" + number, r.key)]
        if longer:
            return "prefix differs", longer
    return "no candidate", []


def run(rows, out):
    originals = [r for r in rows if r.document != "retest"]
    retests = [r for r in rows if r.document == "retest"]
    if not originals or not retests:
        raise ValueError("Both initial samples and retests are required")
    counts = Counter()
    literal = 0
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["retest", "retest_container", "reason", "candidates", "initial_containers"])
    for sample in retests:
        literal += sum(r.sample_id == sample.sample_id and r.collected < sample.collected
                       for r in originals) == 1
        reason, candidates = compare(sample, originals)
        counts[reason] += 1
        writer.writerow([sample.sample_id, sample.container_id, reason,
                         " | ".join(r.sample_id for r in candidates),
                         " | ".join(r.container_id for r in candidates)])
    return len(originals), len(retests), literal, counts


if __name__ == "__main__":
    data = load_samples(Path(__file__).with_name("samples.csv"))
    initial, retest, literal, counts = run(data, sys.stdout)
    print(f"{initial} initial rows, {retest} retests, {literal} unique literal joins",
          file=sys.stderr)
    print(dict(counts), file=sys.stderr)

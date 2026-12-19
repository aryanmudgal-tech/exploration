# claude-exploration

Independent research track on the `claude` branch: finding a high-impact, independently buildable software project that solves a documented problem for U.S. public institutions (agencies, courts, researchers, nonprofits, newsrooms).

This is an orphan branch. Nothing from any other branch of this repository was fetched, read or used.

## How this research is run

Problem-first. Start from problems that institutions have publicly acknowledged (GAO, Inspectors General, Congress, agency statements, peer-reviewed work, investigative reporting). Only then look for software angles. Then try hard to kill each idea with competitive analysis before anything is recommended.

| Stage | Folder | What it holds |
|---|---|---|
| 0 | `00-mission/` | Mission brief, constraints, scoring weights, working assumptions |
| 1 | `01-discovery/` | Domain scout notes: documented problems with evidence |
| 2 | `02-triage/` | Long list, de-duplication, shortlist decisions |
| 3 | `03-kill-screen/` | One adversarial competitive analysis per shortlisted idea |
| 4 | `04-deep-dives/` | Full 14-point analysis of the survivors |
| 5 | `05-validation/` | Real-data viability checks (scripts and outputs) |
| final | `REPORT.md` | Ranked report and recommendation |

Working notes are committed as they are produced, so the history shows the research trail, including ideas that were killed and why.

## Evidence labels used throughout

- **VERIFIED**: stated by a source that was opened and read during this research. URL given.
- **INFERENCE**: a reasonable conclusion drawn from verified facts. Reasoning given.
- **SPECULATION**: plausible but untested. Flagged so it is not mistaken for a finding.

## Ground rules

- No accusations against named people or organizations beyond what a cited source states.
- A gap is not assumed just because a quick search finds nothing. Each shortlisted idea gets a dedicated attempt to find existing government, commercial, open-source, academic, nonprofit, independent and non-U.S. solutions.
- Ideas that only work with confidential data or a government contract are out.

## Status

| Date | Stage | Note |
|---|---|---|
| 2026-12-18 | 0 | Branch created, mission brief written |
| 2026-12-18 | 1 | Discovery sweep done: 18 scouts across 16 domains and 2 cross-cutting lenses documented 161 problems (`01-discovery/`). The shared web-search budget ran out part-way, so the scouts' checks for existing solutions are thin and their scores are provisional. |
| 2026-12-18 | 2 | Triage done: all 161 problems listed with a decision (`02-triage/longlist.md`); 28 merged ideas shortlisted (`02-triage/shortlist.md`). |
| 2026-12-18 | 3 | Kill-screen done (`03-kill-screen/SUMMARY.md`): of 28 ideas, none survived as framed, 20 survive only as a narrower wedge, 8 were killed. |
| 2026-12-18 | 4 | Running: for the eight strongest wedges, an independent second review, replication of the key numbers from raw public data (`05-validation/`), a 14-point deep dive (`04-deep-dives/`) and a fact-check. |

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
| 3 | `03-kill-screen/` | One adversarial competitive analysis per shortlisted idea, plus second opinions |
| 4 | `04-deep-dives/` | Full 14-point analysis of the survivors |
| 5 | `05-validation/` | Real-data viability checks (scripts and outputs) |
| 6 | `06-stress-test/` | Judge panel ranking, and independent attempts to refute the leader |
| 7 | `07-second-wave/` | A second discovery round that starts from written requests and hand work instead of datasets |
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
| 2026-12-21 | 4 | Done: eight of the twenty narrowed ideas (K01, K02, K04, K08, K10, K13, K22, K27) got an independent second review and a replication of their key numbers from raw public data (`05-validation/`). All eight were narrowed again. K22 and K27 were closed. The other six have a 14-point deep dive (`04-deep-dives/`), each followed by an independent fact-check whose log is at the end of the file. |
| 2026-12-21 | 4 | Correction: those eight were chosen by judgement, not strictly by first-review score. K20 (3.10), K23, K12 and K24 (3.05 each) had scored higher than two that went forward, K22 (3.00) and K10 (2.95), and no reason was recorded. K15, K26 and K28 (3.00 each) also scored above K10, and K07 and K18 (2.95 each) tied with it. All nine now get the second review they should have had (next row). |
| 2026-12-21 | 6 | Judge panel done (`06-stress-test/00-panel-ranking.md`): K02 leads at 3.34 of 5, nothing else passes 2.75, and no judge calls any of the six a main project. |
| 2026-12-21 | 3 | Second look at the four higher scorers, with a test on real data for each: K12 (veterans' appeals) held at 3.10 and is now second to K02; K24 fell to 2.40; K20 (2.10) and K23 (2.25) were killed. Two long-list problems the judges named were screened for the first time and killed: K29 (2.25) and K30 (2.15). Files: `03-kill-screen/K12-second-opinion.md` and its siblings. |
| 2026-12-21 | 3, 5, 7 | Finished: one decisive check each for K02 (finding holds: 710 abuse allegations stated in 75 audits, against 749 in the agencies' own figures), K13 (count holds, explanation corrected) and K10 (lead finding withdrawn); second reviews of K15 (killed, 2.50) and K26 (narrowed, 2.65); all six second-wave scouts and five of their six sceptics. One new candidate stands: rebuilding EPA's neighbourhood air-toxics risk estimates (D24-03, 3.70 from one reviewer, not yet tested on data). |
| 2026-12-21 | 3, 5, 6, 7 | Interrupted and not finished: the K02 national sample and refutation attempts (one left complete notes, `06-stress-test/K02-demand.md`), the K12 replication and deep dive, second reviews of K28, K07 and K18, and the sceptic's review of scout D20. Scores of 3.10 for K12 and 3.70 for D24-03 come from one reviewer each, not from the judge panel. |
| 2026-12-21 | final | `REPORT.md` is not written yet. |

# The first 48 hours

**Decision to buy with one weekend of work.** Will a professional who already receives recall notices change what they verify, or finish that verification appreciably faster, when shown a source-linked comparison? An unusual wording difference makes a good story. It does not prove there is a product.

## Work already done

- One [historical replay](checks/README.md) found five matching sets of terms, one abstention and one wording difference across seven related FDA kit notices. These were exploratory cases. Neither the vocabulary nor the sample was blinded.
- For the differing notice, 16 combinations in the public table matched the device database. Three additional database rows had earlier expiration dates. Use this as an example of why a human should see dates.
- I opened **30 more bulletin pages** and located at least one FDA recall number for each distinct event. A [ready-to-use CSV](checks/validation-set.csv) records the bulletin, its first CDRH database link, a corroborating official URL and one recall number. This only establishes that the join is possible. It does not establish complete lot coverage, automated retrieval, accuracy or reviewer value.
- No professionals have been contacted or interviewed. This is the next experiment, not a claim that 48 hours of user research have elapsed.

### Where the 30 came from

From the [FDA index](https://www.fda.gov/medical-devices/medical-device-safety/medical-device-recalls-and-early-alerts) as retrieved December 18, 2026, take confirmed 2026 rows **in display order**. Skip titles containing Huons, Convenience Kit, Epidural Kit, Spectra, Heraeus, ViziShot or Vaporizer to avoid the initial examples and closely related searches. Stop at 30. The dates on this index are not strictly sorted. The unit is a bulletin and its first linked device event, not every recall associated with it.

Twenty-nine links supplied an event parameter and one supplied an individual record. Only 11 of the first 30 linked pages yielded a recall number directly to the web reader. Where necessary I looked up the event on FDA's site using alternative FDA record pages, including capitalization variants of the database path, and required a matching identifier. Those additional lookups could be expensive if needed in production. Validate bulk-file access first. Product-name similarity alone is insufficient.

## Protocol

Use two working days for outreach, with roughly 10–12 active hours. If it is a weekend, schedule volunteer sessions first or mark the human evidence pending.

| Clock | Action | Observable output |
|---|---|---|
| 0–3 h | Invite 12–15 hospital recall coordinators, regulatory reviewers and device safety analysts. Aim for three sessions in at least two organizations. Use the supplied historical example to explain the task. | Three requested 20-minute reviews. Never imply affiliation. |
| 3–8 h | Freeze the 30 links. Reserve cases 11–30 for evaluation. Use 1–10 to decide how to identify titles, affected products, action text, child records and issue dates. | One CSV schema and a list of unsupported layouts. Do not change criteria after seeing test results. |
| 8–20 h | With a spreadsheet, prepare side-by-side excerpts for the remaining 20. Save links and dates. Try ten via the bulk/API route. Mark unpublished fields, unavailable attachments and conflicting revisions separately. | Twenty traceable records including abstentions. No app needed. |
| 20–32 h | Have a person review originals without seeing flags where possible. Compare only explicit identities, model lists and temporal scope. Flag conflicting named components or contradictory identifiers with no documented explanation. Set aside missing detail or stale versions. | A locked list of candidate questions and reasons. Have an independent reviewer check all positives plus a random five negatives. |
| 32–44 h | Give each volunteer four comparable historical cases, two with their current workflow, two with the comparison. Rotate which cases receive assistance across reviewers. Avoid showing one person the same case twice. | Record time, disposition, unnecessary escalations and whether their current software already flagged it. Ask for a concrete second use. |
| 44–48 h | Score results and document disagreements. Keep fixture cases and any deliberately edited examples separate from naturally occurring differences. | A one-page go, hold or stop decision. |

**Outreach text to adapt**

> I’m testing a way to compare public device recall bulletins with their linked FDA records. I have a historical example where the heading and action text use different component names, and another difference that may be explained by dates. Would you try a 20-minute comparison against your normal review process? No patient, inventory or internal records needed. I’m especially interested in what your existing system already catches.

## Commit to these decisions before outreach

These are deliberately demanding screening thresholds, not industry benchmarks or statistical proof.

- **Data gate.** At least 16 of 20 evaluation cases support a defensible identity or scope comparison beyond the supplied link. At least 8 of 10 automated lookup attempts resolve the right event without a manual web search. Missing identifiers count against feasibility.
- **Value gate.** At least two independent professionals from different organizations want to review another batch. Require either two new, independently confirmed requests for clarification from different events, or a median within-reviewer time reduction of at least 30% with no additional wrong dispositions in the paired exercise. A request for clarification is not proof of a publisher error.
- **Quality gate.** No invented product matches and no silent omission of ambiguous records. Track numerator and denominator for every rate. One bad confident match blocks automation until addressed.
- **Go** only to a two-week extension if all gates pass. Use 100 consecutive, newly selected events and a second reviewer before making broad quality claims. **Hold** if professionals are unavailable or disagree. Allow five business days for replies without writing more software. Silence gives no evidence of demand. **Stop** if the data fail, the incumbent already resolves the questions, or no reviewer wants a second batch after five completed sessions.

For timing, compute each reviewer's median baseline minutes and assisted minutes, then take the median of 1 − assisted / baseline across reviewers. With three people this is a directional test. Publish the raw paired times and errors without claiming generalizability.

## The story worth launching

After comparing all 30 cases, an honest headline would be **“I checked 30 FDA device recall notices against their database records. Here’s what matched, what differed, and what dates explained.”** Publish every denominator and failed join. Only describe a correction after the publisher confirms it or a documented revision verifies the change. Do not imply a patient was harmed.

## Backup if the FDA test fails

For [school water records](ideas/water.md), preselect ten New York districts with reported testing, without inspecting whether their websites have follow-ups. Record how many publish two linkable rounds or a sampling table and action plan. If fewer than five do, drop the public-only premise. Otherwise use two to tune extraction, keep the rest unseen, and compare a reviewer using Excel/Power Query against the evidence packet. Require two professionals to bring another district, at least 30% faster review with no incorrect automatic links, and at least one record question they would actually pursue. Do not score the training example among the test districts.

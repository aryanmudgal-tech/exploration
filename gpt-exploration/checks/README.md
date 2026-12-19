# Two small historical replays

Run inside this directory with Python 3.10+ and no third-party packages.

```sh
python3 -B compare.py
python3 -B -m unittest -v
```

The code reproduces comparisons on structured observations. It does not download live data. The extracts below are for studying document consistency only. They are incomplete and can become obsolete. Do not use them to make operational, purchasing or medical decisions.

## FDA kit notices · one question for a reviewer

A targeted search for notices mentioning Huons produced seven related examples. This is a convenience sample from **one supply chain**. We inspected the wording before defining this test. No prevalence, sensitivity or precision estimate can be derived from it.

[kit-notices.csv](kit-notices.csv) contains the source URLs and distinct terms extracted from each page's headline and whole “What to Do” section in the retrieved copies. The vocabulary recognizes lidocaine, bupivacaine, sodium chloride and saline. It groups the last two for a text comparison only. If one side has none of these terms the program abstains. It ignores strengths, negations, context, and reasons for correction. Agreement cannot establish correctness.

| Observed result | Sources |
|---|---|
| Same terms in both sections | [Argon](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/convenience-kit-correction-argon-medical-issues-correction-convenience-kits-containing-spectra), [Medline, combined](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/convenience-kit-correction-medline-issues-correction-kits-containing-huons-lidocaine-hydrochloride), [Arrow](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/convenience-kit-correction-arrow-international-issues-correction-convenience-kits-containing), [Medline, single](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/convenience-kit-correction-medline-issues-correction-kits-containing-huons-bupivacaine-hydrochloride), [BD](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/convenience-kit-correction-becton-dickinson-issues-correction-kits-and-procedure-trays-containing) |
| No recognized term in the action section | [B. Braun](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/convenience-kit-recall-b-braun-medical-inc-removes-spinal-anesthesia-kits-containing-huons) |
| Different terms | [Medical Action Industries bulletin](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/epidural-kit-correction-medical-action-industries-issues-correction-epidural-kits-containing-spectra) |

For a fresh text check, save one file per case, e.g. medical-action.txt. Use the page heading on line one, a line containing only “What to Do”, the complete corresponding section, and the next “Reason for …” heading. Run `python3 -B compare.py /path/to/texts`. This was verified with the seven retrieved text extracts. The links may reflect later edits. Do not silently overwrite a historical observation.

### Why dates matter

The Medical Action Industries bulletin heading names lidocaine. Its action and explanation sections mention sodium chloride. Both [database entries for event 99613](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?event_id=99613&start_search=1) describe sodium chloride. This is a question for the publisher. We did not determine which product should be used, infer a clinical error, or establish any harm.

I extracted the model, device identifier and lot from the bulletin table and independently parsed each model group and its listed expiration dates from the two linked database rows. [recall-99613.csv](recall-99613.csv) includes 35 source observations. Store identifiers as strings. Count matching triples only once.

| Model | Bulletin | FDA device record | Shared |
|---|---:|---:|---:|
| 82465 | 5 | [8 in Z-3106-2026](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=221992) | 5 |
| 59553 | 5 | [5 in Z-3107-2026](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRes/res.cfm?id=221997) | 5 |
| 83945B | 6 | [6 in Z-3107-2026](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRes/res.cfm?id=221997) | 6 |
| **Total** | **16** | **19** | **16** |

All three additional database rows have expiration dates of April 1, 2026. The database reports initiation on July 23, 2026. Expiration is a plausible reason for differing lists. Only the publisher can explain selection. A simplistic set comparison could generate three misleading alarms. Preserve the dates and context in the review record.

## Tropical cyclone advisories · a negative finding

[weather.csv](weather.csv) records eight hand-selected English/Spanish pairs, with a source URL on each row. Extracted fields came from the public advisory summary, matching basin, storm ID and advisory number, with issue time checked within each pair. Numbers were parsed independently in each language. The five fields are UTC clock time, latitude, longitude, maximum sustained wind in mph and central pressure in millibars. Each of **40 comparisons agreed**. This tests the summary only. It does not establish warning accuracy, translation quality or archive completeness.

A separate terminology check illustrates the blind spot. The [English Jerry 18 bulletin](https://www.nhc.noaa.gov/text/refresh/MIATCPAT5%2Bshtml/171739.shtml) uses “trough”. The [Spanish rendering](https://www.nhc.noaa.gov/text/refresh/MIATASAT5%2Bshtml/141154.shtml) displays “VAGANA” in its headline, while the [NWS Miami glossary](https://www.weather.gov/mfl/EngSpaDict) gives “vaguada”. Ask a bilingual meteorologist to review it. This may be a typographical issue. No effect on public action has been demonstrated.

Many URLs are rotating text pages. For future work, capture immutable advisory copies and issuance headers at collection time, retain corrections as distinct versions and include intermediate advisories. The saved field values reproduce the calculations even if source pages rotate. Do not build a public warning service on this sample.

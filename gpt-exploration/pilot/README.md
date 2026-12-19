# A public replay with 547 laboratory rows

**Question.** Can a reader join each published retest to one earlier sample label without guessing? The district reports that all drinking outlets it retested were below the threshold and that it labeled other water sources. Nothing in this exercise contradicts that account. This is a test of document readability and linkage. [District statement and index](https://cvalleycsd.org/309230_2) · [full retest report, pp. 3–9](https://files.smartsites.parentsquare.com/4520/2025_lead_complete_report_retest.pdf).

## The input

The five linked summary tables contain 2025 collection dates. The district landing page also mentions a 2026 draw. **Do not mix those cycles.** Each row contains a laboratory container identifier, a date and a district sample label. Multiple rows can describe a physical location. Only these factual identifiers, dates and source keys were retained. The CSV deliberately omits concentrations.

| File | Rows | Collection | Source |
|---|---:|---|---|
| fisher | 118 | September 2025 | [Fisher](https://files.smartsites.parentsquare.com/4520/2025_lead_table_fisher.pdf) |
| barringer | 113 | September 2025 | [Barringer](https://files.smartsites.parentsquare.com/4520/2025_lead_table_barringer_2.pdf) |
| jarvis | 172 | September 2025 | [Jarvis](https://files.smartsites.parentsquare.com/4520/2025_lead_table_jarvis.pdf) |
| cva | 137 | September 2025 | [CVA](https://files.smartsites.parentsquare.com/4520/2025_lead_table_cva_1.pdf) |
| retest | 7 | November 2025 | [Retests](https://files.smartsites.parentsquare.com/4520/2025_lead_table_retest.pdf) |

## The result

A literal label join found **0 of 7**. Removing whitespace and ignoring case gave **3 unique label links**. The remaining **4 required a decision**. All seven retest identifiers are also present in the longer laboratory report. These are mechanical counts from one purposefully selected example, without independent ground truth for fixture identity.

| Retest label | Earlier row(s) suggested by the text | Human decision |
|---|---|---|
| CVJAR6, CVJAR7, CVJAR111 | CVJAR 6, CVJAR 7, CV JAR 111 | Spacing is the only difference. Still confirm the location if using operationally. |
| CVF57, CVF52, CVF56 | CVFS 57, CVFS 52, CVFS 56 | A letter disappeared or the series is different. Require the outlet key. Never infer the same fixture from the number alone. |
| CVHS48 | CVHS48 SINK and CVHS48 SPRAY | Which outlet did the shorter code denote? Retest container 70393869004, initial containers 70381990050 and 70381990051. Preserve both choices. |

The simple baseline is powerful. A spreadsheet can remove spaces too. The product earns its place only if extracting across reports, preserving location qualifiers, marking unresolved links, and returning source evidence save professionals time beyond that baseline. We chose the hint rules after seeing the examples. Test them on other districts without changing the rules.

## Replay locally

From this folder with Python 3.10 or later, no network or third-party libraries needed to replay the frozen rows.

```sh
python3 -B reconcile.py
python3 -B -m unittest -v
```

The first command prints a CSV review queue and sends counts to standard error. In this one-district snapshot, each building has its own prefix. For a wider search, first partition by district, building and test cycle, require documented aliases, and retain every conflicting entry. Never use this prototype to clear an outlet.

## Verify the source extraction

I extracted the text of all five public PDF tables via a web reader, retained sample labels, collection dates and laboratory IDs, and verified that [extract.py](extract.py) rebuilt the [snapshot](samples.csv) byte for byte from that text. It checks complete counts and unique laboratory IDs. Results and action levels sometimes fuse in extracted text. The parser ignores both columns. It does not read water quality.

To verify independently, save the five linked PDF tables under their original names in a directory and run the following with Poppler installed. Alternatively supply text files named for the five keys above. The local PDF conversion path is an optional reproduction route. It has not been tested against the original binary downloads in this workspace. If layout or content changes, inspect the affected rows against the PDF before trusting them.

```sh
python3 -B extract.py /path/to/tables > rebuilt.csv
diff -u samples.csv rebuilt.csv
```

**No denominator trick.** Seven retests are the starting population. Dividing them by 540 would conflate different types of outlets, remediation options and reasons for sampling. The files cannot tell us which appliances are currently used, what anyone drank, what was missing from a building, or who complied with regulations.

#!/bin/sh
# Re-run the whole check. usage: run_all.sh OUT_DIR WORK_DIR DOWNLOAD_DIR
# WORK_DIR and DOWNLOAD_DIR must be outside the repository: they hold report keys, narrative text and downloaded files.
# Python 3 standard library only. About 630 API requests on an empty cache (keyless daily limit: 1,000 per address).
set -e
S="$(cd "$(dirname "$0")" && pwd)"; OUT="$1"; WORK="$2"; DL="$3"
mkdir -p "$OUT" "$WORK" "$DL/cache"; export K13_CHECK_CACHE="$DL/cache"
py() { n="$1"; shift; echo "== $n"; python3 -I -B "$S/$n" "$@"; }
py frame.py "$S" "$OUT"                          # 1  late reports by month and product code, with and without the word
py notext.py "$S" "$OUT"                         # 1b late reports with no narrative text in the feed
py textgap.py "$S" "$OUT"                        # 1c the same gap for all manufacturer reports
py code_names.py "$S" "$OUT"                     #    official product-code names
py sample.py "$S" "$OUT" "$WORK"                 # 2  stratified random sample; texts go to WORK_DIR only
if [ ! -f "$WORK/labels.csv" ]; then
  echo "Read $WORK/sample.jsonl, write $WORK/labels.csv (columns are described in tabulate_labels.py), then run this again."; exit 0
fi
py tabulate_labels.py "$OUT" "$WORK"             # 3a labels to counts
py rule_labels.py "$WORK" "$OUT"                 # 3b mechanical second labelling
py phrase_precision.py "$OUT" "$WORK"            # 3c what the search terms stand for
py census.py "$S" "$OUT"                         # 3d exact counts of the wordings by month
py census_codes.py "$S" "$OUT"                   #    and by product code
py estimate.py "$OUT"                            # 4  weighted shares and intervals
py missing_text_scenario.py "$OUT"               # 4b what the missing text could change
py composition_by_month.py "$OUT"                # 4c exact counts of the wordings by month, side by side
[ -d "$DL/ia" ] || { mkdir -p "$DL/ia"; sh "$S/fetch_archive.sh" "$DL/ia"; }
py bulk_fda.py "$S" "$OUT" "$DL/ia/20251216005214_mdrfoi.zip" "$DL/ia/20260122155015_mdrfoiadd.zip"      # 5a late counts, 2025
py bulk_fda_text.py "$S" "$OUT" "$DL/ia/20260122155015_mdrfoiadd.zip" "$DL/ia/20260122214316_foitextadd.zip" 202512   # 5b word counts
if [ -n "$K13_PARTITION_2026Q3" ]; then          # 5c optional: path of one 2026 Q3 openFDA partition zip
  py bulk_openfda_2026.py "$S" "$OUT" "$K13_PARTITION_2026Q3" 202608 202609
fi

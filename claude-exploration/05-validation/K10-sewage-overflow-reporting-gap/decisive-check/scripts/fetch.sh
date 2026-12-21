#!/bin/sh
# Fetch every public file used by this check (about 35 MB).  Usage: sh fetch.sh DL_DIR
# Plain requests only.  echo.epa.gov asks for a 10 s crawl delay in robots.txt; the other pauses are courtesy.
set -eu
DL=$1; HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$DL"/echo_all "$DL"/echo_cur "$DL"/npdes "$DL"/ga "$DL"/hist "$DL"/exnet
E=https://echo.epa.gov/files/echodownloads
get(){ [ -s "$2" ] || { curl -sSL --fail -m 600 -o "$2" "$1"; sleep "$3"; }; }
get $E/all_sewer_overflow_and_collection_systems_tables.zip "$DL/all.zip" 10
get $E/current_sewer_overflow_and_collection_systems_tables.zip "$DL/current.zip" 10
unzip -oq "$DL/all.zip" -d "$DL/echo_all"; unzip -oq "$DL/current.zip" -d "$DL/echo_cur"
# one 8 MB table out of the 361 MB ICIS-NPDES archive, plus the 9 MB data-group table
for t in NPDES_SE_VIOLATIONS NPDES_DATA_GROUPS; do
  [ -s "$DL/npdes/$t.csv" ] || { python3 -I "$HERE/zip_range.py" $E/npdes_downloads.zip get $t.csv "$DL/npdes/$t.csv"; rm -f "$DL/npdes/$t.csv.deflate"; sleep 10; }
done
# Georgia's dated 30-day lists
for d in 20260105 20260601 20261102 20261217 20261218 20261221; do
  get https://epd.georgia.gov/document/document/sewagespillsreport$d/download "$DL/ga/ga_$d.xlsx" 5
done
# older copies of EPA's current file, from the Internet Archive
for t in 20250918205510 20260916220830 20261029063302; do
  get https://web.archive.org/web/${t}id_/$E/current_sewer_overflow_and_collection_systems_tables.zip "$DL/hist/$t.zip" 6
  mkdir -p "$DL/hist/$t"; unzip -oq "$DL/hist/$t.zip" -d "$DL/hist/$t"
done
# EPA's published XML schema for the state route
get https://www.exchangenetwork.net/schema/ICIS/5/ICIS_Schema_v5.16.zip "$DL/exnet/schema.zip" 3
unzip -oq "$DL/exnet/schema.zip" -d "$DL/exnet/xsd"
(cd "$DL" && shasum -a 256 all.zip current.zip npdes/*.csv ga/*.xlsx hist/*.zip exnet/schema.zip) > "$DL/sha256.txt"
echo "fetched into $DL"

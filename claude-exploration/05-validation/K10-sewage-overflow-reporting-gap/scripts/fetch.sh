#!/bin/sh
# Fetch the public source files used by scripts 01 to 06.
# Usage: sh fetch.sh <download dir>      (under 100 MB in total; run scripts with: python3 -I)
# All URLs are public bulk files or documented public APIs (Socrata, ArcGIS REST).
# Plain curl, no custom headers; one request per file, short pauses between hosts.
set -e
DL="${1:?usage: sh fetch.sh <download dir>}"
mkdir -p "$DL/echo" "$DL/echo_current" "$DL/md" "$DL/tx" "$DL/nc" "$DL/ny" "$DL/ct" "$DL/ma" "$DL/ca" "$DL/census"

# 1. EPA ECHO sewer overflow and bypass events: "all versions" file (used by the scripts) and "current" file (cross-check)
curl -sL -o "$DL/echo/echo_sso.zip" https://echo.epa.gov/files/echodownloads/all_sewer_overflow_and_collection_systems_tables.zip
(cd "$DL/echo" && unzip -o -q echo_sso.zip)
curl -sL -o "$DL/echo_current/cur.zip" https://echo.epa.gov/files/echodownloads/current_sewer_overflow_and_collection_systems_tables.zip
(cd "$DL/echo_current" && unzip -o -q cur.zip)
sleep 2

# 2. Maryland and Texas (Socrata)
curl -s -o "$DL/md/md_stgj-u72u.csv" 'https://opendata.maryland.gov/resource/stgj-u72u.csv?$limit=50000&$order=id'
curl -s -o "$DL/tx/tx_8kc5-95uk.csv" 'https://data.texas.gov/resource/8kc5-95uk.csv?$limit=100000&$order=incident_number'
sleep 2

# 3. North Carolina (ArcGIS FeatureServer, 1,000 records per page). Personal-name fields
#    (submitter, reporter, creator, editor) are deliberately not requested.
B='https://services2.arcgis.com/kCu40SDxsCGcuUWO/arcgis/rest/services/survey123_1766d0b5d5294b05a27751560c1f1f97_results/FeatureServer/0/query'
F='objectid,storm,incident_number,permit_with_name,owner,region,county,municipality,latitude,longitude,report_date,start_date,ongoing,end_date,volume,waterbody_type,volume_waterbody,cause,five_day,CreationDate,EditDate'
for off in 0 1000 2000 3000 4000 5000; do
  curl -s -o "$DL/nc/nc_$off.json" "$B?where=1%3D1&outFields=$F&returnGeometry=false&orderByFields=objectid&resultOffset=$off&resultRecordCount=1000&f=json"
  sleep 1
done

# 4. New York (one workbook)
curl -sL -o "$DL/ny/SPRTK_Data.xlsx" https://www.dec.ny.gov/fs/data/SPRTK_Data.xlsx
sleep 2

# 5. Connecticut: the annual workbooks are linked from the page below with revision
#    tokens in the query string, so the links are read from the page at run time.
curl -sL -o "$DL/ct/page.html" https://portal.ct.gov/deep/municipal-wastewater/ct-sewage-right-to-know
grep -o 'href="https://portal.ct.gov/-/media/deep/water/municipal_wastewater/srtk-annual-report/[^"]*\.xlsx[^"]*"' "$DL/ct/page.html" \
  | sed 's/^href="//; s/"$//; s/&amp;/\&/g' | sort -u | while read -r u; do
    n=$(basename "${u%%\?*}")
    case "$n" in *-sso-*|*-cso-*) curl -sL -o "$DL/ct/$n" "$u"; sleep 1;; esac
  done

# 6. Massachusetts: weekly archive of the state EEA data portal kept by the independent AMEND project
curl -sL -o "$DL/ma/EEADP_CSO.csv" https://openamend.org/data/EEADP_CSO.csv
sleep 2

# 7. California Water Boards flat file (Category 1 to 3 sanitary sewer spills)
curl -s -o "$DL/ca/Cat1-2-3-Spills.txt" https://www.waterboards.ca.gov/water_issues/programs/sso/docs/data_files/Cat1-2-3-Spills.txt

# 8. Census Bureau Vintage 2025 state population estimates
curl -sL -o "$DL/census/NST-EST2025-ALLDATA.csv" https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/state/totals/NST-EST2025-ALLDATA.csv
echo done

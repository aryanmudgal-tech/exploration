#!/bin/sh
# Download final-report ZIP bundles from the PREA Resource Center directory export
# for pre-specified state x facility-type strata (completed audits only).
# Usage: 03_fetch_report_zips.sh OUTDIR
OUT="$1"; mkdir -p "$OUT"
for st in "CA Lockup" "OK Prison" "IL Jail" "WA Community+Confinement" "OH Juvenile+Facility" "TX Jail" "CA Prison" "NY Prison"; do
  set -- $st; s=$1; c=$2
  name=$(echo "${s}_${c}" | tr -d '+')
  [ -s "$OUT/$name.zip" ] && { echo "$name exists"; continue; }
  res=$(curl -s -g -m 900 -o "$OUT/$name.zip" -w "%{http_code} %{size_download} %{time_total}" "https://www.prearesourcecenter.org/audit/directory/prea-audits.zip?d=$s&c=$c&field_audit_completion_status_value_1[Completed]=Completed&_format=audit_zip")
  echo "$name $res"
  sleep 5
done

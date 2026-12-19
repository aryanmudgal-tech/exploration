#!/bin/sh
# Fetch the PREA Resource Center audit directory CSV export, one state at a time.
# Usage: 01_fetch_directory.sh OUTDIR
OUT="$1"; mkdir -p "$OUT"
for s in AL AK AS AZ AR AA AE AP CA CO CT DE DC FL GA GU HI ID IL IN IA KS KY LA ME MH MD MA MI FM MN MS MO MT NE NV NH NJ NM NY NC ND MP OH OK OR PW PA PR RI SC SD TN TX UT VT VI VA WA WV WI WY; do
  code=$(curl -s -m 120 -o "$OUT/$s.csv" -w "%{http_code}" "https://www.prearesourcecenter.org/audit/directory/prea-audits.csv?d=$s&_format=csv")
  echo "$s $code $(wc -c < "$OUT/$s.csv")"
  sleep 1.5
done

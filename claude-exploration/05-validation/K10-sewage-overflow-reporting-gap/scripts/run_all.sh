#!/bin/sh
# Usage: sh run_all.sh <download dir> <output dir>     (after sh fetch.sh <download dir>)
set -e
H=$(cd "$(dirname "$0")" && pwd)
DL="${1:?download dir}"; OUT="${2:?output dir}"; mkdir -p "$OUT"
python3 -I "$H/01_echo.py" "$DL/echo" "$OUT" > /dev/null
python3 -I "$H/02_states_md_tx_nc.py" "$DL" "$OUT" > /dev/null
python3 -I "$H/03_states_ny_ct.py" "$DL" "$OUT" > /dev/null
python3 -I "$H/04_ma_and_overlap.py" "$DL" "$OUT" > /dev/null
python3 -I "$H/05_objection_tests.py" "$DL" "$OUT" > /dev/null
python3 -I "$H/06_ca_and_population.py" "$DL" "$OUT" > /dev/null
ls -1 "$OUT"

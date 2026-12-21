#!/bin/sh
# Run every test.  Usage: sh run_all.sh DL_DIR OUT_DIR   (run fetch.sh DL_DIR first; Python 3 standard library only)
set -eu
DL=$1; OUT=$2; S=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"; P="python3 -I"
A="$DL/echo_all"; C="$DL/echo_cur"; N="$DL/npdes"; J="$DL/ga_json"
$P "$S/ga_lists_to_json.py" "$J" "$DL"/ga/ga_*.xlsx
$P "$S/01_fill_rates.py" "$A" "$C" > "$OUT/01_fill_rates.txt"
$P "$S/02_compare_routes.py" "$C" > "$OUT/02_compare_routes.txt"
$P "$S/03_georgia_profile.py" "$A" "$C" > "$OUT/03_georgia_profile.txt"
$P "$S/04_ky_az_profile.py" "$A" "$C" > "$OUT/04_ky_az_profile.txt"
$P "$S/05_icis_second_source.py" "$C" "$N" > "$OUT/05_icis_second_source.txt"
$P "$S/06_quantity_in_sev.py" "$C" "$N" > "$OUT/06_quantity_in_sev.txt"
$P "$S/07_three_way.py" "$C" "$N" "$J"/*.json > "$OUT/07_three_way.txt"
$P "$S/08_residual_and_other_states.py" "$C" "$N" > "$OUT/08_residual_and_other_states.txt"
$P "$S/09_envirofacts_check.py" "$C" "$N" "$DL/envirofacts" 12 > "$OUT/09_envirofacts_check.txt"
$P "$S/10_history.py" 2025-09-18="$DL/hist/20250918205510" 2026-09-16="$DL/hist/20260916220830" 2026-10-29="$DL/hist/20261029063302" latest="$C" > "$OUT/10_history.txt"
$P "$S/11_multispill_days.py" "$N" "$J"/*.json > "$OUT/11_multispill_days.txt"
$P "$S/12_other_fields.py" "$C" > "$OUT/12_other_fields.txt"
$P "$S/13_event_level_summary.py" "$C" "$N" "$OUT" > "$OUT/13_event_level_summary.txt"
$P "$S/14_controls.py" "$C" "$N" "$J"/*.json > "$OUT/14_controls.txt"
$P "$S/16_what_is_left.py" "$C" "$N" > "$OUT/16_what_is_left.txt"
grep -A8 'complexType name="SewerOverflowBypassVolumeDetail"\|ref="icis:SewerOverflowBypassVolumeDetail"' "$DL/exnet/xsd/16/ICIS_SewerOverflowBypassEventReport_v5.16.xsd" > "$OUT/15_schema_volume_block.txt"
echo "outputs in $OUT"

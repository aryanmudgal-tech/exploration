#!/usr/bin/env python3
"""Measure what the WarnText corpus (Hugging Face dataset obadakr/warntext) already provides per
alerting authority, and how far a group-by on its public tables reproduces the usage counts
computed independently from OpenFEMA by c_analyze.py.

Usage: python3 -I d_warntext_overlap.py WT_ALERTS_MESSAGES.csv.gz WT_TESTS_MESSAGES.csv.gz WT_ALERTS_CODES.csv.gz
                                         WT_MANIFEST.json AUTH_TSV PER_AUTHORITY_PRIVATE.tsv OUT.json
Only aggregate counts are written."""
import sys, gzip, csv, json, collections
csv.field_size_limit(10**9)
A_MSG, T_MSG, A_CODES, MANIFEST, AUTH_TSV, PER_AUTH, OUT = sys.argv[1:8]
NWS = 200032

def read(fn):
    with gzip.open(fn, "rt", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
alerts, tests, codes = read(A_MSG), read(T_MSG), read(A_CODES)
man = json.load(open(MANIFEST))
listed = {int(r["cog"]) for r in csv.DictReader(open(AUTH_TSV, encoding="utf-8"), delimiter="\t")}
mine = {int(r["cog"]): r for r in csv.DictReader(open(PER_AUTH, encoding="utf-8"), delimiter="\t")}

about_test = collections.defaultdict(lambda: [0, 0])      # message_id -> [coded units, units flagged about_test]
for r in codes:
    if r["about_test"] in ("0", "1"):
        about_test[r["message_id"]][0] += 1; about_test[r["message_id"]][1] += int(r["about_test"])

def cog(r):
    try: return int(r["cog_id"])
    except Exception: return None
wt_any_alerts_tbl = {cog(r) for r in alerts}
wt_alert = {cog(r) for r in alerts if r["msg_type"] == "Alert"}
wt_alert_wea = {cog(r) for r in alerts if r["msg_type"] == "Alert" and r["channel_wea"] == "1"}
wt_alert_not_test = {cog(r) for r in alerts if r["msg_type"] == "Alert" and about_test[r["message_id"]][1] == 0}
wt_alert_not_test_coded = {cog(r) for r in alerts if r["msg_type"] == "Alert" and about_test[r["message_id"]][0] > 0 and about_test[r["message_id"]][1] == 0}
wt_tests = {cog(r) for r in tests}
wt_spanish = {cog(r) for r in alerts if r["msg_type"] == "Alert" and "es" in r["languages"].lower()}
n_alert_rows = sum(1 for r in alerts if r["msg_type"] == "Alert")
n_alert_rows_about_test = sum(1 for r in alerts if r["msg_type"] == "Alert" and about_test[r["message_id"]][1] > 0)

my = lambda k: {c for c, r in mine.items() if int(r[k]) > 0}
B, C, W1, W2 = my("B"), my("C"), my("W1"), my("W2")
L = listed - {NWS}          # WarnText leaves the National Weather Service out by design
N = len(listed)
out = {
    "warntext_version": man.get("version"), "records_sent_before": man.get("records_sent_before"), "retrieved": man.get("retrieved"),
    "rows": {"alerts_messages": len(alerts), "tests_messages": len(tests), "alerts_codes": len(codes)},
    "per_message_fields_that_an_authority_table_needs": ["cog_id", "organization", "authority_type", "sent_utc", "msg_type", "event_code",
        "channel_wea", "wea_handling", "languages", "counties", "about_missing_person", "codes.about_test"],
    "ships_per_authority_usage_table": False,
    "ships_list_of_authorities_with_no_message": False,
    "listed_authorities": N,
    "group_by_on_warntext": {
        "listed_with_a_real_Alert_row": len(wt_alert & L), "listed_without": N - len(wt_alert & L), "listed_without_if_nws_credited": N - len(wt_alert & L) - 1,
        "listed_without_any_row_in_either_table": N - len((wt_any_alerts_tbl | wt_tests) & L),
        "listed_with_only_test_rows": len((wt_tests & L) - (wt_any_alerts_tbl & L)),
        "listed_with_a_real_Alert_row_flagged_channel_wea": len(wt_alert_wea & L),
        "listed_with_a_real_Alert_row_not_coded_about_test": len(wt_alert_not_test & L),
        "listed_without_after_about_test_filter_nws_credited": N - len(wt_alert_not_test & L) - 1,
        "listed_with_spanish_in_a_real_Alert_row": len(wt_spanish & L),
        "real_Alert_rows": n_alert_rows, "real_Alert_rows_with_a_unit_coded_about_test": n_alert_rows_about_test,
    },
    "agreement_with_independent_openfema_computation": {
        "note": "both pulls end on 2026-12-20 (WarnText: records sent before 14:00Z; this replication: newest record 18:33Z)",
        "B_event_code_rule": {"both": len(wt_alert & B & L), "warntext_only": len((wt_alert & L) - B), "replication_only": len((B & L) - wt_alert)},
        "C_with_test_wording_rule_vs_about_test_filter": {"both": len(wt_alert_not_test & C & L), "warntext_only": len((wt_alert_not_test & L) - C), "replication_only": len((C & L) - wt_alert_not_test)},
        "WEA_W1_vs_channel_wea": {"both": len(wt_alert_wea & W1 & L), "warntext_only": len((wt_alert_wea & L) - W1), "replication_only": len((W1 & L) - wt_alert_wea)},
    },
}
json.dump(out, open(OUT, "w"), indent=1); print(json.dumps(out, indent=1))

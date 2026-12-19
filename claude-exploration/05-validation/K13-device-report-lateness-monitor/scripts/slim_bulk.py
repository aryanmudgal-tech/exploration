"""Extract a slim record-level table from openFDA device-event bulk partitions (zipped JSON).
Usage: python3 -I slim_bulk.py OUT.tsv FILE1.json.zip [FILE2 ...]
No names, no narratives are kept."""
import sys, json, zipfile, csv
out = sys.argv[1]
cols = ['mdr_report_key','report_number','report_source_code','date_received','date_manufacturer_received','date_report',
        'date_of_event','date_added','date_changed','type_of_report','suppl_dates_fda_received','suppl_dates_mfr_received',
        'summary_report_flag','exemption_number','noe_summarized','event_type','remedial_action','source_type','product_codes','n_text_summ']
with open(out, 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['part'] + cols)
    for fn in sys.argv[2:]:
        with zipfile.ZipFile(fn) as z:
            name = z.namelist()[0]
            data = json.loads(z.read(name))
        for r in data['results']:
            pcs = sorted({(d.get('device_report_product_code') or '') for d in (r.get('device') or [])})
            txt = ' '.join((t.get('text') or '') for t in (r.get('mdr_text') or []))
            summ = 1 if ('summariz' in txt.lower() or 'summary report' in txt.lower()) else 0
            row = [fn.rsplit('/',1)[-1][:6]]
            for c in cols[:-2]:
                v = r.get(c)
                if isinstance(v, list): v = '|'.join(str(x) for x in v)
                row.append('' if v is None else str(v).replace('\t',' ').replace('\n',' '))
            row += ['|'.join(pcs), summ]
            w.writerow(row)
        del data

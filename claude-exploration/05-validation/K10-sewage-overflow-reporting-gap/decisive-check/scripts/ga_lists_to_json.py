#!/usr/bin/env python3
"""Convert Georgia's published 30-day spill lists (XLSX) to JSON for the matching scripts.  The street address is
replaced by a short digest, so the JSON tells two locations apart without holding either.
Usage: python3 -I ga_lists_to_json.py OUT_DIR FILE.xlsx..."""
import sys, os, json, zipfile, re, hashlib, datetime as dt, xml.etree.ElementTree as ET
M='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def col(ref): return re.match(r'[A-Z]+',ref)[0]
def table(path):
    z=zipfile.ZipFile(path); ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        ss=[''.join(t.text or '' for t in si.iter(M+'t')) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).iter(M+'si')]
    sh=sorted(n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml$',n))[0]
    for r in ET.fromstring(z.read(sh)).iter(M+'row'):
        o={}
        for c in r.iter(M+'c'):
            v=c.find(M+'v'); t=c.get('t')
            s=''.join(x.text or '' for x in c.iter(M+'t')) if t=='inlineStr' else (ss[int(v.text)] if t=='s' else v.text) if v is not None else ''
            o[col(c.get('r'))]=(s or '').strip()
        yield o
WANT={'B':'BEGIN_DATE','E':'OVERFLOW_LOCATION','F':'QUANTITY','G':'OVERFLOW_TYPE','H':'PERMIT_NUMBER'}
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for f in sys.argv[2:]:
    H=None; D=[]
    for o in table(f):
        if H is None:
            U={k:re.sub(r'[^A-Z]+','_',v.upper()) for k,v in o.items()}
            if any('PERMIT' in v for v in U.values()): H={w:next(k for k,v in U.items() if n in v) for w,n in WANT.items()}
            continue
        r={w:o.get(k,'') for w,k in H.items()}
        if not r['H'] and not r['B']: continue
        if re.match(r'^\d{5}(\.\d+)?$',r['B']): r['B']=(dt.date(1899,12,30)+dt.timedelta(days=int(float(r['B'])))).isoformat()
        r['E']=hashlib.sha256(r['E'].lower().encode()).hexdigest()[:12] if r['E'] else ''; D.append(r)
    g=os.path.join(out,re.sub(r'\W+','_',os.path.basename(f).rsplit('.',1)[0])+'.json'); json.dump({'data':D},open(g,'w')); print(os.path.basename(g),'rows',len(D))

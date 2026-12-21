#!/usr/bin/env python3
"""Minimal standard-library XLSX reader. Usage: python3 -I xlsx_dump.py FILE [sheet-substring]
Prints sheet names, or tab-separated rows of the matching sheet."""
import sys, zipfile, re
import xml.etree.ElementTree as ET
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
def col(ref):
    c=re.match(r'[A-Z]+',ref).group(0); n=0
    for ch in c: n=n*26+ord(ch)-64
    return n-1
def load(path):
    z=zipfile.ZipFile(path); names=z.namelist()
    ss=[]
    if 'xl/sharedStrings.xml' in names:
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).iter(N+'si'):
            ss.append(''.join(t.text or '' for t in si.iter(N+'t')))
    wb=ET.fromstring(z.read('xl/workbook.xml'))
    rels={r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out=[]
    for s in wb.iter(N+'sheet'):
        t=rels[s.get(R+'id')]; p=t.lstrip('/') if t.startswith('/') else 'xl/'+t
        out.append((s.get('name'),p,s.get('state')))
    return z,ss,out
def rows(z,ss,p):
    root=ET.fromstring(z.read(p))
    for r in root.iter(N+'row'):
        o={}
        for c in r.iter(N+'c'):
            t=c.get('t'); v=c.find(N+'v')
            if t=='s' and v is not None: val=ss[int(v.text)]
            elif t=='inlineStr': val=''.join(x.text or '' for x in c.iter(N+'t'))
            else: val=v.text if v is not None else ''
            if val not in ('',None): o[col(c.get('r'))]=val
        yield int(r.get('r')),o
if __name__=='__main__':
    z,ss,sh=load(sys.argv[1])
    if len(sys.argv)<3:
        for n,p,st in sh:
            k=list(rows(z,ss,p)); print(n,'|',p,'|',st,'| rows',len(k))
    else:
        for n,p,st in sh:
            if sys.argv[2].lower() in n.lower():
                print('### SHEET',n)
                for i,o in rows(z,ss,p):
                    if o: print(i,'\t'.join('%d=%s'%(k,str(v).replace('\n',' // ')) for k,v in sorted(o.items())))

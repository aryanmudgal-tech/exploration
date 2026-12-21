#!/usr/bin/env python3
"""Print the overflow-payload rows of EPA's Data Exchange Template in a compact form.
Usage: python3 -I det_rows.py det.xlsx [name-substring ...]"""
import sys, importlib.util, os
spec=importlib.util.spec_from_file_location('xlsx_dump', os.path.join(os.path.dirname(os.path.abspath(__file__)),'xlsx_dump.py'))
x=importlib.util.module_from_spec(spec); spec.loader.exec_module(x)
z,ss,sh=x.load(sys.argv[1]); want=[w.lower() for w in sys.argv[2:]]
p=[p for n,p,s in sh if n=='DET Mapping'][0]
hdr=None
for i,o in x.rows(z,ss,p):
    if hdr is None: hdr=o; continue
    if o.get(5)!='SewerOverflowBypassEventReportSubmission': continue
    name=o.get(7,'')
    if want and not any(w in name.lower() for w in want): continue
    print('-'*100)
    print('row',i,'| Sort',o.get(4),'|',name,'| cardinality',o.get(0),'| schema',o.get(3),'| Added',o.get(1),'| Dep',o.get(2),'| Min',o.get(10),'| Max',o.get(11),'| Required',o.get(12),'| type',o.get(9),'| container',o.get(6))
    print('  DESC:',(o.get(8) or '')[:900])
    print('  RULE:',(o.get(16) or '')[:2500])
    print('  APP-A:',o.get(18),'|',(o.get(19) or '')[:900])

#!/usr/bin/env python3
"""Plain text of a DOCX, one paragraph or table row per line. Usage: python3 -I docx_txt.py FILE"""
import sys, zipfile
import xml.etree.ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
z=zipfile.ZipFile(sys.argv[1]); root=ET.fromstring(z.read('word/document.xml'))
def ptext(p): return ''.join((t.text or '') if t.tag==W+'t' else ('\t' if t.tag==W+'tab' else ('\n' if t.tag==W+'br' else '')) for t in p.iter() if t.tag in (W+'t',W+'tab',W+'br'))
def walk(e):
    for c in e:
        if c.tag==W+'p':
            s=ptext(c)
            if s.strip(): print(s)
        elif c.tag==W+'tbl':
            for r in c.iter(W+'tr'):
                print(' | '.join(' / '.join(ptext(p) for p in tc.iter(W+'p')) for tc in r.findall(W+'tc')))
        elif c.tag in (W+'sdt',W+'sdtContent'): walk(c)
walk(root.find(W+'body'))

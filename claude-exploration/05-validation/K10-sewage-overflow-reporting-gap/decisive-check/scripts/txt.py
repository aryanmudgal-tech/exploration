#!/usr/bin/env python3
"""Plain-text extraction of a saved HTML page. Usage: python3 -I txt.py FILE [main]"""
import sys, re, html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg'): s.skip+=1
        if t in('p','div','li','tr','h1','h2','h3','h4','h5','br','table','section'): s.o.append('\n')
        if t in('td','th'): s.o.append(' | ')
        if t=='a':
            h=dict(a).get('href') or ''
            s.h=h
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg') and s.skip: s.skip-=1
        if t=='a' and getattr(s,'h',''):
            if '--links' in sys.argv: s.o.append(' <'+s.h+'>')
            s.h=''
    def handle_data(s,d):
        if not s.skip: s.o.append(d)
p=P(); p.feed(open(sys.argv[1],encoding='utf-8',errors='replace').read())
t=''.join(p.o); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t); print(t)

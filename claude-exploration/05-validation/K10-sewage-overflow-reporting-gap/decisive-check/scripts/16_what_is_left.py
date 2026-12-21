#!/usr/bin/env python3
"""Where are the Georgia events that find no amount in either EPA file?  Counts only.
Usage: python3 -I 16_what_is_left.py EPA_CURRENT_DIR NPDES_DIR"""
import sys, csv, re, collections, datetime as dt
csv.field_size_limit(10**9); C,N=sys.argv[1:3]
def rows(p):
    with open(p,encoding='utf-8',errors='replace',newline='') as f: yield from csv.DictReader(f)
AM=re.compile(r'QUANTITY\s*:\s*\d|\d[\d,]*(?:\.\d+)?\s*(?:gal|gallons?)\b',re.I); pat=re.compile(r'overflow|sso|cso|bypass|spill|unauthorized discharge|unpermitted discharge|sewage',re.I)
V=collections.Counter(); A=collections.Counter()
for r in rows(N+'/NPDES_SE_VIOLATIONS.csv'):
    m=re.match(r'(\d\d)/(\d\d)/(\d{4})',r['SINGLE_EVENT_VIOLATION_DATE'] or '')
    if r['NPDES_ID'][:2]=='GA' and m and pat.search(r['VIOLATION_DESC'] or ''):
        k=(r['NPDES_ID'],'%s-%s-%s'%(m[3],m[1],m[2])); V[k]+=1; A[k]+=bool(AM.search(r['SINGLE_EVENT_VIOLATION_COMMENT'] or ''))
E=collections.Counter((r['permit_identifier'],r['sewer_overflow_bypass_start_datetime'][:10]) for r in rows(C+'/sewer_overflow_bypass_report_events.csv') if r['permit_identifier'][:2]=='GA')
for lab,K in (('one event that day',[k for k in E if E[k]==1]),('several events that day',[k for k in E if E[k]>1])):
    n=sum(E[k] for k in K); g=sum(min(E[k],A[k]) for k in K)
    print(lab,': permit-days',len(K),'events',n,'violation rows',sum(V[k] for k in K),'events that can take an amount',g,'left without',n-g,'(of these, no violation row that day',sum(E[k] for k in K if not V[k]),')')
print('all: events',sum(E.values()),'left without an amount',sum(E[k]-min(E[k],A[k]) for k in E))

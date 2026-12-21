#!/usr/bin/env python3
"""List or extract single members of a large public ZIP with ordinary HTTP range requests, so the
whole archive need not be downloaded. Waits 10 s between requests (echo.epa.gov robots.txt crawl delay).
Usage: python3 -I zip_range.py URL list | URL get MEMBER OUTFILE"""
import sys, struct, subprocess, time, zlib
url=sys.argv[1]; first=True
def rng(a,b,out=None):
    global first
    if not first: time.sleep(10)
    first=False
    cmd=['curl','-sS','--fail','-m','900','-r','%d-%d'%(a,b),url]
    if out: subprocess.run(cmd+['-o',out],check=True); return None
    return subprocess.run(cmd,check=True,capture_output=True).stdout
h=subprocess.run(['curl','-sSI','-m','60',url],check=True,capture_output=True).stdout.decode()
size=int([l.split(':')[1] for l in h.splitlines() if l.lower().startswith('content-length')][-1]); first=False
print('size',size,[l for l in h.splitlines() if l.lower().startswith('last-modified')])
tail=rng(size-65536,size-1); i=tail.rfind(b'PK\x05\x06')
n,cdsz,cdoff=struct.unpack('<HII',tail[i+10:i+20])
cd=tail[len(tail)-(size-cdoff):][:cdsz] if size-cdoff<=65536 else rng(cdoff,cdoff+cdsz-1)
p=0; mem={}
while p<len(cd) and cd[p:p+4]==b'PK\x01\x02':
    meth=struct.unpack('<H',cd[p+10:p+12])[0]; cs,us,fl,xl,cl=struct.unpack('<IIHHH',cd[p+20:p+34]); off=struct.unpack('<I',cd[p+42:p+46])[0]
    name=cd[p+46:p+46+fl].decode('utf-8','replace'); mem[name]=(meth,cs,us,off); p+=46+fl+xl+cl
if sys.argv[2]=='list':
    for k,(m,cs,us,off) in mem.items(): print('%-45s method %d compressed %12d uncompressed %13d'%(k,m,cs,us))
else:
    m,cs,us,off=mem[sys.argv[3]]; out=sys.argv[4]
    lh=rng(off,off+29); fl,xl=struct.unpack('<HH',lh[26:30]); s=off+30+fl+xl
    rng(s,s+cs-1,out+'.deflate')
    d=zlib.decompressobj(-15 if m==8 else 0) if m==8 else None
    with open(out+'.deflate','rb') as f, open(out,'wb') as g:
        while True:
            b=f.read(1<<20)
            if not b: break
            g.write(d.decompress(b) if d else b)
        if d: g.write(d.flush())
    print('wrote',out,'expected',us)

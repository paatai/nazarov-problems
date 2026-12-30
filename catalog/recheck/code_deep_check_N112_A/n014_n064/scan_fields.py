# Curated by Paata Ivanisvili
"""all field names in all certificate files n=14..64 with the dimensions in which they occur with a nonzero content; ranges of the parameters"""
import json, lzma, glob, re, os, tarfile, collections
from fractions import Fraction as F
EX='/cursor/stores/self/exchange/n112_middle/'; REP='/agent/repos/nazarov-problems/catalog/recheck/code_deep_check_N112_A/n014_n040/data/'
def nz(v):
    if isinstance(v,str):
        try: return F(v)!=0
        except ValueError: return True
    if isinstance(v,(list,dict)): return any(nz(x) for x in (v.values() if isinstance(v,dict) else v))
    return bool(v)
U=collections.defaultdict(set); PF=collections.defaultdict(set); R=collections.defaultdict(lambda:[None,None]); cnt=0; names=collections.Counter(); bad=[]
def rg(k,x):
    a=R[k]; a[0]=x if a[0] is None or x<a[0] else a[0]; a[1]=x if a[1] is None or x>a[1] else a[1]
def one(n,c):
    global cnt; cnt+=1
    for z in [c]+(c.get('passes') or []):
        for k,v in z.items():
            if k!='p' and nz(v): U[k].add(n)
        for k,v in z.get('p',{}).items(): PF[k].add(n)
        if 'kn' in z: rg('kn0',float(F(z['kn'][0]))); rg('knN',float(F(z['kn'][-1])))
        for a,b,xi,w in z.get('lat') or []: rg('xi',float(F(xi))); names[a]+=1; names[b]+=1
        for nm,w in z.get('wu') or []: names['wu:'+nm]+=1
        for k_,b1,w in z.get('cap') or []: rg('b1',float(F(b1)))
        for y0,w in z.get('tr') or []: rg('y0',float(F(y0)))
        for k_,ys,w in z.get('t2') or []: rg('ys*t',float(F(ys)/F(z['kn'][k_])))
        for e,y,al,w in z.get('pb') or []: rg('eps',float(F(e))); rg('al',float(F(al)))
        for k in ('ax','lx'):
            if z.get(k): 
                q=z[k]; (rg(k+'.B',float(F(q[0] if k=='lx' or len(q)==4 else q[1]))))
        if 'iota' in z and not F(z['iota'][0])<=F(z['iota'][1]): bad.append((n,'iota',z['iota']))
for n in range(14,41):
    for f in ('certs','pre'):
        p=REP+'n%d_%s.jsonl.xz'%(n,f)
        if os.path.exists(p):
            for z in lzma.open(p,'rt'): one(n,json.loads(z))
for f in sorted(glob.glob(EX+'certs_*.tgz')):
    n=int(re.search(r'certs_(\d+)',f)[1])
    if n>64: continue
    with tarfile.open(f) as t:
        for m in t.getmembers():
            b=os.path.basename(m.name)
            if re.match(r'n%d_certs\.jsonl'%n,b):
                d=t.extractfile(m).read(); d=lzma.decompress(d) if b.endswith('.xz') else d
                for z in d.decode().splitlines():
                    if z.strip(): one(n,json.loads(z))
def rng(L):
    L=sorted(L); o=[]
    for n in L:
        if o and n==o[-1][1]+1: o[-1][1]=n
        else: o.append([n,n])
    return ','.join('%d'%a if a==b else '%d-%d'%(a,b) for a,b in o)
print('records',cnt,'bad',bad); print({k:rng(v) for k,v in U.items()}); print('p:',{k:rng(v) for k,v in PF.items()}); print({k:[float('%.5g'%x) for x in v] for k,v in R.items()}); print(dict(names))

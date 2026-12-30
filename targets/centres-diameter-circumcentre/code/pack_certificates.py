# Curated by Paata Ivanisvili
"""Collects the certificates of one run of adapt0.py (tables <dir>/d*.txt, pickles /tmp/cert_ad_*.pkl) in one text file: one JSON object per line, numbers as exact hexadecimal floats, xz-compressed."""
import sys,re,glob,json,lzma,pickle,numpy as np
src,out=sys.argv[1],sys.argv[2]; n=0
with lzma.open(out,'wt') as f:
    for fn in sorted(glob.glob(src+'/d*.txt'),key=lambda s:int(re.search(r'd(\d+)\.txt$',s).group(1))):
        for ln in open(fn):
            m=re.match(r'd=(\d+) delta in \[([\d/]+),([\d/]+)\]',ln)
            if not m: continue
            d,a,b=m.groups(); c=pickle.load(open('/tmp/cert_ad_%s_%s.pkl'%(d,b.replace('/','_')),'rb')); assert c['d']==int(d)
            bl=[]
            for role,lo,items,Q in c['blocks']:
                Q=(np.asarray(Q)+np.asarray(Q).T)/2
                bl.append(dict(role=role,loc=lo,items=[[ty,list(map(int,e))] for ty,e in items],Q=[[float(Q[i,j]).hex() for j in range(i+1)] for i in range(len(Q))]))
            fr=[[name,[[list(map(int,e)),float(v).hex()] for e,v in D.items() if v!=0]] for name,D in c['free']]
            f.write(json.dumps(dict(d=int(d),a=a,b=b,M=float(c['M']).hex(),blocks=bl,free=fr))+'\n'); n+=1
print(n,"certificates written")

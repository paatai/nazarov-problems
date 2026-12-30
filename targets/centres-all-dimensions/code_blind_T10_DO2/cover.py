# Curated by Paata Ivanisvili
"""Covering of delta in [1/d,1] : chain delta_0=1 > delta_1 > ... ; U(delta_i) is a verified bound for |g| for all K with
(diam K)^2 <= 2(1+delta_i), and U(delta_i)^2 <= f^2 * 2(1+delta_{i+1}); f = 1.05*h (h = rational lower bound of h*_d) or f = c_4/2 lower bound."""
import sys, json, time, os
os.environ.setdefault('OMP_NUM_THREADS','1')
from fractions import Fraction as Fr
from math import sqrt, ceil
from multiprocessing import Pool
import cert3, hlow
DEN=10**5
def next_delta(U,f):
    t=U*U/(2*f*f)-1           # need 1+delta1 >= U^2/(2 f^2)
    return Fr(ceil(t*DEN),DEN)
def chain(a):
    d,ds,de,f,levels,strict=a
    out=[];cur=Fr(ds);t0=time.time()
    while cur>de:
        ok=False
        for (k,ce,minstep) in levels:
            U,R=cert3.bound(d,cur,k,ce)
            U=Fr(ceil(U*10**8),10**8)
            nx=next_delta(U,f)
            if strict: nx+=Fr(1,DEN)
            if cur-nx>=minstep:
                ok=True;break
        if not ok: return d,out,'FAIL at delta=%s'%float(cur),time.time()-t0
        out.append((str(cur),str(max(nx,de)),k,ce,str(U),float(R.res)))
        cur=nx
    return d,out,'ok',time.time()-t0
if __name__=='__main__':
    d0,d1,nw=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); fn=sys.argv[4]
    jobs=[]
    for d in range(d0,d1+1):
        h,m=hlow.hstar_low(d); f=Fr(105,100)*h
        lev=[(2,1,Fr(2,1000)),(2,2,Fr(1,1000)),(3,1,Fr(1,1000))]
        jobs.append((d,Fr(1),Fr(1,d),f,lev,False))
    res={}
    with Pool(nw) as p:
        for d,out,st,t in p.imap_unordered(chain,jobs):
            print('d',d,st,'number of certificates',len(out),'min step %.4f'%min([float(Fr(o[0])-Fr(o[1])) for o in out] or [0]),'levels',sorted(set((o[2],o[3]) for o in out)),'time %.0fs'%t,flush=True)
            res[d]=dict(status=st,chain=out)
            json.dump(res,open(fn,'w'),indent=0)

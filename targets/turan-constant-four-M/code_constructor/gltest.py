# Curated by Paata Ivanisvili
# Gauss-Lucas property of the coefficients P_j of q = sum P_j(z) e^{i mu_j z} vanishing at n-1 real points: real parts of zeros of P_j in [min T, max T] ?
import numpy as np, sys
from multiprocessing import Pool
from flint import acb_mat, acb, arb, ctx, acb_poly
from kernelE import *
from e2test import solve, make
def job(q):
    cl,T,name=q; 
    try: F=solve(cl,T,0.0,3000)
    except Exception as e: return None
    lo,hi=min(T),max(T); w=0; off=0; info=None
    for i,(f,k) in enumerate(cl):
        co=F.q[off:off+k]; off+=k
        if k<2: continue
        try: z=acb_poly(co).roots()
        except Exception as e: continue
        for r in z:
            x=float(r.real.mid())+0.5; d=max(lo-x,x-hi)
            if d>w: w=d; info=(i,x,float(r.imag.mid()))
    return w,info,name
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); k=int(sys.argv[4]); N=int(sys.argv[5])
    for s in [float(z) for z in sys.argv[3].split(',')]:
        with Pool(8) as P: res=[r for r in P.imap(job,[make(rng,n,s,k) for _ in range(N)]) if r]
        b=[r for r in res if r[0]>1e-9]; m=max(res,key=lambda r:r[0]); print("s=%.1f k=%d n=%d: %d cases, %d violations, worst %.2e %s %s"%(s,k,n,len(res),len(b),m[0],m[1],m[2] if m[0]>0 else ''),flush=True)

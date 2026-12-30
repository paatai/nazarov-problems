# Curated by Paata Ivanisvili
import numpy as np, sys
from fam2 import *
from scipy.optimize import brentq
def wfor(k,eps,ell,r2fac=1.0):
    taus=np.exp(np.linspace(np.log(1e-4),np.log(6),200))
    g=np.array([gas(k,eps,np.array([np.sqrt(k*r2fac)]),t)[0][0] for t in taus])
    def F(w):
        sup,av=psi_stats(ell,w,taus); return (g*sup).max()-1
    if F(1e-3)<0: return 0.0
    if F(ell*0.9999)>0: return None
    return brentq(F,1e-3,ell*0.9999)
for k in [int(float(v)) for v in sys.argv[1].split(',')]:
    for eps in [float(v) for v in sys.argv[2].split(',')]:
        ps=[]
        for ell in (1.2,1.6,2.0,2.4,2.8):
            w=wfor(k,eps,ell)
            if w is not None: ps.append((ell,w))
        res,D=run(k,eps,ps,verbose=False)
        for r in res: print(k,eps,'l=%.2f w=%.3f w/l=%.3f Ipos=%.4f G=%.4f ratio=%.3f maxTh=%.4f'%(r[4],r[5],r[5]/r[4],r[1],r[2],r[2]/r[1],r[3]),flush=True)

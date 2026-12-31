# Curated by Paata Ivanisvili
"""Audit: compare the own candidate (level n arcs) with the certified lower bound w(xi) <= B(xi) of paper/cww-constant (node values of rf2f.npz)."""
import numpy as np, sys, time
from cand2 import *
n=int(sys.argv[1]) if len(sys.argv)>1 else 7
C=Cand(3,n)
z=np.load('../../../paper/cww-constant/code/rf2f.npz'); xi=z['xi']; w=z['w']
sel=(xi>1)&(xi<1.7245); X=xi[sel]; Wt=w[sel]; out=[]
t0=time.time()
for x in X:
    r=C.B(float(x)); out.append(float(r[0]) if r is not None else np.nan)
B=np.array(out); D=B-Wt
print('nodes',len(X),'nan',np.isnan(B).sum(),'time %.0f'%(time.time()-t0))
print('min B-w = %.3e at x=%.6f ; max B-w = %.3e at x=%.6f'%(np.nanmin(D),X[np.nanargmin(D)],np.nanmax(D),X[np.nanargmax(D)]))
for lo,hi in ((1,1.1),(1.1,1.2),(1.2,1.4),(1.4,1.41),(1.41,1.6),(1.6,1.65),(1.65,1.7),(1.7,1.7245)):
    s=(X>lo)&(X<=hi); print((lo,hi),s.sum(),'min %.2e max %.2e'%(np.nanmin(D[s]),np.nanmax(D[s])))
np.savez('cmp.npz',X=X,B=B,W=Wt)

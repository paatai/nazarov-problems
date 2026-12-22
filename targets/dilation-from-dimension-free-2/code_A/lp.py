# Curated by Paata Ivanisvili
# Evidence for constructor_A.md, section 8, item (1). K=(0,1), D=(0,F), gap (F,1). Find beta in [0,1] on the gap with
#   int_F^z beta e^{sr} dr <= P(z)-P(F)^d P(z)^(1-d),  P(x)=int_0^x e^{sr}dr,  for all z in (F,1], s in R   [= (LC) for all log-affine measures]
# maximize int beta. Dimension-free bound: 1-F^d. Sharp one-dimensional bound (n=1): d(1-F).
import numpy as np
from scipy.optimize import linprog
def P(s,x): return x if abs(s)<1e-9 else np.expm1(s*x)/s
def run(d,F,n=120):
    e=np.linspace(F,1,n+1); A=[];b=[]
    S=np.concatenate((-np.geomspace(.2,150,26),[0],np.geomspace(.2,150,26)))
    for s in S:
        for k in range(4,n+1,4):
            z=e[k]; sh=max(s*z,0); 
            w=np.array([ (np.exp(s*e[i+1]-sh)-np.exp(s*e[i]-sh))/s if abs(s)>1e-9 else e[i+1]-e[i] for i in range(k)])
            Pz=(np.exp(s*z-sh)-np.exp(-sh))/s if abs(s)>1e-9 else z; PF=(np.exp(s*F-sh)-np.exp(-sh))/s if abs(s)>1e-9 else F
            rhs=Pz-PF**d*Pz**(1-d); m=w.sum(); row=np.zeros(n); row[:k]=w/m; A.append(row); b.append(rhs/m)
    A=np.array(A); A[np.abs(A)<1e-12]=0; b=np.array(b)+1e-12
    for meth in ('highs-ipm','highs-ds'):
        r=linprog(-(np.diff(e))*n,A_ub=A,b_ub=b,bounds=[(0,1)]*n,method=meth)
        if r.x is not None: return float(np.diff(e)@r.x), r.x
    return float('nan'),None
for d in (.3,.5,.7):
    for F in (.05,.2,.5,.8):
        v,x=run(d,F); print("delta=%.1f |D|=%.2f: max|B| = %.5f ; dimension-free 1-|D|^d = %.5f ; sharp n=1 bound d(1-|D|) = %.5f"%(d,F,v,1-F**d,d*(1-F)),flush=True)

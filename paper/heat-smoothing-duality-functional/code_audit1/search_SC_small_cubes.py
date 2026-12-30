# Curated by Paata Ivanisvili
# search for a counterexample to (1.5) among all functions in T_d on small cubes
import numpy as np
from scipy.linalg import hadamard
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def run(n,d,p,starts):
    al=1-2/p; M=2**n; W=hadamard(M).astype(float); deg=np.array([bin(i).count("1") for i in range(M)]); idx=np.where(deg>=d)[0]; B=W[idx]
    Nmat=lambda g: W @ (deg*(W @ g))/M
    def Q(a):
        f=a @ B; s=np.sign(f); r=np.abs(f)**(p/2); R=s*r; NR=Nmat(R); Nr=Nmat(r); num=(R*NR+al*r*Nr).mean(); den=(r*r).mean(); q=num/den
        g=2*(NR+al*Nr*s-q*R)/M/den*(p/2)*np.abs(f)**(p/2-1); return q/d,(B @ g)/d
    v=[]
    for k in range(starts):
        a=rng.normal(size=len(idx))*(rng.random(len(idx))<rng.uniform(.05,1)); a[rng.integers(len(idx))]+=1
        r=minimize(Q,a,jac=True,method="L-BFGS-B",options=dict(maxiter=2000)); v.append((r.fun,np.sum(np.abs(r.x)>1e-3*np.abs(r.x).max())))
    v.sort(); return v
for p in (2.5,4,8,20):
    for n,d in ((3,1),(3,2),(4,2),(4,3),(5,2),(5,3),(6,2),(6,3),(6,4)):
        v=run(n,d,p,60); print("p=%g n=%d d=%d smallest quotient/d %.9f (terms %d), next different value %.5f"%(p,n,d,v[0][0],v[0][1],min([x[0] for x in v if x[0]>1+1e-5],default=float('nan'))),flush=True)

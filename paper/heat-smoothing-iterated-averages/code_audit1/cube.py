# Curated by Paata Ivanisvili
# Paper audit 1: small cubes. (1) inf over d-tails of E|f|^{p-2} f Delta f / (d E|f|^p); (2) the inequality at one time (4.3) with the cube gradient.
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def walsh(n):
    H=np.array([[1.]])
    for _ in range(n): H=np.block([[H,H],[H,-H]])
    return H
def run(n,d,p,starts):
    m=1<<n; H=walsh(n); lev=np.array([bin(i).count('1') for i in range(m)]); idx=np.where(lev>=d)[0]; B=H[:,idx]; l=lev[idx]
    def fg(c):
        c=c/np.linalg.norm(c); f=B @ c; Df=B @ (l*c); af=np.abs(f)
        ph=af**(p-2)*f; N=(ph*Df).mean(); D=(af**p).mean()
        gN=B.T @ ((p-1)*af**(p-2)*Df)/m+l*(B.T @ ph)/m; gD=p*(B.T @ ph)/m
        g=(gN*D-N*gD)/D**2; g-=c*(g @ c)
        return N/D,g
    best=9e9
    for s in range(starts):
        c=rng.normal(size=len(idx))*np.exp(-rng.random()*3*(l-d)/max(1,n-d))
        if s%3==0: c=np.array([np.random.default_rng(s).normal(size=n+1)[k] for k in l])  # symmetric start
        r=minimize(fg,c,jac=True,method='L-BFGS-B',options=dict(maxiter=400,ftol=1e-10,gtol=1e-7)); best=min(best,r.fun)
    return best/d
print('min of E|f|^{p-2} f Delta f/(d E|f|^p) on d-tails (local search); in brackets: times log(ed)')
for n in (4,5,6):
    for p in (3,4,6,8,12):
        v=[run(n,d,p,8) for d in range(1,n+1)]
        print('n=%d p=%2d 2/p=%.3f:'%(n,p,2/p),' '.join('%.3f(%.2f)'%(x,x*np.log(np.e*(i+1))) for i,x in enumerate(v)),flush=True)

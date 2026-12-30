# Curated by Paata Ivanisvili
# high precision version of check (ii): D_X(p)/m for sums with prescribed zeros (determinants with mpmath/flint)
import numpy as np
from flint import acb_mat, acb, arb, ctx
from multiprocessing import Pool
ctx.prec=600
I_=acb(0,1)
def coef(L,T): # cofactors of the matrix e^{i lam_j t_k}
    n=len(L); A=[[ (I_*arb(float(l))*arb(float(t))).exp() for l in L] for t in T]; c=[]
    for j in range(n):
        M=acb_mat([[r[k] for k in range(n) if k!=j] for r in A]) if n>1 else None
        d=M.det() if n>1 else acb(1); c.append(d if j%2==0 else -d)
    return c
def ev(L,c,t): 
    s=acb(0)
    for l,cc in zip(L,c): s+=cc*(I_*arb(float(l))*arb(float(t))).exp()
    return float(abs(s).log().mid())
def job(seed):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(12):
        n=int(rng.integers(2,8)); m=n-1; kind=int(rng.integers(0,3))
        lam=np.sort(rng.random(n)) if kind==0 else np.sort(np.concatenate([.02*rng.random(n//2),1-.02*rng.random(n-n//2)])) if kind==1 else np.sort(10**(-4*rng.random(n)))
        lam=(lam-lam.min())/(lam.max()-lam.min())-.5; S=10**rng.uniform(-1,3)*m; L=lam*S
        z=rng.random()*10**(-3*rng.random()); T=np.sort(z*(1+.3*rng.random()*(rng.random(m)-.5))) if rng.random()<.6 else np.sort(rng.random(m)*10**(-3*rng.random(m)))
        c=coef(L,T); p0=ev(L,c,0.); D=[]
        for X in np.geomspace(1e-3,1,9):
            t=(np.arange(400)+.5)/400*X; D.append((p0-np.mean([ev(L,c,x) for x in t]))/m)
        out.append((max(D),np.mean(D),n,S/m))
    return out
if __name__=="__main__":
    with Pool(8) as P: R=np.array([x for r in P.map(job,range(64)) for x in r])
    i=np.argmax(R[:,0]);j=np.argmax(R[:,1]); print("samples",len(R),"max single scale D_X/m = %.4f (n=%d,S/m=%.2f), C_0=1.2785; max average over 9 scales = %.4f (n=%d,S/m=%.2f)"%(R[i,0],R[i,2],R[i,3],R[j,1],R[j,2],R[j,3]))

# Curated by Paata Ivanisvili
# Hostile audit of N129-C: Proposition 7.1 for m=2 and m=3. N(F)=max |q_t(x)|/sup_F|q_t| over x in [0,min F] and zeros t in
# [min F,max F]; F = two or three intervals; the first gap is closed in 6 steps; printed: smallest increment of log N relative to
# the previous step (Proposition 7.1: >= 0 up to the optimisation error), separately for gaps <= 2.19 and larger gaps.
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def q_vals(lam,t,pts):
    n=len(lam); M=np.exp(1j*np.outer(t,lam)); u,s,vh=np.linalg.svd(M); c=vh[-1].conj()
    return np.exp(1j*np.outer(pts,lam))@c
def logN(lam,F,starts=None):
    a,b=F[0][0],F[-1][1]; m=len(lam)-1
    grid=np.concatenate([np.linspace(u,v,60) for u,v in F]); xs=np.linspace(0,a,7) if a>0 else np.array([0.])
    def obj(t):
        t=np.clip(np.sort(t),a,b)
        for i in range(1,m):
            if t[i]-t[i-1]<1e-5: t[i]=t[i-1]+1e-5
        v=np.abs(q_vals(lam,t,np.concatenate([xs,grid]))); return -(np.log(v[:len(xs)].max())-np.log(v[len(xs):].max()))
    best=np.inf; bt=None
    k=np.arange(1,m+1); st=[a+(b-a)*(1-np.cos((2*k-1)*np.pi/(2*m)))/2]+[np.sort(rng.uniform(a,b,m)) for _ in range(5)]
    if starts is not None: st=[starts]+st
    for t0 in st:
        r=minimize(obj,t0,method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-9,maxiter=900))
        if r.fun<best: best=r.fun; bt=np.clip(np.sort(r.x),a,b)
    return -best,bt
T=float(sys.argv[2]) if len(sys.argv)>2 else 100
for hmax in (2.19,4.0,6.0):
    t0=time.time(); worst=9; cnt=0; big=0
    while time.time()-t0<T/3:
        m=int(rng.integers(2,4)); g=hmax*np.where(rng.random(m)<.5,1,rng.random(m)); lam=np.concatenate([[0],np.cumsum(g)]); lam-=lam.mean()
        k=int(rng.integers(2,4)); cut=np.sort(rng.random(2*k)); F=[(cut[2*i],cut[2*i+1]) for i in range(k)]
        if min(v-u for u,v in F)<.02 or F[1][0]-F[0][1]<.03: continue
        gap=F[1][0]-F[0][1]; prev,tb=logN(lam,F)
        for j in range(1,7):
            tau=gap*j/6; G=[(F[0][0]+tau,F[0][1]+tau)]+F[1:]
            if j==6: G=[(F[0][0]+tau,F[1][1])]+F[2:]
            cur,tb=logN(lam,G,tb)
            if prev>1e-3: worst=min(worst,cur-prev); cnt+=1
            prev=cur
    print("gaps <=",hmax,": steps",cnt," smallest increment of log N(F(tau)) per step: %.2e"%worst,flush=True)

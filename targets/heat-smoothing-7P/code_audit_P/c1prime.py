# Curated by Paata Ivanisvili
# maximize log||P_s(f (P_s u)^a)||_2 - log||f||_p - a log||u||_2 + d s over f in T_d (cube n) and u>=0; must be <=0 if (C1') holds
import numpy as np, sys, time
from scipy.optimize import minimize
n=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); K=2**n
W=np.array([[(-1)**bin(i&k).count('1') for k in range(K)] for i in range(K)],float); lev=np.array([bin(k).count('1') for k in range(K)])
def run(d,a,s):
    p=2/(1-a); idx=np.where(lev>=d)[0]; B=W[:,idx]; P=(W*np.exp(-s*lev)) @ W.T/K
    def fun(z):
        c=z[:len(idx)]; w=z[len(idx):]; f=B @ c; u=w*w; U=np.maximum(P @ u,1e-300); Ua=U**a; H=P @ (f*Ua); q=np.mean(H*H); PH=P @ H
        fm=np.abs(f).max(); np_=np.mean((np.abs(f)/fm)**p); nn=np.mean(u*u)
        val=0.5*np.log(q)-np.log(fm)-np.log(np_)/p-0.5*a*np.log(nn)+d*s
        gf=PH*Ua/K/q-np.sign(f)*(np.abs(f)/fm)**(p-1)/fm/np_/K
        gu=P @ (PH*f*a*Ua/U)/K/q-a*u/K/nn
        return -val,-np.concatenate([B.T @ gf,gu*2*w])
    best=-1e9
    c0=rng.normal(size=len(idx)); 
    if rng.random()<.5: c0=0.2*c0; c0[rng.integers(0,len(idx))]=1
    f0=B @ c0; u0=np.abs(f0)**(p/2/ (1+rng.random()*3)); u0=u0/u0.max()+1e-3*rng.random(K)
    if rng.random()<.5: u0=np.abs(rng.normal(size=K))
    r=minimize(fun,np.concatenate([c0,np.sqrt(u0)]),jac=True,method='L-BFGS-B',options=dict(maxiter=3000,ftol=1e-15,gtol=1e-11))
    return -r.fun
t0=time.time(); best={}
while time.time()-t0<T:
    d=rng.integers(1,n+1); a=float(rng.choice([0.1,0.3,0.5,0.7,0.9,0.98])); s=float(10**rng.uniform(-1.2,0.5)); v=run(d,a,s)
    best[d]=max(best.get(d,(-1e9,)),(v,a,s)); best['cnt']=best.get('cnt',0)+1
print("n=%d"%n,{k:(tuple(np.round(x,14)) if k!='cnt' else x) for k,x in best.items()})

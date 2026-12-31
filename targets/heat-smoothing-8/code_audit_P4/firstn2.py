# Curated by Paata Ivanisvili
# harder search for the first-level critical slope c*, symmetric f, windows of levels, continuation in n; also records the level content of the maximiser
import numpy as np, sys, time
from scipy.optimize import minimize
from multiprocessing import Pool
from t1 import Rad
from first import abc
def setup(n,rho):
    S=Rad(n); Pm=S.ker(rho); Nm=np.array([S.N(e) for e in np.eye(n+1)]).T; ds=np.sqrt(S.mu); B=(ds[:,None]*Nm)/ds[None,:]; w,U=np.linalg.eigh((B+B.T)/2); return S,Pm,Nm,U/ds[:,None]
def job(a):
    n,rho,q,seed,par=a; S,Pm,Nm,E=setup(n,rho); m=n+1; rng=np.random.default_rng(seed); t0=time.time()
    def val(u):
        mx=np.abs(u).max()
        if mx<1e-200: return 0.
        A,B1,C,_,_=abc(S,Pm,Nm,q,u/mx)
        if not np.isfinite(A+B1+C) or A<=1e-8*(1+abs(B1)+abs(C)): return 0.
        d=B1*B1-A*C; return (-B1+np.sqrt(d))/A if d>0 else 0.
    if par=='space': f=lambda z: -val(z)
    else: f=lambda z: -val(E@z)
    best=(0.,None)
    while time.time()-t0<100:
        cand=[]
        for t in range(150):
            if par=='space':
                k=np.arange(m); k0=rng.uniform(0,n); wd=10.**rng.uniform(-.5,1.2); z=np.exp(-(k-k0)**2/(2*wd**2))*np.cos(rng.uniform(0,np.pi)*k+rng.uniform(0,6.3))*np.exp(rng.normal()*.3*k)*(1 if t%2 else rng.normal(size=m))
            else:
                lo=rng.integers(0,n+1); hi=min(n,lo+rng.integers(0,8)); z=rng.normal(size=m)*((np.arange(m)>=lo)&(np.arange(m)<=hi))
            cand.append((f(z),tuple(z)))
        cand.sort(key=lambda x:x[0])
        for v,z in cand[:2]:
            z=np.array(z); o=minimize(f,z/np.abs(z).max(),method='L-BFGS-B',options=dict(maxiter=250,maxfun=60000)); 
            if -o.fun>best[0]: best=(-o.fun,o.x if par!='space' else np.linalg.lstsq(E,o.x,rcond=None)[0])
            if time.time()-t0>110: break
    c=best[1]; lev='' if c is None else ' levels '+','.join("%d:%.2f"%(i,x) for i,x in enumerate(c/np.abs(c).max()) if abs(x)>.05*np.abs(c).max())[:150]
    return a,best[0],lev
if __name__=="__main__":
    qs=[float(x) for x in sys.argv[1].split(',')]; jobs=[(n,rho,q,s,par) for q in qs for rho in (1e-3,.03,.2) for n in (5,12,30,70) for s,par in ((1,'space'),(2,'lev'))]
    with Pool(8) as P: R=P.map(job,jobs,chunksize=1)
    for q in qs:
        for rho in (1e-3,.03,.2):
            print("q=%.2f rho=%g: "%(q,rho)," ".join("n=%d: %.4f"%(n,max(x[1] for x in R if x[0][:3]==(n,rho,q))) for n in (5,12,30,70)),flush=True)
        for n in (5,30,70):
            b=max((x for x in R if x[0][0]==n and x[0][2]==q),key=lambda x:x[1]); print("   maximiser n=%d rho=%g c*=%.4f"%(n,b[0][1],b[1]),b[2])

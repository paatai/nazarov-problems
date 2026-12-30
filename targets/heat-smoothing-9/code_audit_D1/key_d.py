# Curated by Paata Ivanisvili
# Test of (KEY_d) on small cubes: sup over f in T_d of
#   r1 = <(d-N)_+R,R> / (k^2 <min(N,d)|R|,|R|>),  r2 = the same with k instead of k^2,  and of (STAR): min of sum_j(||f||^p-||E_jf||^p)/(d||f||^p)
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def setup(n):
    N=2**n; W=np.array([[(-1)**bin(x&s).count("1") for s in range(N)] for x in range(N)],float); L=np.array([bin(s).count("1") for s in range(N)]); return W,L
for n,d in ((3,2),(4,2),(4,3),(5,2),(5,3)):
    W,L=setup(n); idx=np.where(L>=d)[0]; M=2**n
    flips=[np.arange(M)^(1<<j) for j in range(n)]
    for p in (2.5,3.0,4.0,8.0,20.0):
        q=p/2; k=1-1/q
        def parts(z):
            f=W[:,idx] @ z; f=f/np.abs(f).max(); R=np.sign(f)*np.abs(f)**q; a=np.abs(R)
            Rh=W.T @ R/M; ah=W.T @ a/M
            low=(np.maximum(d-L,0)*Rh**2).sum(); mid=(np.minimum(L,d)*ah**2).sum(); high=(np.maximum(L-d,0)*Rh**2).sum()
            star=sum((np.abs(f)**p).mean()-(np.abs((f+f[fl])/2)**p).mean() for fl in flips)/(d*(np.abs(f)**p).mean())
            return low,mid,high,star
        b1=b2=0;s=9
        for t in range(14 if n<5 else 6):
            z0=rng.normal(size=len(idx))*np.exp(rng.normal(size=len(idx))*rng.choice([0,1.5]))
            r=minimize(lambda z:-(lambda u:u[0]/(k*k*u[1]+1e-9))(parts(z)),z0,method="BFGS",options=dict(maxiter=300)); b1=max(b1,-r.fun)
            r=minimize(lambda z:-(lambda u:u[0]/(k*u[1]+u[2]+1e-9))(parts(z)),z0,method="BFGS",options=dict(maxiter=300)); b2=max(b2,-r.fun)
            r=minimize(lambda z:parts(z)[3],z0,method="BFGS",options=dict(maxiter=300)); s=min(s,r.fun)
        print(f"n={n} d={d} p={p}: sup low/(k^2 mid)={b1:.4f}  sup low/(k mid+high)={b2:.4f}  min STAR/d={s:.5f}",flush=True)

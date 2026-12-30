# Curated by Paata Ivanisvili
# try to refute k_p(f) >= c min(p,d): minimise k_p over T_d(n), n<=6 (all functions) and over symmetric functions (n large, well conditioned coordinates g=w^{1/p} f)
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gammaln
from multiprocessing import Pool
def walsh(n):
    H=np.ones((1,1))
    for _ in range(n): H=np.kron(H,[[1,1],[1,-1]])
    return H,np.array([bin(i).count('1') for i in range(2**n)])
def small(a):
    n,d,p,seed=a; rng=np.random.default_rng(seed); H,lev=walsh(n); B=H[:,lev>=d]; m=B.shape[1]; best=99
    def fg(c):
        f=B @ c; s=np.abs(f).max(); f=f/s; A=np.abs(f)+1e-300; R=np.sign(f)*A**(p/2); NR=H @ (lev*(H @ R))/2**n; D=R @ R; k=(R @ NR)/D
        return k,(B.T @ ((NR-k*R)*p*A**(p/2-1)))/D/s
    X=1-2*((np.arange(2**n)[:,None]>>np.arange(n))&1); starts=[]
    maj=np.sign(X.sum(1)+.5*X[:,0]); par=np.prod(X,1)
    for h in (np.prod(X[:,:d],1),maj*np.prod(X[:,:max(d-1,0)],1),maj*par,(X.sum(1)==n)*1.,np.prod(X[:,:d],1)*(1+.3*X[:,-1]),par*(1+.2*X.sum(1))): starts.append(B.T @ h/2**n)
    starts+= [rng.normal(size=m)*(1. if t%2 else (rng.random(m)<.3)) for t in range(30)]
    for c in starts:
        if np.abs(c).max()<1e-9: continue
        pp=[q for q in (2.,4.,8.,16.,32.,64.,128.,256.) if q<=p]
        for _ in range(2):
            r=minimize(fg,c,jac=True,method="L-BFGS-B",options=dict(maxiter=500)); c=r.x/np.abs(r.x).max()
        if r.fun<best: best=r.fun; bc=c
    return n,d,p,best
def sym(a):
    n,d,p,seed=a; rng=np.random.default_rng(seed); j=np.arange(n+1); lw=gammaln(n+1)-gammaln(j+1)-gammaln(n-j+1)-n*np.log(2); v=np.exp(lw*(1-1/p)); V=[v/np.linalg.norm(v)]; x=(2*j-n)/n
    for i in range(n):
        u=x*V[-1]
        for _ in range(3):
            for w in V: u=u-w*(w @ u)
        if np.linalg.norm(u)<1e-13: break
        V.append(u/np.linalg.norm(u))
    Q=np.array(V[:d]).T; U,S,_=np.linalg.svd(np.eye(n+1)-Q @ Q.T); B=U[:,:n+1-d]; best=99
    sa,sb=np.sqrt(j[1:]),np.sqrt(n-j[:-1])
    def fg(c):
        g=B @ c; s=np.abs(g).max(); g=g/s; A=np.abs(g)+1e-300; r=np.sign(g)*A**(p/2); e=sa*r[1:]-sb*r[:-1]; D=r @ r; k=.5*(e @ e)/D; q=np.zeros(n+1); q[1:]+=sa*e; q[:-1]-=sb*e
        return k,(B.T @ ((q-2*k*r)*(p/2)*A**(p/2-1)))/D/s
    st=[]
    for t in range(24):
        c0=rng.uniform(0,n) if t%3 else n/2; wd=rng.uniform(.3,3)*max(1,np.sqrt(n/max(d,1))); st.append(B.T @ (np.exp(-((j-c0)/wd)**2)*(1. if t%2 else (-1.)**j)))
    for c in st:
        for _ in range(3): r=minimize(fg,c,jac=True,method="L-BFGS-B",options=dict(maxiter=800)); c=r.x/np.abs(r.x).max()
        if r.fun<best: best=r.fun
    return n,d,p,best
if __name__=="__main__":
    with Pool(8) as P:
        J=[(n,d,p,7) for n in (3,4,5,6) for d in range(1,n+1) for p in (2.,4.,8.,16.,64.,256.)]; R=P.map(small,J,chunksize=1)
        print("all functions, n<=6: min k_p, and min k_p/min(p,d)")
        for n in (3,4,5,6):
            for d in range(1,n+1): print(f" n={n} d={d}:",[(p,round(float(b),3)) for (nn,dd,p,b) in R if nn==n and dd==d])
        print(" smallest k/d:",min(b/d for n,d,p,b in R)," smallest k/min(p,d):",min(b/min(p,d) for n,d,p,b in R))
        J=[(n,d,p,3) for n in (12,24,48,96) for d in sorted({2,4,n//8,n//4,n//2,3*n//4}) if d>=1 for p in (2.5,6.,20.,100.,400.)]; R=P.map(sym,J,chunksize=1)
        print("symmetric functions: k_p/d")
        for n in (12,24,48,96):
            for d in sorted({dd for nn,dd,_,_ in R if nn==n}): print(f" n={n} d={d}:",[(p,round(float(b)/d,3)) for (nn,dd,p,b) in R if nn==n and dd==d])
        print(" smallest k/d:",min(b/d for n,d,p,b in R)," smallest k/min(p,d):",min(b/min(p,d) for n,d,p,b in R))

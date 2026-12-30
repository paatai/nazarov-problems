# Curated by Paata Ivanisvili
# (A) example for the depth limit in SC Section 4 with d=5: R=1 on x_1=-1, R=a x_2x_3x_4 on x_1=1 (the bookkeeping uses no tail condition)
# (B) (TOT): minimum over T_d(n) of (<NR,R>+alpha<N|R|,|R|>)/||R||^2, alpha=1-2/p ; conjectured >= d   (not claimed as proved)
# (C) two-sided comparison E f* N f <= 2<NR,R> and >= 4(p-1)/p^2 <NR,R>
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
from tree_star import tree,walsh
from min_k import sym
def small(a):
    n,d,p,seed=a; rng=np.random.default_rng(seed); H,lev=walsh(n); B=H[:,lev>=d]; m=B.shape[1]; N=2**n; al=1-2/p; best=99
    def fg(c):
        f=B @ c; s=np.abs(f).max(); f=f/s; A=np.abs(f)+1e-300; r=A**(p/2); sg=np.sign(f); R=sg*r; NR=H @ (lev*(H @ R))/N; Nr=H @ (lev*(H @ r))/N; D=R @ R; T=(R @ NR+al*(r @ Nr))/D
        return T,(B.T @ ((sg*NR+al*Nr-T*r)*2*sg*(p/2)*A**(p/2-1)))/D/s
    for t in range(40):
        c=rng.normal(size=m)*(1. if t%3==0 else (rng.random(m)<rng.uniform(.1,.6)))
        if not np.abs(c).max(): continue
        for _ in range(2): z=minimize(fg,c,jac=True,method="L-BFGS-B",options=dict(maxiter=500)); c=z.x/np.abs(z.x).max()
        best=min(best,z.fun)
    return n,d,p,best
if __name__=="__main__":
    n=5; X=1-2*((np.arange(32)[:,None]>>np.arange(n))&1); a=.1; R=np.where(X[:,0]<0,1.,a*X[:,1]*X[:,2]*X[:,3]); H,lev=walsh(n); c=H @ R/32; k=(lev*c*c).sum()/(c*c).sum(); d=5
    for md in (2,3): L,q=tree(R,n,4*k/d,md); print(f"(A) d=5, tau={4*k/d:.3f}, depth limit {md}: leaves (weight, depth, energy, max influence, still influential):",[(round(w,4),dd,round(e,2),round(i,2),b) for w,dd,e,i,b in L])
    with Pool(8) as P: res=P.map(small,[(n,d,p,s) for n in (3,4,5,6) for d in range(1,n+1) for p in (2.2,3.,4.,6.,10.,20.,60.) for s in (1,2)],chunksize=1)
    print("(B) min over all runs of T/d:",min((b/d,n,d,p) for n,d,p,b in res)); print("    by p:",{p:round(float(min(b/d for n,d,pp,b in res if pp==p)),4) for p in (2.2,3.,4.,6.,10.,20.,60.)})
    rng=np.random.default_rng(0); u,v=rng.normal(size=(2,10**6))*10.**rng.uniform(-3,1,size=(2,10**6))
    for p in (2.,2.5,4.,10.,50.):
        S=lambda x,e:np.sign(x)*np.abs(x)**e; q=(S(u,p-1)-S(v,p-1))*(u-v)/(S(u,p/2)-S(v,p/2))**2; print(f"(C) p={p}: ratio between {q.min():.4f} and {q.max():.4f}; 4(p-1)/p^2 = {4*(p-1)/p**2:.4f}")

# Curated by Paata Ivanisvili
# Lemma 1 on a small example: E_p N_{JK}(p,n) (all p at depth n+4) against the bound (1/4)(l_JK/l)^{d_b} a^{-(n-J)s} P(|U-l_JK V|<=(2+l)a^{n-J}).
import numpy as np, math, itertools
from check import setup, strings
def test(a,b,lam,n,samples,seed=1):
    da,db,s,th=setup(a,b); k=math.ceil(n*th); rng=np.random.default_rng(seed)
    wm,wp=(1-2*a)/2,2/(1-2*b)
    c1=math.ceil(math.log((1-2*a)/(2+2*lam))/math.log(a)); 
    X=np.array([[ (i>>j)&1 for j in range(n)] for i in range(2**n)]); Y=np.array([[ (i>>j)&1 for j in range(k)] for i in range(2**k)])
    x0=(1-a)*X @ (a**np.arange(n)); y0=(1-b)*Y @ (b**np.arange(k)); Lx=a**n; Ly=lam*b**k
    N={}; M=0.0; other=0.0
    ext=30
    for _ in range(samples):
        w=rng.integers(0,2,n+ext); v=rng.integers(0,2,k+ext)
        p=(1-a)*(w @ (a**np.arange(n+ext)))+lam*(1-b)*(v @ (b**np.arange(k+ext)))
        # pi(Q) lies in [lo,lo+Lx+Ly]; dist to the convex hull is a lower bound for dist to pi(Q): counts at least as many Q
        lo=x0[:,None]+lam*y0[None,:]; d=np.maximum(np.maximum(lo-p,p-lo-Lx-Ly),0); I=np.argwhere(d<=a**n)
        M+=len(I)
        for i,j in I:
            dx=np.nonzero(X[i]!=w[:n])[0]; dy=np.nonzero(Y[j]!=v[:k])[0]
            if len(dx) and len(dy) and dx[0]<n-c1 and (X[i,dx[0]]-w[dx[0]])==-(Y[j,dy[0]]-v[dy[0]]):
                N[(dx[0],dy[0])]=N.get((dx[0],dy[0]),0)+1
            else: other+=1
    print("a=%.3f b=%.3f n=%d k=%d c1=%d E M_n=%.2f, not type (e): %.2f"%(a,b,n,k,c1,M/samples,other/samples))
    for J in range(0,n-c1):
        m=n-J; u,_=strings(a,min(m+3,11)); tu=_; v_,tv=strings(b,min(math.ceil((m+3)*th),11))
        for K in range(0,k):
            l=lam*b**K/a**J
            pu=2.0**(-tu-len(bin(1))*0)*2.0**(-min(m+3,11)); pv=2.0**(-tv.astype(float))*2.0**(-min(math.ceil((m+3)*th),11))
            cw=np.concatenate([[0],np.cumsum(pu)]); R=(2+lam)*a**m
            P=float(np.sum(pv*(cw[np.searchsorted(u,l*v_+R,'right')]-cw[np.searchsorted(u,l*v_-R,'left')])))
            bd=0.25*(l/lam)**db*a**(-m*s)*P
            if N.get((J,K),0)>0 or (wm<=l<=wp and bd>0): print("  J=%d K=%d l_JK=%.3f in W:%s  E N=%.3f  bound %.3f"%(J,K,l,wm<=l<=wp,N.get((J,K),0)/samples,bd))
test(1/4,1/5,1.0,7,400); test(0.3,0.12,1.0,8,300)

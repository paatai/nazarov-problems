# Curated by Paata Ivanisvili
# Theorem 2, item 6, n=1. For a log-concave mu with a density, the substitution u=F(x) maps mu to Lebesgue measure on (0,1) and normalized
# restrictions of mu to segments to uniform measures on segments. (6.1) for restrictions of mu to [y,z] reads |B n [y,x)| <= h(x-y, z-x), h(g,p)=g+p-(g+p)^(1-d) p^d,
# and h is nonincreasing in p, so z=1 is the strongest case. Let D = set of x with |B n (y,x)| <= h(x-y,1-x) for all y<x, |B n (x,z)| <= h(z-x,x) for all z>x.
# D contains the image of A^sharp. CLAIM (*): 1-|B| >= |D|^d. For B = finite union of intervals the critical y are the left end points of B (0<=dh/dg<1), the critical z the right end points,
# so membership in D is decided exactly at every x (up to rounding); |D| is computed by bisection of the finitely many boundary points.
import numpy as np, sys
def h(g,p,d): return (g+p)-(g+p)**(1-d)*p**d
def margin(x,l,r,d):
    """min over critical y,z of h - |B n ..|, vectorized in x; >=0 iff x in D"""
    x=np.atleast_1d(x)[:,None]
    cum=np.concatenate(([0],np.cumsum(r-l)))                      # |B n (0,l_i)| = cum[i]
    Bx=np.clip(np.minimum(x,r)-l,0,None).sum(1,keepdims=True)      # |B n (0,x)|
    left=np.where(l<x, h(np.maximum(x-l,0),1-x,d)-(Bx-cum[:-1]), np.inf)
    right=np.where(r>x, h(np.maximum(r-x,0),x,d)-(cum[1:]-Bx), np.inf)
    return np.minimum(left.min(1),right.min(1))
def sizeD(l,r,d,n=4000):
    g=np.unique(np.concatenate((np.linspace(1e-9,1-1e-9,n),l+1e-12,l-1e-12,r+1e-12,r-1e-12))); g=g[(g>0)&(g<1)]
    m=margin(g,l,r,d)>=-1e-13; tot=0.
    a,b=g[:-1],g[1:]; both=m[:-1]&m[1:]; tot=(b-a)[both].sum()
    ch=np.where(m[:-1]!=m[1:])[0]
    if len(ch):
        lo,hi=a[ch].copy(),b[ch].copy(); s=m[ch]
        for _ in range(40):
            c=(lo+hi)/2; mc=margin(c,l,r,d)>=-1e-13; same=mc==s; lo=np.where(same,c,lo); hi=np.where(same,hi,c)
        tot+=np.where(s,lo-a[ch],b[ch]-lo).sum()
    return tot
def rnd(rng,k,frac,kind):
    if kind==0: p=np.sort(rng.random(2*k))
    elif kind==1: p=np.sort(rng.beta(.4,.4,2*k))
    else: p=np.sort(1-rng.random(2*k)**3)
    l,r=p[0::2].copy(),p[1::2].copy(); L=(r-l)*frac; s=rng.random(k) if rng.random()<.5 else (np.zeros(k) if rng.random()<.5 else np.ones(k))
    l=l+s*(r-l-L); return l,l+L
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); worst=[]
    N=int(sys.argv[2]) if len(sys.argv)>2 else 3000; nz=0
    for t in range(N):
        d=rng.uniform(.05,.95); l,r=rnd(rng,rng.integers(1,12),rng.uniform(.02,1),rng.integers(0,3)); D=sizeD(l,r,d); A=1-(r-l).sum()
        if D>1e-6: nz+=1; worst.append((A/D**d,d,A,D,len(l)))
    worst.sort(); print("random sets:",N,"with |D|>1e-6:",nz,"; five smallest quotients (1-|B|)/|D|^d:"); [print("  %.9f  delta=%.3f |A|=%.4f |D|=%.4f intervals=%d"%w) for w in worst[:5]]
    # equality case: B=(u^d,1), D=(0,u)
    for u,d in ((.2,.5),(.5,.3),(.05,.7)):
        l,r=np.array([u**d]),np.array([1.]); print("equality case u=%.2f d=%.1f: |D|=%.9f, quotient %.9f"%(u,d,sizeD(l,r,d),(u**d)/sizeD(l,r,d)**d))

# Curated by Paata Ivanisvili
# Test of the claim in O4 of audit_hostile_A.md (evidence only): n = 2, P = [0,1]^2, centre z, x near z, doubling measures sigma given by random dyadic weights (each child gets
# at least 10% of the mass of its parent), depth 6.  We print the minimum over many random sigma (and a local search) of
#      l^s * sum |T h_{I',I''}(x)| / sigma(P)  over all dyadic I in P with side >= 2^{-M} and all pairs of children, only I whose closure does not contain z (so no truncation enters),
# for one Riesz kernel y1/|y|^3 (Stein elliptic), Beurling, y1*y2/|y|^4, and for a kernel that is Stein elliptic but not gradient elliptic (radial factor with flat pieces).
import numpy as np
rng=np.random.default_rng(3); D=6; N=2**D
g=(np.arange(N)+0.5)/N; X,Y=np.meshgrid(g,g,indexing='ij'); X=X-0.5; Y=Y-0.5; r=np.hypot(X,Y)
def flat(r):                                   # r^{-2} * factor in [1,2] such that the product is constant on [4^{-j-1/2}*..]: staircase with flat pieces, smoothed
    t=np.log2(1/r); j=np.floor(t); u=t-j; return 4.0**(j+np.clip(2*u-0.5,0,1))
K={'one riesz':X/r**3,'beurling Re':(X*X-Y*Y)/r**4,'y1y2/r^4':X*Y/r**4,'staircase (Stein elliptic, not gradient elliptic)':flat(r)*np.where(np.abs(np.arctan2(Y,X))<0.4,1.0,0.0)+flat(r)*np.where(np.abs(np.arctan2(Y,X))>=0.4,np.cos(np.minimum((np.abs(np.arctan2(Y,X))-0.4)*2,np.pi/2)),0.0)}
def measure(W):                                 # W: list of arrays of child weights
    m=np.ones((1,1))
    for d in range(D):
        m=np.repeat(np.repeat(m,2,0),2,1)*W[d]
    return m
def weights():
    W=[]
    for d in range(D):
        n=2**d; a=rng.dirichlet(np.ones(4)*rng.choice([0.3,1,5]),size=(n,n))*0.6+0.1; w=np.empty((2*n,2*n))
        w[0::2,0::2]=a[...,0]; w[1::2,0::2]=a[...,1]; w[0::2,1::2]=a[...,2]; w[1::2,1::2]=a[...,3]; W.append(w)
    return W
def pool(a): return a[0::2,0::2]+a[1::2,0::2]+a[0::2,1::2]+a[1::2,1::2]
def val(m,k,M):
    s=0; km=k*m; mm=m
    lev=D
    while lev>=1:
        # cubes of level lev-1 (side 2^{-(lev-1)}) with children of level lev
        if lev-1<=M:
            n=2**(lev-1); c=[(mm[i::2,j::2],km[i::2,j::2]) for i in (0,1) for j in (0,1)]
            idx=np.arange(n); far=np.ones((n,n),bool); h=2.0**(-(lev-1)); lo=idx*h; 
            touch=(lo<=0.5)&(lo+h>=0.5); far&=~(touch[:,None]&touch[None,:])
            for p in range(4):
                for q in range(p):
                    a,ka=c[p]; b,kb=c[q]; mn=np.minimum(a,b); s+=(np.abs(ka/a-kb/b)*mn)[far].sum()
        mm=pool(mm); km=pool(km); lev-=1
    return s
for name,k in K.items():
    best=[]
    for M in (3,4,5):
        b=min(val(measure(weights()),k,M) for _ in range(300)); W=weights(); v=val(measure(W),k,M)
        for it in range(1500):
            W2=[w.copy() for w in W]; d=rng.integers(D); V=weights(); 
            if rng.random()<0.5: W2[d]=0.7*W2[d]+0.3*V[d]
            else:
                n=2**d; i,j=rng.integers(n),rng.integers(n); W2[d][2*i:2*i+2,2*j:2*j+2]=V[d][2*i:2*i+2,2*j:2*j+2]
            v2=val(measure(W2),k,M)
            if v2<v: W,v=W2,v2
        best.append(min(b,v))
    print(name,'| minimum found for M=3,4,5:',' '.join('%.3g'%b for b in best),flush=True)

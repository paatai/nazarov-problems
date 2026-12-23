"""Audit check of part 3 (zonal functions, 300 even harmonics; independent of the author's code).
(1) Theorem E: N_k(K) for k near n/m, bodies with sign changes of the transform; (2) Lemma 5: sup |dN_k/dk| over bodies, also with long spikes;
(3) Proposition G: R(Tf) >= R(f) for random signed f; (4) Theorem H: iteration from functions close to 1 in L^p but with large spikes: R -> 1 and the part of
T^j f outside the ellipsoid family -> 0; (5) the pointwise bound of r(u) in the proof of Theorem H: false for large u if q>3."""
import os
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
from scipy.special import gammaln,roots_gegenbauer
rng=np.random.default_rng(11)
class Z:
    def __init__(s,n,J=300,Q=1000):
        s.n=n; a=(n-2)/2; s.t,w=roots_gegenbauer(Q,a); s.w=w/w.sum(); s.th=np.arccos(abs(s.t)); s.J=J
        N=2*J; i=np.arange(1,N+1); b=np.sqrt(i*(i+2*a-1)/(4*(i+a)*(i+a-1))); P=[np.ones(Q)]; P.append(s.t*P[0]/b[0])
        for m in range(1,N-1): P.append((s.t*P[m]-b[m-1]*P[m-1])/b[m])
        s.Y=np.array(P[0:N:2]); s.Yw=s.Y*s.w
    def m(s,k):
        j=np.arange(s.J); n=s.n; return (-1.)**j*np.exp(gammaln(j+k/2)+gammaln((n-k)/2)-gammaln(j+(n-k)/2)-gammaln(k/2))
    def lam(s,f,k): return ((s.Yw@f)*s.m(k))@s.Y
    def mean(s,f): return (s.w*f).sum()
    def R(s,f,k): return s.mean(abs(s.lam(f,k))**(s.n/k))**(k/s.n)/s.mean(abs(f)**(s.n/(s.n-k)))**((s.n-k)/s.n)
bump=lambda x:np.where(abs(x)<1,np.exp(1-1/np.maximum(1-x*x,1e-12)),0.)
def body(s):
    r=np.exp(sum(rng.normal()*rng.choice([.2,.6,1.])/i*np.cos(2*i*s.th) for i in range(1,rng.integers(2,7))))
    if rng.random()<.5: r=r+10**rng.uniform(-1,1)*bump((s.th-rng.choice([0,rng.uniform(0,1.5)]))/10**rng.uniform(-1.3,0))
    return r
for n,k0 in((3,.75),(5,1.25),(6,1.5),(7,7/4),(8,8/6)):
    s=Z(n); B=[body(s) for _ in range(200)]
    for k in(.93*k0,1.07*k0):
        v=[s.R(r**(n-k),k) for r in B]; sg=sum(s.lam(r**(n-k),k).min()<0 for r in B)
        h=1e-4; dv=[abs(s.R(r**(n-k-h),k+h)-s.R(r**(n-k+h),k-h))/2/h for r in B]
        print(f"(1,2) n={n} n/k={n/k:6.3f}: max N_k-1 = {max(v)-1:9.2e} over 200 bodies ({sg} with sign changes); sup |dN_k/dk| = {max(dv):.3f}",flush=True)
for n,k in((5,2),(7,2),(8,3)):
    s=Z(n); q=n/k; p=n/(n-k); T=lambda f:np.sign(s.lam(f,k))*abs(s.lam(f,k))**(q-1)
    d=[]
    for _ in range(150):
        f=rng.normal(size=8)/np.arange(1,9)@s.Y[:8]; d.append(s.R(T(f),k)-s.R(f,k))
    print(f"(3) ({n},{k}): min of R(Tf)-R(f) over 150 signed f = {min(d):9.2e} (>=0)",flush=True)
    for r0,M in((.15,6.),(.08,12.)):
        f=1+M*bump(s.th/r0); hp=s.mean(abs(f/s.mean(f**p)**(1/p)-1)**p)**(1/p); tr=[]
        for j in range(400):
            f=f/s.mean(abs(f)**p)**(1/p)
            if j in(0,1,2,5,10,20,50,100,200,399):
                g=abs(f)**(-2/(n-k)); c=s.Yw[:2]@g; e=c@s.Y[:2]; ell=np.where(e>0,e,np.nan)**(-(n-k)/2)      # best quadratic form for f^{-2/(n-k)}
                tr.append((j,1-s.R(f,k),s.mean(abs(abs(f)-ell)**p)**(1/p) if (e>0).all() else np.nan))
            f=T(f)
        print(f"(4) ({n},{k}) spike height {M}, radius {r0}, ||h||_p={hp:.3f}: (j, 1-R, distance to an ellipsoid function) "+' '.join(f"({a},{b:.1e},{c:.1e})" for a,b,c in tr),flush=True)
for q in(2.5,3.5):
    u=np.array([1e1,1e2,1e3,1e4]); s_=min(1,q-2); r=abs(1+u)**(q-1)-1-(q-1)*u; print(f"(5) q={q}: |r(u)|/|u|^(1+s) at u=10,...,10^4: {np.round(r/u**(1+s_),2)}")

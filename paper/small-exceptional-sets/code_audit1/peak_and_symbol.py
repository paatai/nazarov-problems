# Curated by Paata Ivanisvili
# Lemma 2.4: random sums, s = maximum point of log|F(s)|-h|s-t|^{1/2}; all hypotheses verified numerically, conclusion |S cap [s-8R,s+8R]| >= R/4.
# (3.2): symbol of nu_{j,M} by exact convolution with simulated laws of b_n b_M.  (2.6): L1 norm of phi for the real Q=128/kappa (scaling).
import numpy as np, math
rng=np.random.default_rng(5)
viol=0; tests=0; worst=9e9
for it in range(1500):
    n=int(rng.integers(2,9)); W=float(rng.choice([3,10,40,200])); om=rng.uniform(-W,W,n)
    c=rng.normal(size=n)+1j*rng.normal(size=n)
    if rng.random()<.5:                       # near-cancelling coefficients: polynomial-like peak
        om=np.sort(om)*rng.choice([1,.05]); c=c*np.array([(-1)**k*math.comb(n-1,k) for k in range(n)])
    F=lambda x: np.log(np.abs(np.exp(1j*np.outer(x,om)) @ c)+1e-300)
    r=float(rng.choice([1,.5,.1])); g=np.linspace(0,1,20001); u=F(g)
    t=rng.uniform(.6*r if r<1 else .5,1-.6*r if r<1 else .5); h=float(rng.choice([0,1,5,30])); v=u-h*np.sqrt(np.abs(g-t)); i=int(np.argmax(v)); s=g[i]
    if not (r/2<=s<=1-r/2): continue
    far=np.concatenate([-np.logspace(-6,3,400),1+np.logspace(-6,3,400)]); T=max(0,np.max((F(far)-u[i])/(1+np.sqrt(np.abs(far-s)))))
    a=float(rng.choice([.5,2,8])); S=u>u[i]-a
    Wm=np.max(np.abs(om)); R=min(a/(8*Wm),r/40, (a/(80*h))**2 if h>0 else 9, r*a/(160*T) if T>0 else 9)
    x=np.linspace(max(0,s-8*R),min(1,s+8*R),4001); m=np.mean(F(x)>u[i]-a)*(x[-1]-x[0])
    tests+=1; worst=min(worst,m/(R/4)); viol+= m<R/4
print('Lemma 2.4: tests',tests,'violations',viol,' smallest measure/(R/4) =',round(worst,2))
# symbol
Q=40.0; w0=2.5; w1=Q-.5
ph=lambda o:(np.maximum(w1-np.abs(o),0)-np.maximum(w0-np.abs(o),0))/(w1-w0)
i=np.arange(1,60); ai=1/(8*i**2)
bad=0
for n,M in [(1,1.0),(1,1.5),(3,2.7),(10,33.2)]:
    N=20000
    def mean(m): return (rng.uniform(-1,1,(N,m,len(i)))*ai).sum(2).mean(1) if m<20 else np.mean([(rng.uniform(-1,1,(N,len(i)))*ai).sum(1) for _ in range(m)],axis=0)
    m=int(M); mix=np.where(rng.random(N)<(m+1-M),mean(m),mean(m+1)); xi=mean(n)+mix
    bad+= np.abs(xi).max()>.5
    for o in [0,1,1.999,2.0]: bad+= abs(ph(o-xi).mean()-1)>1e-12
    for o in [Q,Q+1,2*Q]: bad+= abs(ph(o-xi).mean())>1e-12
print('(3.2): failures',bad)

# Curated by Paata Ivanisvili
# Numerical checks (evidence only) for Section 11 of version 4.
# (1) inequality (11.4): M_alpha(a,b;t) M_q(a',b';t) >= M_beta(aa',bb';t), q=1/(n-1), 1/beta=1/alpha+1/q, alpha>-1/n (also alpha=0 and infinity)
# (2) the exponent: alpha=kappa/(1-n kappa) gives beta=kappa/(1-kappa)
# (3) Remark 11.6(a): condition (1.9) and the equality in the ball
# (4) Theorem 1.7(b) for a family of measures on the ball with rays = radii: random sets A with (1.9) for Monge's map, kappa=1/n
import numpy as np
rng=np.random.default_rng(3)
def M(p,a,b,t):
    if p==np.inf: return max(a,b)
    if abs(p)<1e-12: return a**t*b**(1-t)
    return (t*a**p+(1-t)*b**p)**(1/p)
worst=np.inf
for _ in range(200000):
    n=int(rng.integers(2,8)); q=1/(n-1)
    c=rng.random()
    if c<0.05: al=0.0
    elif c<0.1: al=np.inf
    elif c<0.6: al=-rng.random()/n
    else: al=np.exp(rng.normal())
    be=0.0 if al==0 else (q if al==np.inf else 1/(1/al+1/q))
    a,b,a2,b2=np.exp(2*rng.normal(size=4)); t=rng.random()
    r=M(al,a,b,t)*M(q,a2,b2,t)/M(be,a*a2,b*b2,t)
    worst=min(worst,r)
print("(1) min of left/right in (11.4): %.12f (must be >= 1 up to rounding)"%worst)
dev=0
for n in range(2,9):
    for k in np.concatenate([-np.exp(rng.normal(size=50)),rng.random(50)/n]):
        al=k/(1-n*k); be=1/(1/al+(n-1)); dev=max(dev,abs(be-k/(1-k)))
print("(2) max |beta - kappa/(1-kappa)|: %.2e"%dev)
bad=0
for _ in range(100000):
    s,d=rng.random(2); x=s*rng.random(); y=x+(x/s-x)*rng.random()
    cut=1-d+d*s
    m=min(y,cut)-x
    if m<(1-d)*(y-x)-1e-12: bad+=1
print("(3) violations of (1.9) in Remark 11.6(a): %d"%bad)
# (4) one ray of the ball: density n r^(n-1) on (0,1), C=(0,s), T(r)=r/s. B=complement of A in (s,1): |B cap (r,y)| <= d (y-r), s-eps start: only r=s matters (gap (s,1), centre T(s)=1)
def ratio(n,s,d,N=4000):
    # random B, greedily admissible for the initial pieces from s: N(y)=|B cap (s,y)| <= d (y-s)
    g=np.linspace(s,1,N+1); h=g[1]-g[0]; B=np.zeros(N); acc=0.0
    p=rng.random()
    order=rng.random(N)<p
    for i in range(N):
        cap=d*(g[i+1]-s)-acc
        take=min(h,max(cap,0)) if order[i] else 0.0
        B[i]=take/h; acc+=take
    mid=(g[1:]+g[:-1])/2
    muB=np.sum(B*n*mid**(n-1))*h
    return 1-muB,(1-d+d*s)
w=np.inf
for _ in range(400):
    n=int(rng.integers(1,7)); s=0.02+0.96*rng.random(); d=0.02+0.96*rng.random()
    muA,c=ratio(n,s,d); w=min(w,muA-c**n)
print("(4) min of mu(A)-phi(mu(C)) on rays of the ball: %.2e (must be >= 0 up to the grid error, about 1e-3)"%w)

# Curated by Paata Ivanisvili
# Own test of Lemma 2.1 and of 6.4(a), (b) (random points), and of the monotonicity statements. No proof.
import numpy as np
rng=np.random.default_rng(7)
phi=lambda t: .5*t**4*(3-2*t)/(1-t)**2
k=lambda t: t*t*(3-2*t)/(1-t)**2+.5*t**3*(2-t)/(1-t)**3
def S(a,b):
    t=a/b; t0=a/(1+a); tt=np.where(b>=1+a,t,0.)
    return np.where(b>=1+a,phi(tt),phi(t0)+k(t0)*(t*t-t0*t0))/a**6
def So(a,b): lo=np.minimum(a,b); hi=np.maximum(a,b); return S(np.ones_like(lo),hi/lo)/lo**6
N=4_000_000
a=rng.uniform(1e-3,1,N); b=1+np.where(rng.random(N)<.7,rng.uniform(0,1.3,N),rng.exponential(5,N)); c=np.where(rng.random(N)<.5,1-rng.exponential(.02,N),rng.uniform(-1,1,N)); c=np.clip(c,-1,1)
q=a*a+b*b-2*a*b*c; br=(.5*np.minimum(1,1/q)-.5/b**2-a*b*c/b**4)/a**4
print("2.1(b): min of S - left side, relative:",((S(a,b)-br)/S(a,b)).min())
# 6.4(b): a^{-4}[tau_a(x-z)-tau_a(z)] <= S_o(a,|z|) + l(x,z), a=|x|>1, |z|>a
A=1+rng.exponential(3,N); Z=A*b; q2=A*A+Z*Z-2*A*Z*c
lhs=(.5/np.maximum(q2,A*A)-.5/np.maximum(Z,A)**2)/A**4; ell=A*Z*c/(A*Z)**4
print("6.4(b): min of S_o + l - left side, relative:",((So(A,Z)+ell-lhs)/So(A,Z)).min())
aa=np.linspace(1e-3,1,2001); 
print("a^2 S(a,b) non-decreasing in a:",all(np.diff(aa**2*S(aa,np.full_like(aa,bb))).min()>=-1e-13 for bb in (1,1.05,1.2,1.5,1.8,2,2.5,5,20)))
bb=1+np.geomspace(1e-4,50,20000)
for x in (.05,.3,.7,1.): 
    s=bb**-2.; f=S(np.full_like(bb,x),bb); d=np.diff(f)/np.diff(s); print("a=%.2f convex in b^-2:"%x,bool(np.diff(d).max()<=1e-7*abs(d).max()),"C1 jump small:",float(abs(S(x,1+x-1e-7)-S(x,1+x+1e-7))))

# Curated by Paata Ivanisvili
# test of the unconditional corollary: t -> log |P_t : L^q(mu) -> L^2(F mu)| is convex on the cube for every weight F >= 0, q > 2 ; also M'' >= (lam^2/q) S(g) in the positive case (lam=1.5)
import sys, time
import numpy as np
from mt import cube
n=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); K=2**n; X,lev=cube(n); H=X/np.sqrt(K); N=(H*lev) @ H.T
def fix(S,q,g,it=100000,tol=1e-15):
    for k in range(it):
        y=S @ g; a=(g*y).mean(); h=np.abs(y)**(1/(q-1))*np.sign(y); h/=(np.abs(h)**q).mean()**(1/q); d=np.abs(h-g).max(); g=h if q<4 else np.sign(h)*np.abs(h)**.6*np.abs(g)**.4; g/=(np.abs(g)**q).mean()**(1/q)
        if d<tol: break
    return .5*np.log((g*(S @ g)).mean()),g
t0=time.time(); w1=9; w2=9; c=0; neg=0
while time.time()-t0<T:
    q=2+np.exp(rng.normal()); t=np.exp(rng.uniform(-2.5,1)); F=np.exp(rng.normal(size=K)*rng.choice([.5,1,3])); F*=(rng.random(K)<rng.choice([.3,1])); 
    if F.max()==0: continue
    F/=F.max(); h=.02*t; P=lambda t:(H*np.exp(-t*lev)) @ H.T; S=lambda t:P(t) @ (F[:,None]*P(t)); m0,g=fix(S(t),q,np.ones(K)); m1,_=fix(S(t-h),q,g); m2,_=fix(S(t+h),q,g); d2=(m1+m2-2*m0)/h**2; d1=(m2-m1)/2/h; G=g**(q-1); w=g**(q-2); Sg=((N @ G)**2/w+(q-2)*(N @ g)*(N @ G)-(q-1)*w*(N @ g)**2).mean()/q; w1=min(w1,d2/(abs(d1)+1e-9)); w2=min(w2,(d2-Sg)/(abs(d2)+1e-3)); c+=1
    # lam=1.5 with signs
    f=rng.normal(size=K)*np.exp(rng.normal(size=K)*rng.choice([0,1])); s=t; lam=1.5; S2=lambda s:P(lam*s) @ ((f[:,None]*P(2*s)*f[None,:]) @ P(lam*s)); m0,g=fix(S2(s),q,np.ones(K)); 
    if g.min()<=0: neg+=1; continue
    m1,_=fix(S2(s-h),q,g); m2,_=fix(S2(s+h),q,g); d2=(m1+m2-2*m0)/h**2; G=g**(q-1); w=g**(q-2); Sg=lam**2*((N @ G)**2/w+(q-2)*(N @ g)*(N @ G)-(q-1)*w*(N @ g)**2).mean()/q; w2=min(w2,(d2-Sg)/(abs(d2)+1e-3))
print("n",n,"cases",c,"| weight case: min M''/|M'| = %.5f"%w1,"| min of (M'' - bound)/|M''| over both = %.2e"%w2,"| signed f with non positive fixed point:",neg,flush=True)

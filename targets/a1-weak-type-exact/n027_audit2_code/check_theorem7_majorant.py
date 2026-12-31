# Curated by Paata Ivanisvili
# Hostile audit 2 of N027 (b), Theorem 7: random test of the explicit majorant T of U^loc in the proof of (8.7a), for random Q>1:
# (i) concavity on admissible segments (z and s move), (ii) T(z,s)/s nondecreasing, (iii) T(z,1)>=1_{y>=0}-|x|, and (8.7a),(8.7b),(8.7) consistency.
import numpy as np
rng=np.random.default_rng(5)
def make(Q):
    k=1-1/Q; ep=k/32
    S2=lambda b:np.where(b<=2,b/4-ep*b*b,0.5-4*ep+(0.25-4*ep)*(b-2)); St=lambda b:np.where(b<=2,S2(b),np.minimum(S2(b),1-1/np.maximum(b,1e-9)))
    def om(t,b):
        b0=2*t; tang=St(b0)-0.5+(0.25-2*ep*b0)*(b-b0); return np.where((t>=1)|(b<=b0),St(b)-0.5,np.minimum(0.5,tang))
    ts=np.concatenate([np.linspace(0,min(1,Q),400),np.linspace(min(1,Q),Q,60)])[:,None]
    def T(a,b,s):
        a,b,s=[np.atleast_1d(np.asarray(v,float)) for v in (a,b,s)]; lo=np.minimum(a,b); hi=np.maximum(a,b); W=np.where(lo<=0,ts-np.abs(a-b)/2,ts-hi/2+lo*om(ts,np.maximum(hi,1e-12)))
        return (W+(1-ts/Q)*s).min(axis=0)
    return T
for Q in (1.01,1.2,2.,7.,100.):
    T=make(Q); n=60000; sc=np.exp(rng.uniform(np.log(0.05),np.log(3*Q),n)); a=rng.uniform(-0.3,1,n)*sc; b=rng.uniform(-0.3,1,n)*sc; da=rng.normal(size=n)*sc*0.3; db=-np.sign(da)*np.abs(rng.normal(size=n))*sc*0.3*rng.choice([0,1,1],n)
    sw=rng.random(n)<0.3; da=np.where(sw,0,da); s1=rng.uniform(1,Q,n); s2=rng.uniform(1,Q,n); la=rng.uniform(0,1,n)
    m1=(T(a,b,(1-la)*s1+la*s2)-(1-la)*T(a-la*da,b-la*db,s1)-la*T(a+(1-la)*da,b+(1-la)*db,s2)).min()
    lo,hi=np.minimum(s1,s2),np.maximum(s1,s2); m2=(T(a,b,hi)/hi-T(a,b,lo)/lo).min(); m3=(T(a,b,np.ones(n))-((a+b<=0)*1.0-np.abs(a-b)/2)).min()
    x=rng.uniform(0,2,(n,2)); A,B=x.min(1),x.max(1); k=1-1/Q; m4=np.abs(T(A,B,np.full(n,Q))-(Q-(A+B)/2+A*B/4-k*A*B*B/32)).max()
    print("Q",Q,"min concavity defect %.2e, min of (ii) %.2e, min of (iii) %.2e, |T(.,Q)-(8.7a)| %.1e"%(m1,m2,m3,m4),"(grid in t: errors of order 1e-6 are expected)")

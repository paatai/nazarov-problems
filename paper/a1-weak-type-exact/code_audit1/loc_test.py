# Curated by Paata Ivanisvili
# Audit 1: random test of the supersolution T of Section 10.3 ((i)-(iii)), and of (10.4) <= lattice-free bounds.
import numpy as np
rng=np.random.default_rng(5)
def run(Q,n=4000,nt=4001):
    k=1-1/Q; e=k/32; t=np.linspace(0,Q,nt)
    t=np.unique(np.concatenate([t,np.linspace(0,1,nt)]))
    S2=lambda b: np.where(b<=2,b/4-e*b*b,.5-4*e+(.25-4*e)*(b-2)); S=lambda b: np.where(b<=2,S2(b),np.minimum(S2(b),1-1/np.maximum(b,1e-9)))
    dS=lambda b: .25-2*e*b                       # only used for b=2t<2
    def w(b):                                    # vector over t
        tan=np.minimum(.5,S(2*t)-.5+dS(2*t)*(b-2*t)); return np.where((t>=1)|(b<=2*t),S(b)-.5,tan)
    def T(a,b,s):
        x=abs(a-b)/2
        if min(a,b)<=0: return s-x
        a,b=min(a,b),max(a,b); return (t-b/2+a*w(b)+(1-t/Q)*s).min()
    o=lambda a,b: (1. if a+b<=0 else 0.)-abs(a-b)/2
    w1=w2=w3=1e9
    for _ in range(n):
        a,b=rng.uniform(-1,8,2) if rng.random()<.5 else rng.uniform(-.3,2.5,2); s=rng.uniform(1,Q)
        r=10**rng.uniform(-2,.7); da=r*rng.random(); db=-r*rng.random(); 
        if rng.random()<.3: da=0
        elif rng.random()<.3: db=0
        ds=rng.uniform(-1,1)*min(s-1,Q-s)
        w1=min(w1,(T(a,b,s)-(T(a+da,b+db,s+ds)+T(a-da,b-db,s-ds))/2))
        s2=rng.uniform(s,Q); w2=min(w2,T(a,b,s2)/s2-T(a,b,s)/s); w3=min(w3,T(a,b,1)-o(a,b))
    print('Q=%g: concavity %.2e, T/s monotone %.2e, obstacle %.2e (grid in t: errors up to about 1e-7)'%(Q,w1,w2,w3))
for Q in (1.05,1.5,2,5,40): run(Q)

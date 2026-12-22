# Curated by Paata Ivanisvili
# Controls for the new parts of version 4 (evidence only): (11.4), the exponents in Lemma 11.4(b), Remark 11.6(a).
import numpy as np
rng=np.random.default_rng(105)
def M(k,a,b,t):
    if k==0: return a**t*b**(1-t)
    if np.isinf(k): return np.maximum(a,b)
    x=k*np.log(a); y=k*np.log(b); m=np.maximum(x,y)
    return np.exp((m+np.log(t*np.exp(x-m)+(1-t)*np.exp(y-m)))/k)
worst=1e9; cnt=0
for n in (2,3,4,7,20):
    q=1/(n-1)
    for kap in list(-np.exp(rng.uniform(-6,6,25)))+[0.0]+list(rng.uniform(0,1/n,25))+[1/n]:
        al=np.inf if abs(1-n*kap)<1e-15 else kap/(1-n*kap)
        be=q if np.isinf(al) else (0.0 if al==0 else 1/(1/al+1/q))
        be2=kap/(1-kap)
        assert abs(be-be2)<1e-9*(1+abs(be2)),(n,kap,be,be2)
        assert al>-1/n and (al>=0 or -1<be<0)
        a,b,a1,b1=np.exp(rng.normal(size=(4,4000))*rng.choice([.1,1,4])); t=rng.uniform(1e-3,1-1e-3,4000)
        r=M(al,a,b,t)*M(q,a1,b1,t)/M(be,a*a1,b*b1,t); worst=min(worst,r.min()); cnt+=r.size
print("(11.4): cases",cnt,"min of left/right =",worst)
# Remark 11.6(a): initial pieces and equality
bad=0
for _ in range(20000):
    s,d=rng.uniform(0.01,.99,2); x=rng.uniform(0,s); y=rng.uniform(x,x/s); R=1-d+d*s
    if min(y,R)-x<(1-d)*(y-x)-1e-12: bad+=1
print("Remark 11.6(a): violations",bad)

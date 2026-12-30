# Curated by Paata Ivanisvili
# test of (J): log|p(xi)|/m >= max_[0,1] log|p|/m - mean log(1/|xi-t_k|), circle means; frequencies exact rationals
import sys,random,math
import numpy as np
sys.path.insert(0,'.')
import sp2
from sp2 import *
from flint import fmpq
def testJ(L,tz,rho=0.02,Ng=60):
    m=len(tz); g=(np.arange(Ng)+.5)/Ng
    c=coef(L,tz); C=circ(rho)
    u=logp(L,c,[complex(x)+z for x in g for z in C]).reshape(Ng,NC).mean(axis=1)/m
    Ut=np.array([np.mean(np.log(np.maximum(np.abs(x-tz),rho))) for x in g])
    d=u-max(u)-Ut
    return d.min(),g[np.argmin(d)],g[np.argmax(u)]
if __name__=="__main__":
    seed=int(sys.argv[1]); random.seed(seed); Mset=eval(sys.argv[3]); ctx.prec=2200
    for it in range(int(sys.argv[2])):
        M=random.choice(Mset); N=random.choice([2,3,4,5,6,8]); 
        mult=[max(1,int(M*random.choice([1,1,1,.5,.7,1.5,2]))) for _ in range(N)]; n=sum(mult)
        if n>44: continue
        s=random.choice([.5,1,2,3,4,6,9,14]); ty=random.choice(["prog","rand"])
        if ty=="prog": pos=[i/(N-1) for i in range(N)]
        else: pos=sorted(random.random() for _ in range(N))
        L=[(n*s*(p-pos[0])/(pos[-1]-pos[0])-n*s/2,mu) for p,mu in zip(pos,mult)]
        r=random.choice([1,2,3]); cs=[random.random() for _ in range(r)]; wd=random.choice([.01,.05,.15,.4])
        tz=np.array(sorted(min(max(random.choice(cs)+wd*(random.random()-.5),0.0),1.0) for _ in range(n-1)))+1e-6*np.arange(n-1)
        dm,xi,xs=testJ(L,tz); dist=np.min(np.abs(xi-tz))
        print("%.4f %-4s n=%d mult=%s pos=%s s=%.1f xi=%.3f (dist %.3f) x*=%.3f centers %s wd %.2f"%(dm,ty,n,mult,[round(p,2) for p in pos],s,xi,dist,xs,[round(c,2) for c in cs],wd),flush=True)

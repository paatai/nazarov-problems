# Curated by Paata Ivanisvili
# Own version of the "Taylor" bounds of Section 8: a, beta smooth near s = 1; Taylor matrices of beta and of K_u (degree < m in each variable) positive semidefinite for all u in (0,4)
import warnings; warnings.filterwarnings("ignore")
import numpy as np, mp89, time, sys
from mp89 import orb, sh, add, solve, mineig
def run(m,us,rounds=4,prec=400,eps=1e-16):
    D=range(m); V=mp89.Vars(list(D)); q=lambda p,r:(p[0],p[1],r[1],r[0])
    # coefficient of the monomial with exponents e=(i,j,k,l) in: a, beta, beta', beta*S, beta*dd'
    def low(e,pos): 
        f=list(e); f[pos]-=1; return tuple(f) if f[pos]>=0 else None
    def coef(p,r,u):
        e=q(p,r); d={}; c0=0.0
        if sum(e)==0: c0+=1.0; d[0]=-1.0                 # S/4-c at order 0  (S=4+sum x)
        if sum(e)==1: c0+=.25
        add(d,V.anti('a',e),1.0); add(d,V.beta(sh(e)),u); add(d,V.beta(e),.5*u-2.0)
        for pos in range(4):
            f=low(e,pos)
            if f: add(d,V.beta(f),-.5)
        for (i,si) in ((0,1),(1,-1)):
            for (j,sj) in ((3,1),(2,-1)):
                f=low(e,i); f=low(f,j) if f else None
                if f: add(d,V.beta(f),si*sj*.5/u)
        return c0,d
    P=[(i,j) for i in D for j in D]
    bl=mp89.blocks(P,lambda p,r:(0.0,V.beta(q(p,r)))); us=list(us)
    # u -> 0 for the lowest order: a - beta S/2 on (s,s) is contained in the limit; include u*K_u for small u by scaling the block
    def B(u): 
        w=min(1.0,u)**.5; return [[[ (c0*w*w,{k:v*w*w for k,v in d.items()}) for c0,d in row] for row in M] for M in mp89.blocks(P,lambda p,r:coef(p,r,u))]
    for u in us: bl+=B(u)
    for r in range(rounds):
        y,info=solve(V.m,bl,prec=prec,eps=eps); bad=[]
        for u in list(np.geomspace(1e-6,1,60))+list(np.linspace(1,4,40)):
            e=min(np.linalg.eigvalsh((lambda X:(X+X.T)/2)(np.array([[c0+sum(v*y[k] for k,v in d.items()) for c0,d in row] for row in M])))[0] for M in B(u))
            if e<-1e-8: bad.append((e,u))
        print("  m",m,"round",r,"c",y[0],"max|y| %.1e"%abs(y).max(),"worst",min(bad)[0] if bad else 0,info.get('phasevalue'),flush=True)
        if not bad: break
        bad.sort(); used=[]
        for e,u in bad:
            if all(abs(np.log(u/w))>.15 for w in used): used.append(u); bl+=B(u)
            if len(used)>=8: break
    return y[0],V,y
if __name__=="__main__":
    for m in (1,2,3):
        t=time.time(); c,_,_=run(m,list(np.geomspace(1e-5,1,14))+[1.3,1.7,2.2,2.8,3.4,4.0]); print("m =",m,"Taylor bound c <=",c,round(time.time()-t,1),"s",flush=True)

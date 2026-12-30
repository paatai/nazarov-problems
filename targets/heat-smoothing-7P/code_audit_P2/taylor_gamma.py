# Curated by Paata Ivanisvili
# Local bounds near s = 1 (jets of degree < m in each variable, u in (0,4)) for the stronger form with gamma
import warnings; warnings.filterwarnings("ignore")
import numpy as np, mp89, time, sys
from mp89 import orb, sh, add, solve, mineig, blocks
def run(m,k,rounds=4,**kw):
    D=range(m); V=mp89.Vars(list(D),gamma=True); q=lambda p,r:(p[0],p[1],r[1],r[0])
    def low(e,pos):
        f=list(e); f[pos]-=1; return tuple(f) if f[pos]>=0 else None
    def mulS(e,var,f,d):              # coefficient of e in f*(S)*fun, S=4+sum x
        add(d,var(e),4*f)
        for pos in range(4):
            g=low(e,pos)
            if g: add(d,var(g),f)
    def muld(e,var,f,d):              # f*dd'*fun, dd'=(x1-x2)(x4-x3)/4
        for (i,si) in ((0,1),(1,-1)):
            for (j,sj) in ((3,1),(2,-1)):
                g=low(e,i); g=low(g,j) if g else None
                if g: add(d,var(g),f*si*sj/4)
    be=V.beta; ga=lambda e:V.anti('g',e)
    def K(u):
        def fun(p,r):
            e=q(p,r); d={}; c0=(1.0 if sum(e)==0 else 0)+(.25 if sum(e)==1 else 0); 
            if sum(e)==0: d[0]=-1.0
            add(d,V.anti('a',e),1.0); add(d,be(sh(e)),u); add(d,be(e),.5*u); mulS(e,be,-.5,d); muld(e,be,2/u,d); mulS(e,ga,.5*u,d); add(d,ga(e),-.5*u*u); muld(e,ga,-2.0,d); return c0,d
        return fun
    def B1(u):
        def fun(p,r): e=q(p,r); d={}; add(d,be(e),1.0); add(d,ga(e),-u); return 0.0,d
        return fun
    P=[(i,j) for i in D for j in D]; sc=lambda M,w:[[(c0*w,{k_:v*w for k_,v in d.items()}) for c0,d in row] for row in M]
    bK=lambda u:[sc(M,min(1.0,u)) for M in blocks(P,K(u))]
    bl=blocks(P,B1(0.0))+blocks(P,B1(4.0))
    for u in list(np.geomspace(1e-4,1,k))+[1.3,1.7,2.2,2.8,3.4,4.0]: bl+=bK(u)
    for r in range(rounds):
        y,info=solve(V.m,bl,**kw); bad=[]
        for u in list(np.geomspace(1e-5,1,40))+list(np.linspace(1,4,30)):
            e=mineig(bK(u),y)
            if e<-1e-7: bad.append((e,u))
        print("  m",m,"round",r,"c",round(y[0],6),"max|y| %.0e"%abs(y).max(),"worst %.0e"%(min(bad)[0] if bad else 0),info.get('phasevalue'),flush=True)
        if not bad: break
        bad.sort(); used=[]
        for e,u in bad:
            if all(abs(np.log(u/w))>.12 for w in used): used.append(u); bl+=bK(u)
            if len(used)>=8: break
for m,k in ((2,14),(3,14),(4,13),(5,11)): t=time.time(); run(m,k,rounds=3,prec=300,eps=1e-11); print("   time",round(time.time()-t),flush=True)

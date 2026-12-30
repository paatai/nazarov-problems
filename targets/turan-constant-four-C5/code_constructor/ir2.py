# Curated by Paata Ivanisvili
# (IR-alpha): min_{k,lambda} cost + alpha D_E(q;b)/m - (1+alpha) log(4L/|E|)  for fixed (E,b), no criticality; alpha = 0, 1, 2.  Also D/m - V.
import numpy as np, sys, time
from rkl import *
from fam import lists
from crit import zerosE
def irvals(lam,T,E,b,N=30):
    X,W,cap=eq(E,N); m=len(T); L=E[-1][1]-b; leb=sum(q-p for p,q in E); V=np.log(4*L/leb); Y=np.concatenate([X,[b]]); c=[]; best=9
    for top in (True,False):
        h,lq,lab=hk(lam,T,Y,top,full=True); lh=np.log(np.abs(h)); cost=W @ lh[:-1]-np.log(cap)-lh[-1]+np.log(np.abs(b-T)); c.append(cost)
    P=np.log(np.abs(Y[:,None]-T[None,:])).sum(1); J=lab-P; D=(J[-1]-W @ J[:-1]+P[-1])/m-np.log(cap)
    return min(x.min() for x in c), D, V, c
if __name__=="__main__":
    rng=np.random.default_rng(7); setprec(int(sys.argv[3])); quick=len(sys.argv)>4
    Es=[[(0,1)],[(0,.5)],[(0,.2)],[(0,.1),(.9,1)],[(0,.25),(.75,1)],[(0,.05),(.5,.55),(.95,1)],[(0,.3),(.35,.7),(.8,1)]]
    if quick: Es=[Es[0],Es[1],Es[4],Es[6]]
    for m in eval(sys.argv[1]):
        for s in eval(sys.argv[2]):
            Ws={a:(-9,) for a in (0,1,2)}; Wd=(-9,); cnt=0; t0=time.time()
            for ie,E in enumerate(Es):
                for g in ((0.,.2,1.) if not quick else (0.,.3)):
                    b=-g-1e-6; L=E[-1][1]-b
                    for nl,lam in lists(m,s*m/L,rng):
                        for nz,T in zerosE(m,E,rng):
                            try: c,D,V,_=irvals(lam,T,E,b)
                            except Exception as ex: continue
                            cnt+=1; tag=(nl,nz,"E%d"%ie,"b=%.1f"%b)
                            for a in (0,1,2):
                                v=c+a*D-(1+a)*V
                                if v>Ws[a][0]: Ws[a]=(v,)+tag
                            if D-V>Wd[0]: Wd=(D-V,)+tag
            print("m=%d SL/m=%.2f (%d cases): "%(m,s,cnt)+" | ".join("alpha=%d: %.4f %s"%(a,Ws[a][0],"/".join(Ws[a][1:])) for a in (0,1,2))+" | D/m-V: %.4f %s [%.0fs]"%(Wd[0],"/".join(Wd[1:]),time.time()-t0),flush=True)

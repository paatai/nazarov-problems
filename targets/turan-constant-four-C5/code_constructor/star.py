# Curated by Paata Ivanisvili
# check of the identity  tau d/dtau log|q_T(x)/q_T(0)| (T, x fixed, list tau*Lambda) = Re sum_k [h_k(x)-h_k(0)], h_k = (.-t_k)R_k,
# and of (STAR): log|I(0,T)| - int log|I(x,T)|dw_F <= sum_k log(L/t_k), I(y,T) = q_T(y)/prod(y-t_k), T in F^m, max F = L = 1
import numpy as np, sys
from rkl import *
rng=np.random.default_rng(int(sys.argv[1])); setprec(1200)
def lq(lam,T,X):
    # normalised q_T: q = det of nodes (x,T) divided by the Vandermonde of T times I(T..): the normalisation does not matter for quotients at two points
    h,l,a=hk(lam,T,X,True,True); return a,h
worst=0
for r in range(6):
    m=int(rng.integers(2,8)); lam=np.sort(rng.random(m+1))*rng.choice([.5,1.,2.])*m; T=np.sort(rng.random(m)); x=rng.random(); X=[x,1e-9]; d=1e-6
    a1,_=lq(lam*(1+d),T,X); a0,_=lq(lam*(1-d),T,X); _,h=lq(lam,T,X)
    worst=max(worst,abs(((a1[0]-a1[1])-(a0[0]-a0[1]))/(2*d)-(h[0].sum()-h[1].sum()).real))
print("identity: largest error %.1e"%worst)
from fam import lists
from crit import zerosE
Es=[[(0,1)],[(.3,1)],[(.7,1)],[(0,.1),(.9,1)],[(0,.3),(.35,.7),(.8,1)],[(.2,.3),(.9,1)],[(.05,.1),(.95,1)]]
m=int(sys.argv[2]); setprec(int(sys.argv[3]))
for s in eval(sys.argv[4]):
    W=(-99,)
    for ie,E in enumerate(Es):
        X,w,cap=eq(E,19)
        for nl,lam in lists(m,s*m,rng):
            for nz,T in zerosE(m,E,rng):
                try: a,_=lq(lam,T,np.concatenate([X,[-1e-7]]))
                except Exception: continue
                P=np.log(np.abs(np.concatenate([X,[-1e-7]])[:,None]-T[None,:])).sum(1); U=a-P
                v=(U[-1]-w @ U[:-1]-np.log(1/np.abs(T)).sum())/m
                if v>W[0]: W=(v,nl,nz,"E%d"%ie)
    print("m=%d s=%.1f: max of (LHS-RHS)/m of (STAR) %.4f %s"%(m,s,W[0],W[1:]),flush=True)

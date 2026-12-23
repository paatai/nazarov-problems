# Section 7.3: exact test of the counterexample in dimension n=1 (and n=2 via product-free computation of the bounds), fractions for w(Q)
# u=v=w; S = X_0..X_N; c_k children (chosen: first c_k, last c_k, equally spaced, random); sup over ALL intervals is attained up to const. on a finite set:
# for fixed w the function (a,b)->t^p psi(w_I) ; we test all intervals with end points at end points of level-N intervals / of dyadic grid / half-steps, and lengths < beta^-N and > 1
import math, random, sys, itertools
from fractions import Fraction as Fr
def build(gamma,beta,N,rule,rng):
    n=1; X=lambda k: beta**((n-gamma)*k)
    P=[1]; c=[None]
    for k in range(1,N+1):
        ck=math.ceil(X(k)/P[-1]-1e-12); c.append(ck); P.append(ck*P[-1])
    B=beta
    cells=[0]                                  # left end points in units beta^-k
    levels=[[0]]
    for k in range(1,N+1):
        new=[]
        for a in cells:
            if rule=='first': ch=range(c[k])
            elif rule=='last': ch=range(B-c[k],B)
            elif rule=='spread': ch=[(i*B)//c[k] for i in range(c[k])]
            else: ch=sorted(rng.sample(range(B),c[k]))
            new+= [a*B+i for i in ch]
        cells=new; levels.append(cells)
    return P,c,X,levels
def check(gamma,beta,N,rule,p,delta,rng):
    P,c,X,lev=build(gamma,beta,N,rule,rng); B=beta; pp=p/(p-1)
    ok=all(X(k)<=P[k]*(1+1e-12) and P[k]<=2*X(k)*(1+1e-12) for k in range(N+1)) and all(4*c[k]<=B for k in range(1,N+1))
    sing=min(X(k)/P[k] for k in range(N+1))
    psi=lambda t:(1+abs(math.log2(t)))**(1+delta)
    cells=lev[N]; L=float(B)**(-N); M=len(cells); pos=[a*L for a in cells]
    best=[0,0]; worst_t=0
    # intervals spanned by cells i..j  (closed hull) and slightly larger/smaller ones
    if M>1500: idx=sorted(rng.sample(range(M),1500))
    else: idx=range(M)
    for i in idx:
        for j in range(i,M):
            ell=pos[j]-pos[i]+L; w=(j-i+1)/M
            for s in (1,):
                t=ell**(gamma-1)*w; a=t**p*psi(w/ell); b=t**pp*psi(w/ell); best[0]=max(best[0],a); best[1]=max(best[1],b); worst_t=max(worst_t,t)
    for e in range(1,400):                     # short intervals inside one cell, long intervals containing [0,1)
        ell=L*2.0**(-e/4); w=ell/L/M; t=ell**(gamma-1)*w; best[0]=max(best[0],t**p*psi(w/ell)); best[1]=max(best[1],t**pp*psi(w/ell))
        ell=2.0**(e/4); t=ell**(gamma-1); best[0]=max(best[0],t**p*psi(1/ell)); best[1]=max(best[1],t**pp*psi(1/ell))
    S=sum(X(k)/P[k] for k in range(N+1))
    return ok,sing,S,best[0]**(1/p)+best[1]**(1/pp),worst_t,P[-1]
rng=random.Random(5)
for gamma,beta in ((.5,64),(.75,16),(.9,1024) if False else (.8,32),(.4,256)):
    if not(beta**gamma>=8-1e-9 and beta**(1-gamma)>=2-1e-9): print("skip",gamma,beta); continue
    for p in (1.5,2.,3.):
        d=.5*(min(p,p/(p-1))-1)
        for rule in ('first','spread','random'):
            row=[]
            for N in range(1,12):
                if beta**((1-gamma)*N)*2>6000: break
                ok,sing,S,rhs,wt,PN=check(gamma,beta,N,rule,p,d,rng); row.append("N=%d %s lhs %.1f rhs %.2f t<=%.2f rhs/N^e %.2f"%(N,ok,S,rhs,wt,rhs/N**((1+d)/min(p,p/(p-1)))))
            print("gamma=%.2f beta=%d p=%.1f delta=%.2f %s: "%(gamma,beta,p,d,rule),"; ".join(row),flush=True)

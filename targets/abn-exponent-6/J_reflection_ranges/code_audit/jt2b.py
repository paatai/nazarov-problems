# Curated by Paata Ivanisvili : local search for the worst case of Theorem J* (interval T'): maximise (A_x - bound) over covered x different from x_1 and near it, all parameters free.
import numpy as np,sys,time
import jt2; from jt2 import *
import os
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2])
def build(p,cor5):
    k1,s0,A,A1,NR,NL,FR,FL=p
    a=U+2*k1+1; a1=U-2*k1-1
    if not(0<=k1<half and 0<=s0<=2*(2*k1+1) and 0<A<=a and 0<A1<=a1 and A+A1<=2*a1+s0): return None
    if cor5 and A<s0: return None
    for side,N_,F_,lim in ((1,NR,FR,A),(0,NL,FL,A1)):
        iv=sorted([(x[0],x[1]) for x in N_]+[(x[0],x[1]) for x in F_])
        if any(q<=p_ or p_<1 or q>4*U for p_,q in iv) or any(iv[i][1]>=iv[i+1][0] for i in range(len(iv)-1)): return None
        if any(2*q>lim for _,q in N_): return None
        if side and any(2*p_<s0 for p_,q in N_): return None
        if side and not cor5 and any(2*x[0]<s0 for x in F_): return None
    F2=[(2*p_,2*q,w) for p_,q,w in FR]; L2=[(2*p_,2*q,w) for p_,q,w in FL]
    b=lambda F,s,e:max([w for p_,q,w in F if p_<=e and q>=s],default=0.); B=lambda F,s:max([w for p_,q,w in F if q>=s],default=0.)
    r=lambda s:max(b(F2,s,s),b(L2,s+A1,max(s,s0)+2*U),B(F2,s+A+A1),B(L2,s+A+2*A1)); lam=lambda u:max(b(L2,u,u),b(F2,u+A,u+2*U+s0),B(L2,u+A+A1),B(F2,u+2*A+A1))
    l=np.zeros(n); T0=Kc.copy()
    for i,k in enumerate(idx):
        if k>=half: l[i]=r(2*(k-half)+1)
        elif k<-half: l[i]=lam(2*(-half-k)-1)
    if cor5:
        vals=[(s,r(s)) for s in range(1,s0)]
        for i,k in enumerate(idx):
            s=2*(k-half)+1
            if k>=half and s<s0: l[i]=max(v for t,v in vals if t>=s)
    for p_,q in NR: T0|=(idx>=half+p_)&(idx<half+q)
    for p_,q in NL: T0|=(idx<-half-p_)&(idx>=-half-q)
    x2=2*idx+1; X1=2*k1+1
    cov=Kc&((x2>=np.maximum(X1,A-X1))|(x2<=-X1-A1))
    return T0,l,cov
def score(p,cor5):
    d=build(p,cor5)
    if d is None: return -9.
    T0,l,cov=d; i1=p[0]+M; hh,V=value(T0,l); nk=(cov|~T0|(T0&~Kc)); nk[i1]=False
    return ((hh[nk]-V[i1])/(V[i1])).max()                                 # relative difference
def rnd(cor5):
    while 1:
        d=draw(cor5)
        if d is None: continue
        k1,A,A1,s0,NR,NL,FR,FL,_,_,_=d; return (k1,s0,A,A1,NR,NL,[(p//2,q//2,w) for p,q,w in FR],[(p//2,q//2,w) for p,q,w in FL])
def move(p):
    k1,s0,A,A1,NR,NL,FR,FL=p; NR,NL,FR,FL=[list(x) for x in (NR,NL,FR,FL)]; c=rng.integers(0,8); j=lambda s=3:int(rng.integers(-s,s+1))
    if c==0: k1+=j(2)
    elif c==1: s0+=j(3)
    elif c==2: A+=j(4)
    elif c==3: A1+=j(4)
    elif c==4:
        L=[NR,NL,FR,FL][rng.integers(0,4)]
        if L: i=rng.integers(0,len(L)); x=list(L[i]); x[rng.integers(0,2)]+=j(3); L[i]=tuple(x)
    elif c==5:
        L=[FR,FL][rng.integers(0,2)]
        if L: i=rng.integers(0,len(L)); x=list(L[i]); x[2]=max(0.,x[2]*np.exp(rng.normal()*.5)); L[i]=tuple(x)
    elif c==6:
        L=[FR,FL][rng.integers(0,2)]; q=int(rng.integers(1,3*U)); L.append((q,q+int(rng.integers(1,8)),float(rng.random()*3)))
    else:
        L=[NR,NL,FR,FL][rng.integers(0,4)]
        if L: L.pop(rng.integers(0,len(L)))
    return (k1,s0,A,A1,NR,NL,FR,FL)
for cor5 in (False,True):
    t0=time.time(); best=-9; bp=None; nr=ev=0
    while time.time()-t0<T/2:
        p=rnd(cor5); s=score(p,cor5); nr+=1; ft=0
        while ft<150 and time.time()-t0<T/2:
            q=move(p) if rng.random()<.7 else move(move(p)); sq=score(q,cor5); ev+=1
            if sq>=s: ft=0 if sq>s+1e-6 else ft+1; p,s=q,sq
            else: ft+=1
        if s>best: best=s; bp=p
    print('Corollary 5' if cor5 else 'Theorem J*','starts',nr,'evaluations',ev,'largest relative difference (A_x-bound)/bound: %.4f'%best,bp,flush=True)

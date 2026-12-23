# Curated by Paata Ivanisvili
# Tests of the identities of constructor_A_part4.md (N121): Lemma 3 (facet integrals against the sum over the ridges), Lemma 5 (identity and signs), for random polytopes in the unit ball, d=2..6.
import numpy as np, itertools
from math import factorial
from scipy.spatial import ConvexHull
rng=np.random.default_rng(4)
def contact(d):
    k=rng.integers(2,d+2)
    while True:
        P=rng.normal(size=(k,d)); P/=np.linalg.norm(P,axis=1)[:,None]; l=rng.dirichlet(np.ones(k-1)) if k>2 else np.ones(1); q=-(l@P[:-1]); r=np.linalg.norm(q)
        if r>1e-3: P[-1]=q/r; l=np.r_[l,r]; return P,l/l.sum()
def quadr(V):   # integral over the simplex conv(V) of polynomials of degree <=3 : vertices, midpoints ... use exact formulas for degree 1 and 2 factors
    return V.mean(0)
def intprod(V,vol,f,g):  # exact integral of f*g, f,g affine, over a simplex of dimension m
    m=len(V)-1; F=np.array([f(x) for x in V]); G=np.array([g(x) for x in V]); return vol/((m+1)*(m+2))*(F.sum()*G.sum()+(F*G).sum())
worst=dict(l3=0,l5=0); mins=dict(A=9,G=9,W=9,k=9)
for t in range(400):
    d=rng.integers(2,7); P,l=contact(d); n=rng.integers(0,12); C=rng.normal(size=(n,d)); C/=np.maximum(np.linalg.norm(C,axis=1),1e-9)[:,None]; C*=rng.uniform(.3,1,size=(n,1)); X=np.vstack([P,C]) 
    if len(X)<d+1: continue
    try: H=ConvexHull(X)
    except Exception: continue
    if H.volume<1e-6: continue
    u=rng.normal(size=d); u/=np.linalg.norm(u); N=(l[:,None]*P).T@P; b=(X@u).max(); a=-(X@u).min(); phi=lambda x:b-x@u; vol=H.volume; Nuu=u@N@u
    A=W=R=S=0; ridge={}
    for s,e in zip(H.simplices,H.equations):
        nu=e[:-1]; V=X[s]; M=V[1:]-V[0]; ar=np.sqrt(max(np.linalg.det(M@M.T),0))/factorial(d-1) if d>1 else 1; al=nu@u; m=V.mean(0); k=lambda x:(x-N@x)@nu; k0=k(m); ph=phi(m); S+=ar
        A+=ar*(ph*(d-2+nu@N@nu)-(m-N@m)@u+al*k0); G=(1+al)*(d-1+Nuu)-(u+nu)@N@(u+nu); R+=ar*((2*d-3)*a-(N@m)@u+k0*(1-al)+ph*G); W+=ar*((2*d-3)*(a+b)-2*(d-1)*m@u); mins['k']=min(mins['k'],min(k(x) for x in V))
        if d>=3: mins['G']=min(mins['G'],G-(1+al)*(d-3+Nuu))
        for i in range(d): ridge.setdefault(tuple(sorted(np.delete(s,i))),[]).append(nu)
    RS=0
    for g,ns in ridge.items():
        n1,n2=ns; c=np.clip(n1@n2,-1,1); th=np.arccos(c); V=X[list(g)]; M=V[1:]-V[0]; ar=(np.sqrt(max(np.linalg.det(M@M.T),0))/factorial(d-2)) if d>2 else 1.
        if th<1e-9: continue
        RS+=np.tan(th/2)*(intprod(V,ar,phi,lambda x:(x-N@x)@(n1+n2)) if d>2 else phi(V[0])*((V[0]-N@V[0])@(n1+n2)))
    worst['l3']=max(worst['l3'],abs(A-RS)/S); worst['l5']=max(worst['l5'],abs(W-(A+R-Nuu*vol))/S); mins['A']=min(mins['A'],A/S); mins['W']=min(mins['W'],W/S/(a+b)); assert vol<=S/d+1e-12 and Nuu<=a*b+1e-12 and max((N@x)@u for x in X)<=a+1e-12
print('largest error of the ridge formula %.1e, of the identity of Lemma 5 %.1e; smallest A/|dK| %.2e (>=0), smallest Gamma-(1+alpha)(d-3+N_uu) %.1e (>=0), smallest W/(|dK| w) %.3f (>0), smallest kappa %.1e (>=0)'%(worst['l3'],worst['l5'],mins['A'],mins['G'],mins['W'],mins['k']))

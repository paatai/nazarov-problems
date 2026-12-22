"""Inputs of Theorem 8: Lemmas 6.1, 6.2 of [NL5] and Lemma 3.2 of [NL7], for random unit vectors k_p (rows of V) with strong and weak correlations.
Printed (each number must be <= 1): |G|_op/sqrt3, |G|_HS^2/(3k), max_x E(Gf)(x)^2/(6 sum K(q,x)^2), max b_p(x)^2/(12 sum_{q!=p}K(q,x)^2+omega_p),
sum omega_p/(36 E), log(1+chi^2)/(5 tau^2 |G|_HS^2) with tau |G|_op = 1/8."""
import numpy as np
rng=np.random.default_rng(5); W=np.zeros(6)
for trial in range(400):
    k=rng.integers(2,40); d=rng.integers(2,200); V=rng.normal(size=(k,d))+rng.choice([0,.3,1,3])*rng.normal(size=d)*rng.choice([-1,1],size=(k,1)); V/=np.linalg.norm(V,axis=1)[:,None]
    D=np.diag(rng.choice([-1.,1.],size=k)); G0=V@V.T; l,Q=np.linalg.eigh(G0); s=(l>=.5)&(l<=1.5); P=Q[:,s]@Q[:,s].T; I=Q[:,s]@np.diag(1/l[s])@Q[:,s].T
    G=V.T@I@P@D@P@V; E=((G0-np.eye(k))**2).sum(); hs=(G**2).sum(); op=np.linalg.norm(G,2)
    X=rng.normal(size=(300,d)); X[:150]=V[rng.integers(0,k,150)]+rng.normal(size=(150,d))*rng.choice([.01,.05,.2],size=(150,1)); X/=np.linalg.norm(X,axis=1)[:,None]; K=X@V.T
    r2=(((X@G)**2).sum(1)/(6*(K**2).sum(1))).max()
    w=P@D@I-D; om=2*np.einsum('ip,ij,jp->p',w,G0,w); r3=0
    for p in range(k):
        Ep=X@G-np.outer(K[:,p]*D[p,p],V[p]); r3=max(r3,((Ep**2).sum(1)/(12*((K**2).sum(1)-K[:,p]**2)+om[p]+1e-14)).max())
    r5=0
    if op>1e-9:
        t=1/(8*op); S=t*(G+G.T)+t*t*G@G.T; e=np.linalg.eigvalsh(S); r5=-.5*np.log(1-e**2).sum()/(5*t*t*hs)
    W=np.maximum(W,[op/3**.5,hs/(3*k),r2,r3,om.sum()/(36*E),r5])
print("maxima of the six ratios over 400 configurations:",np.round(W,3))

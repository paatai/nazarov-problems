# Curated by Paata Ivanisvili
"""Numerical tests of Theorem 1 (no part of the proof): random simplices and cones over simplices in R^d, d=5,6.
(a) Lemma 1.1: h(G)<=n h(-G)+d<b,G>+d|G|Q with exact b, Q; (b) the inequality (1.4) and the theorem, by Monte Carlo over G."""
import numpy as np
from math import factorial,sqrt,pi
from scipy.special import gamma
rng=np.random.default_rng(11)
def data(P):
    d=P.shape[1]; vol=abs(np.linalg.det(P[1:]-P[0]))/factorial(d); S=0; m=np.zeros(d)
    for i in range(d+1):
        F=np.delete(P,i,0); E=F[1:]-F[0]; a=sqrt(max(np.linalg.det(E @ E.T),0))/factorial(d-1); S+=a; m+=a*F.mean(0)
    return m/S,vol/S,S
for d in (5,6):
    n=d-1; gd=gamma(d/2)/(sqrt(pi)*gamma((d+1)/2)); lam=(d-2)/(2*d*gd); w1=-9; r=0
    G=rng.normal(size=(200000,d)); G=np.vstack([G,-G])
    for tr in range(300):
        P=rng.normal(size=(d+1,d))
        if tr%2: P=P*10**rng.uniform(-2,0,size=d); 
        if tr%3==0: P[1:]=P[0]+rng.normal(size=d)*rng.choice([1,3])+P[1:]*10**rng.uniform(-2,0)
        b,Q,S=data(P); H=(G @ P.T).max(1); k=len(G)//2; hm=np.concatenate([H[k:],H[:k]])
        w1=max(w1,((H-n*hm-d*G @ b-d*np.linalg.norm(G,axis=1)*Q)/np.linalg.norm(G,axis=1)).max())
        s=(H[:,None]*G).mean(0); EG=sqrt(2)*gamma((d+1)/2)/gamma(d/2); w=2*H.mean()/EG
        r=max(r,np.linalg.norm(s-b)/(lam*w))
    print('d',d,'max of lhs-rhs in Lemma 1.1:',round(w1,6),' max |s-b|/(lambda_d w):',round(r,4),'(Monte Carlo error about 0.005)')

# Curated by Paata Ivanisvili
"""Numerical test of Theorem 2 (d=4; no part of the proof): |s-b|/(lambda_4 w) for random simplices, many of them close to thin cones.
Two-stage Monte Carlo (antithetic): the largest quotients of stage 1 are recomputed with 4*10^6 vectors."""
import numpy as np
from math import factorial,sqrt,pi
from scipy.special import gamma
from thm1_tests_fn import data
rng=np.random.default_rng(12); d=4; gd=gamma(d/2)/(sqrt(pi)*gamma((d+1)/2)); lam=(d-2)/(2*d*gd); EG=sqrt(2)*gamma((d+1)/2)/gamma(d/2)
def quo(P,G):
    b,Q,S=data(P); s=0; w=0; n=0
    for g in G:
        H=(g @ P.T).max(1); Hm=(-g @ P.T).max(1); s=s+((H-Hm)[:,None]*g).sum(0)/2; w+=(H+Hm).sum()/2; n+=len(g)
    s=s/n; w=2*w/n/EG; return np.linalg.norm(s-b)/(lam*w)
G=[rng.normal(size=(40000,d))]; res=[]
for tr in range(400):
    P=rng.normal(size=(d+1,d))
    if tr%2: P=P*10**rng.uniform(-2,0,size=d)
    if tr%3==0: P[1:]=P[0]+rng.normal(size=d)*rng.choice([1,3])+P[1:]*10**rng.uniform(-2,0)
    res.append((quo(P,G),P))
res.sort(key=lambda x:-x[0]); print('stage 1, largest:',[round(r[0],4) for r in res[:5]])
G2=[rng.normal(size=(500000,d)) for _ in range(8)]; print('stage 2 (error about 0.001):',[round(quo(r[1],G2),4) for r in res[:5]])

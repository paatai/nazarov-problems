# Curated by Paata Ivanisvili
# own test of Lemma 3 (N049, reconstruction C): exact recursion for the type II second-later phases and the coefficients of the type I induction
import numpy as np
def typeI(p,theta,nu,C0=6.0,M0=24.0):
    pi=2.0**-nu; tau=pi**theta; s=p; K=2**(s+1)*C0*pi**(1-s)
    br=2**(s-1)*pi**(1-s)*tau**s+2**(s-1)*pi+2**s*pi*K+4*pi**2*(1+2**s*K)
    cv=2*C0+M0*C0*br; cw=2*C0*tau**s+M0*K/4+M0*C0*tau**s*(2**(s-1)*pi+2**s*pi*K+4*pi**2*(1+2**s*K))
    return cv<=M0, cw<=M0*K, cv, cw/(M0*K)
def typeII(q,theta,nu):
    pi=2.0**-nu; tau=pi**theta
    x,w=np.polynomial.hermite_e.hermegauss(80); w=w/w.sum()
    return 2*pi*np.sum(w*np.abs(1+2*x/tau)**q)
for (p,q,theta) in ((1.1,2.2,.25),(1.2,2.5,.3),(1.3,3.0,.28)):
    assert 1-1/p<theta<1/q
    for nu in (40,80,200,400): print(p,q,theta,nu,typeI(p,theta,nu),'ratio II',typeII(q,theta,nu))

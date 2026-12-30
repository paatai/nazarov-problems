# Curated by Paata Ivanisvili
# independent sampling: (FI) with exact n (elliptic quadrature) and exact H_N, the D of the certificate, random (q,tau,d); and the bounds used in it
import numpy as np
from fin import heights,HN,a
from fin8 import nlog
rng=np.random.default_rng(11); w=(9,); wH=9; wn=9; w0=9
for _ in range(60000):
    tau=10**rng.uniform(-6,3); q=min(.5,10**rng.uniform(-7,-.3)) if rng.random()<.6 else rng.uniform(.01,.5); k=q/tau
    if k>.5 or k<1e-9: continue
    D=.36 if tau<=.5 else .2 if tau<=1 else .12 if tau<=3 else .1 if tau<=30 else .03
    n=heights(q,k)[1]; H=HN(q,k); d2=k/(1+k); rho=np.sqrt((q+k)/(1+k)); lowH=np.pi/4*q/np.arctan(rho)*(1-q if q<=.1 else 1-q/2)
    wH=min(wH,H/lowH); wn=min(wn,min(q/(2*a(k)),nlog(q,k) if tau>=1 else 9)/n)
    d=np.r_[rng.uniform(0,d2,6),d2,min(d2,max((H-q)/(1-q),1e-300))]; Z=np.maximum(H,q+(1-q)*d)
    v=(a(D)*np.minimum(2*Z,4*(Z-(1+2*D)*n))/((1+k)*d)).min()
    if v<w[0]: w=(v,q,k)
print('min of LHS/RHS in (FI) with exact n,H_N:',w,'| min H_N/lower bound:',wH,'| min (upper bound)/n:',wn)
for _ in range(200000):
    q=10**rng.uniform(-6,-1); r=np.sqrt(q)*rng.uniform(1,3); s=1-10**rng.uniform(-8,0) if rng.random()<.5 else q*10**rng.uniform(-2,2)
    if not 0<=s<1: continue
    w0=min(w0,(1+(1-q)/q*2*s*s/(1+s*s))/((1-q)*np.arctan(r*(1+s)/(1-s))/np.arctan(r)))
print('q<=1/10, bound with 1-q: min quotient (>=1):',w0)

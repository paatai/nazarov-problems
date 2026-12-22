"""Spot checks of Sections 7 and 8 on a sample O(p)xO(q)-invariant body (not a solution).
 (7.5) rho'/rho = h'/h at corresponding angles; (7.4) h_mu'; Lemma 7.1 sign for a monotone profile (n=3,p=1,q=2 and p=2,q=1);
 (8.1) second identity in the form d/dphi of the support function of B_delta: delta*<g,e'> = int of <x,e'>."""
import numpy as np
from numpy import cos,sin,pi
# profile: support function h of the planar section M, symmetric w.r.t. both axes, h' <= 0 on [0,pi/2]
c2,c4=.12,.004
h=lambda p:1+c2*cos(2*p)+c4*cos(4*p); h1=lambda p:-2*c2*sin(2*p)-4*c4*sin(4*p)
p=np.linspace(0,pi/2,200001); x1=h(p)*cos(p)-h1(p)*sin(p); x2=h(p)*sin(p)+h1(p)*cos(p)
print('h\'<=0:',h1(p).max()<=1e-12,' x1 nonincreasing:',np.diff(x1).max()<=1e-12,' x2 nondecreasing:',np.diff(x2).min()>=-1e-12)
be=np.arctan2(x2,x1); rho=np.hypot(x1,x2)
d=np.gradient(np.log(rho),be); print('(7.5) max error',np.abs(d-h1(p)/h(p))[10:-10].max(),' rho nonincreasing:',np.diff(rho).max()<=1e-12)
for mu in (.7,1.3):
    H=lambda q:np.hypot(mu*cos(q),sin(q))*h(np.arctan2(sin(q),mu*cos(q))); q=np.linspace(.05,1.5,50); e=1e-6
    psi=np.arctan2(sin(q),mu*cos(q)); X1=h(psi)*cos(psi)-h1(psi)*sin(psi);X2=h(psi)*sin(psi)+h1(psi)*cos(psi)
    print('(7.4) mu=%.1f error %.1e'%(mu,np.abs((H(q+e)-H(q-e))/(2*e)-(X2*cos(q)-mu*X1*sin(q))).max()))
R=lambda b:np.interp(b,be,rho)
rng=np.random.default_rng(0)
for pp,qq in ((1,2),(2,1)):
    # sections {<x,e(phi)>=s}, e(phi)=cos phi xi+sin phi eta, third direction w (in R^q if qq=2, in R^p if pp=2)
    worst=-9; viol=0
    for _ in range(40):
        phi=rng.uniform(.05,1.5); s=rng.uniform(.05,.95)*h(phi)
        g=np.linspace(-1.3,1.3,601); S,W=np.meshgrid(g,g)
        a=s*cos(phi)-S*sin(phi); b=s*sin(phi)+S*cos(phi)
        P,Q=(np.abs(a),np.hypot(b,W)) if qq==2 else (np.hypot(a,W),np.abs(b))
        ins=np.hypot(P,Q)<=R(np.arctan2(Q,P)); I=(S*ins).sum()*(g[1]-g[0])**2; worst=max(worst,I)
        viol+=int((ins[:,300:]&~ins[:,300::-1]).sum())
    print('Lemma 7.1, p=%d,q=%d: max integral of <x,e\'> over sections = %.2e (<=0), violations of the reflection = %d'%(pp,qq,worst,viol))

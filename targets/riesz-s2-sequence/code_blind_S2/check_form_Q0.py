# Curated by Paata Ivanisvili
# direct test of Q_0 >= 0 (Section 3.4) on Gaussian mixtures in R^3, and of the diagonal formula (4) for a centred radial density
import numpy as np
from scipy.special import hyp1f1, gamma
rng=np.random.default_rng(7); d=3
def setup(s,b):
    sp=s+2*b; lam=sp-1
    def w(Y,p,t):
        r2=((Y-p)**2).sum(-1); c=(2*t)**(-lam/2)*gamma((d-lam)/2)/gamma(d/2)/(1-sp)
        z=-r2/(2*t); F=hyp1f1(lam/2,d/2,z); dF=(lam/2)/(d/2)*hyp1f1(lam/2+1,d/2+1,z)
        return c*F, c*dF[...,None]*(-(Y-p)/t)
    return w
xg,wg=np.polynomial.legendre.leggauss(12)
def grid():
    e=np.concatenate([[0],np.geomspace(1e-4,9,26)]); r=np.concatenate([(a+c)/2+(c-a)/2*xg for a,c in zip(e[:-1],e[1:])]); wr=np.concatenate([(c-a)/2*wg for a,c in zip(e[:-1],e[1:])])
    u,wu=np.polynomial.legendre.leggauss(24); ph=np.arange(48)*2*np.pi/48
    U,P=np.meshgrid(u,ph,indexing='ij'); O=np.stack([np.sqrt(1-U**2)*np.cos(P),np.sqrt(1-U**2)*np.sin(P),U],-1).reshape(-1,3); wo=(wu[:,None]*np.full(48,2*np.pi/48)).ravel()
    return r,wr,O,wo
r,wr,O,wo=grid(); Y=(r[:,None,None]*O[None]); 
for s,b in ((2.,-.005),(2.,-.1),(3-1e-9,-.005),(1.5,-.05)):
    if s>=d: s=2.95
    w=setup(s,b); n=14; P=rng.normal(size=(n,3))*1.2; P[0]=0; T=rng.uniform(.05,.8,n); A=np.zeros((n,n)); zero=np.zeros((1,3))
    dens=[(2*np.pi*T[i])**(-1.5)*np.exp(-((Y-P[i])**2).sum(-1)/(2*T[i])) for i in range(n)]
    for j in range(n):
        W,G=w(Y,P[j],T[j]); W0,G0=w(zero,P[j],T[j])
        br=(Y*G).sum(-1)-(1-b)*(W-W0[0])-b*(Y @ G0[0])
        for i in range(n): A[i,j]=np.einsum('r,o,ro->',wr*r**(d-1-s-1),wo,br*dens[i])
    ev=np.linalg.eigvalsh((A+A.T)/2); print('s=%.3f beta=%.3f  eigenvalues of the form on 14 Gaussians: min %.3e  max %.3e'%(s,b,ev[0],ev[-1]))

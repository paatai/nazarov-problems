# Curated by Paata Ivanisvili
# check of Lemma 9.1 / Claim 7: ball with sections translated by t*tau(s); |Pi K_t| convex, slope 0 at t=0, constant for linear tau.
import numpy as np
from sph import Sph
S=Sph(30); X=S.vec.reshape(3,-1).T
ns,nt=60,64; u,wu=np.polynomial.legendre.leggauss(ns); al=u*np.pi/2; s=np.sin(al); c=np.cos(al); ws=wu*np.pi/2*c; th=2*np.pi*(np.arange(nt)+.5)/nt; W=np.stack([np.cos(th),np.sin(th)],1)
def vol(dtau):    # dtau(s): derivative of the translation, shape ns x 2 ; normals (omega, X1=s/sqrt(1-s^2) - dtau.omega), weight rho d omega ds
    x1=(s/c)[:,None]-dtau @ W.T; V=np.concatenate([np.broadcast_to(W,(ns,nt,2)),x1[...,None]],2).reshape(-1,3); w=(ws*c)[:,None]*np.ones(nt)*2*np.pi/nt
    h=.5*np.abs(X @ V.T) @ w.ravel(); a=S.ana(h.reshape(S.Nt,S.Np)); H=S.hess(a); return S.av(H[0]*(H[3]*H[5]-H[4]**2))*4*np.pi/3
ex=4*np.pi**4/3
for name,d in (('tau=0.3 s e1',np.stack([.3+0*s,0*s],1)),('tau=0.3 s^3 e1',np.stack([.9*s*s,0*s],1)),('tau=0.2 s^3 e1+0.1 s^5 e2',np.stack([.6*s*s,.5*s**4],1))):
    v=[vol(t*d)/ex for t in (-.5,-.25,-.05,0,.05,.25,.5,.75,1)]; print(name,np.round(v,6))

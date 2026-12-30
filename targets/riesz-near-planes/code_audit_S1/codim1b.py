# Curated by Paata Ivanisvili
# codimension one: the matrix is diag(alpha,beta,...,beta); layers through the maximum point (sigma=+1) or half-shifted (sigma=-1):
# alpha = (cone-G)/k + sigma*4*exp(-pi/m^2)*Q1, Q1 = (kappa^2/2)(1/beta0) int e^{-kappa^2 tau/2} E_r[(1-f)P_tau(rho f)] dtau  (kappa=2pi/l=sqrt(2pi)/m)
import numpy as np
from math import *
import runpy
src=open('codim1.py').read().split('for k,m,txt in')[0]; exec(src)
for k,m in ((4000,.8),(10000,.6),(10000,.5),(20000,.5),(40000,.45)):
    g,Qm=quad_form(k,m); v,f=best(Qm,g); q=sqrt(k); fr=lambda r: np.interp(r-q,g,f); R=np.linspace(-4,4,161); r=q+R; lw=(k-2)*np.log(r)-r*r/2; w=np.exp(lw-lw.max()); w/=w.sum(); b0=exp(lgamma((k-1)/2)-lgamma(k/2))/sqrt(2)
    gh,gw=np.polynomial.hermite_e.hermegauss(20); gw=gw/gw.sum(); kap2=2*pi/m**2; tot=0
    for u,wu in zip(*np.polynomial.laguerre.laggauss(20)):
        tau=2*u/kap2; y=np.sqrt((r[:,None]+sqrt(tau)*gh[None,:])**2+tau*(k-1)); tot+=wu*(w*(1-fr(r))*((fr(y)/y) @ gw)).sum()/b0
    tr=cone(k-1,k)-v; ph=4*exp(-pi/m**2)*tot
    print('k=%d m=%.2f trace/c=%.4f, trace/k=%.3e, phase term of the x_1 entry: +-%.3e (+ if a layer passes through the maximum point); alpha at sigma=+1: %.3e'%(k,m,tr,tr/k,ph,tr/k+ph),flush=True)

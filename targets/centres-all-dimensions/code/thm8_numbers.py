# Curated by Paata Ivanisvili
"""s,o in R^3: numerical lower bounds. K=conv(+-p, C), C={y in S^2: polar angle from e <= T(phi)}, T even in phi and in pi-phi; maximize |s|/R, |s|/M, |s|/D."""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import qmc
n=2**12; q=qmc.Sobol(2,seed=1).random(n); z=2*q[:,0]-1; f=2*np.pi*q[:,1]; U=np.c_[np.sqrt(1-z*z)*np.cos(f),np.sqrt(1-z*z)*np.sin(f),z]   # coordinates (p,f3,e)
ph=np.linspace(0,2*np.pi,241)[:-1]
def T(c,x): return np.pi/2/(1+np.exp(-sum(ck*np.cos(2*k*x) for k,ck in enumerate(c))))
def body(c):
    t=T(c,ph); B=np.c_[np.sin(t)*np.cos(ph),np.sin(t)*np.sin(ph),np.cos(t)]; h=np.maximum((U @ B.T).max(1),np.abs(U[:,0])); inside=np.arccos(np.clip(U[:,2],-1,1))<=T(c,np.arctan2(U[:,1],U[:,0])); h=np.where(inside,1,h); return h,B
def vals(c):
    h,B=body(c); s=3*(h*U[:,2]).mean(); M=2*h.mean(); return s,M      # gamma_3=1/2: M=W=2 mean h
for nm,obj in (('R',lambda c:-vals(c)[0]),('M',lambda c:-vals(c)[0]/vals(c)[1])):
    best=(9,)
    for c0 in ([1.,1.,0,0],[0.,2.,0,0],[-1,3.,0,0],[2.,0,0,0]):
        r=minimize(obj,c0,method='Nelder-Mead',options=dict(maxiter=900,xatol=1e-4,fatol=1e-7))
        if r.fun<best[0]: best=(r.fun,r.x)
    s,M=vals(best[1]); print(nm,'value %.5f  s=%.5f M=%.5f  T(0)=%.3f T(pi/2)=%.3f c=%s'%(-best[0],s,M,T(best[1],0.),T(best[1],np.pi/2),np.round(best[1],3)))
print('planar values: R 1/pi=%.5f, M %.5f'%(1/np.pi,.194512*4/np.pi))

# Curated by Paata Ivanisvili
"""Numerical test of Lemma 16 (b) (and of the true slope): S = conv(chord at height mu with half length 1-sigma, arc of the unit circle), density (r-mu)^2; maximum over the arc; and random convex sets."""
import numpy as np
from scipy.optimize import minimize
C4=0.6896416352
def mean(P,mu,nu):   # polygon P (counter-clockwise): integrals of (r-mu)^2 and (nu.x)(r-mu)^2 by fan triangulation with an exact rule of degree 3
    o=P[0]; A=B=0.; bary=np.array([[1/3]*3,[.6,.2,.2],[.2,.6,.2],[.2,.2,.6]]); w=np.array([-27/48,25/48,25/48,25/48])
    for i in range(1,len(P)-1):
        T=np.array([o,P[i],P[i+1]]); ar=.5*((T[1]-T[0])[0]*(T[2]-T[0])[1]-(T[1]-T[0])[1]*(T[2]-T[0])[0]); X=bary @ T; d=(X[:,1]-mu)**2; A+=ar*np.dot(w,d); B+=ar*np.dot(w,d*(X @ nu))
    return B/A
def shape(z,mu,sig,n=400):
    a,b=z; t=np.linspace(a,b,n); return np.vstack([[-(1-sig),mu],[1-sig,mu],np.c_[np.cos(t),np.sin(t)]])
worst=-9
for mu in (-.02,-.01,-.005,-.001):
    for sig in (0,.005,.02):
        for n1 in (0,.005,-.005):
            nu=np.array([n1,np.sqrt(1-n1*n1)]); best=-9
            for z0 in ((1.05,2.09),(1.2,2.2),(.9,1.9)):
                r=minimize(lambda z:-mean(shape(z,mu,sig),mu,nu) if .1<z[0]<z[1]<3.04 else 0,z0,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-12)); best=max(best,-r.fun)
            bound=C4-abs(mu)/10+sig; worst=max(worst,best-bound)
            if n1==0: print("mu=%.3f sigma=%.3f: sup-c_4=%.6f  (sup-c_4)/|mu|=%.4f  bound-c_4=%.6f"%(mu,sig,best-C4,(best-C4)/abs(mu),bound-C4))
print("largest (value-bound) in Lemma 16 (b):",worst)

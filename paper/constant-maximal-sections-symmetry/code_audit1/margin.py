# Curated by Paata Ivanisvili. Minimum over kappa in [0.02,pi/6], 0<a<=pi/3-kappa of max_i LHS_i/RHS in (9.10), floating point.
import numpy as np
from scipy.special import ellipk, ellipe
from scipy.optimize import minimize
r2,r6=np.sqrt(2),np.sqrt(6); C0=r2/(2*np.pi**2); mu0=2/(np.sqrt(3)*np.pi)
def F(k):
    t=np.pi/6-k; c=np.cos(t); m=np.sin(np.pi/3-k)/c; m1=np.sin(k)/c; w=np.sqrt(r2*c); x1=c/r2-np.sin(t)/r6; x3=-c/r2-np.sin(t)/r6
    K,E,K1,E1=ellipk(m),ellipe(m),ellipk(m1),ellipe(m1); Im,Ip=2*K/w,2*K1/w; Jm=r6*(x3*Im+2*w*(K-E)); Jp=r6*(x1*Ip-2*w*(K1-E1))
    return C0*Ip*Im, C0/2*(Jp*Im+Ip*Jm), C0/3*(Ip*Im-Jp*Jm)
def ratio(k,a):
    A,B,mu=F(k); s,co=np.sin(a),np.cos(a); L=np.log(1+a/k); T=a-2*k*L+k*a/(k+a); N=A*np.sin(3*k+a)-B*s; h=1/(2*np.cos(a/2)**2)
    J1=((s/k-L*co-(s-a*co)/(k+a)-s/2*T)/9+5/18*(1-co))/s**2; J2=np.sqrt(3)/2*h; J3=np.cos(k+a)/np.sin(3*(k+a))**2*h if k+a<=np.pi/6 else -1
    return 2*mu0*N*np.sin(3*k)*max(J1,J2,J3)/mu**2
best=(9,)
ks=np.exp(np.linspace(np.log(.02),np.log(np.pi/6),400))
for k in ks:
    aa=np.linspace(1e-4,np.pi/3-k,800); r=np.array([ratio(k,a) for a in aa]); i=r.argmin()
    if r[i]<best[0]: best=(r[i],k,aa[i])
def obj(v):
    k,a=v
    if not(.02<=k<=np.pi/6 and 1e-6<a<=np.pi/3-k): return 9
    return ratio(k,a)
res=minimize(obj,[best[1],best[2]],method='Nelder-Mead',options=dict(xatol=1e-8,fatol=1e-10))
print("grid minimum %.5f at kappa=%.4f a=%.4f; refined %.5f at kappa=%.5f a=%.5f"%(*best,res.fun,*res.x))
for k in (.02,.025,.03,.05): aa=np.linspace(1e-4,np.pi/3-k,3000); r=[ratio(k,a) for a in aa]; print("kappa=%.3f: min %.5f at a=%.4f"%(k,min(r),aa[int(np.argmin(r))]))

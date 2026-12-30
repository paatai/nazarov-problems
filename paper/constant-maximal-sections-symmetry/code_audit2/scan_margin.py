# Curated by Paata Ivanisvili. Floating point scan of the quotient of the two sides of (9.10); max over i, min over (kappa,a).
import numpy as np
from scipy.special import ellipk, ellipe
from scipy.optimize import minimize
mu0=2/(3**.5*np.pi)
def coef(k):
    th=np.pi/6-k; c=np.cos(th); m=np.sin(np.pi/3-k)/c; m1=np.sin(k)/c
    K,E,K1,E1=ellipk(m),ellipe(m),ellipk(m1),ellipe(m1); x1=c/2**.5-np.sin(th)/6**.5; x3=-c/2**.5-np.sin(th)/6**.5; w=(2**.5*c)**.5
    Im,Ip=2*K/w,2*K1/w; Jm=6**.5*(x3*Im+2*w*(K-E)); Jp=6**.5*(x1*Ip-2*w*(K1-E1)); C0=2**.5/(2*np.pi**2)
    return C0*Ip*Im, C0/2*(Jp*Im+Ip*Jm), C0/3*(Ip*Im-Jp*Jm)
def quot(k,a):
    A,B,mu=coef(k); L=np.log1p(a/k); T=a-2*k*L+k*a/(k+a); s,C=np.sin(a),np.cos(a)
    J1=(s/k-L*C-(s-a*C)/(k+a)-s/2*T)/9+5/18*(1-C); J2=3**.5/2*(1-C)
    J3=np.where(k+a<=np.pi/6,np.cos(k+a)/np.sin(3*(k+a))**2*(1-C),0)
    return 2*mu0*np.maximum(np.maximum(J1,J2),J3)*(A*np.sin(3*k+a)-B*s)*np.sin(3*k)/(mu*s)**2
best=(9,)
for k in np.linspace(0.02,np.pi/6,3000):
    a=np.concatenate([np.geomspace(1e-5,1e-2,300),np.linspace(1e-2,np.pi/3-k,3000)]); a=a[a<=np.pi/3-k]
    q=quot(k,a); i=q.argmin()
    if q[i]<best[0]: best=(q[i],k,a[i])
print('minimum of the quotient on the grid: %.6f at kappa=%.5f, a=%.5f'%best)
for k in (0.02,0.03,0.05,0.1,0.2,0.3,0.4,0.5):
    a=np.linspace(1e-4,np.pi/3-k,20000); q=quot(k,a); print('kappa %.2f  min %.5f at a=%.4f'%(k,q.min(),a[q.argmin()]))

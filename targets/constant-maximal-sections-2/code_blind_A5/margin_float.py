# Curated by Paata Ivanisvili
# Floating-point cross-check of (5.7) (not used in the proof): relative margin max_i 2 Fw I_i N sin3k/(s^2 F^2) - 1.
import numpy as np
from mpmath import mpf, pi as mpi, sin as msin
from loc import funcs
Fw=2/(np.sqrt(3)*np.pi); res=[]
for k in np.concatenate([np.geomspace(.02,np.pi/6,80)]):
    f0,f0p,F,Fp,c=funcs(mpi/6-mpf(float(k))); y=mpi/6-mpf(float(k)); A=float(f0); B=float(msin(3*y)*f0-c*f0p); F=float(F)
    a=np.linspace(1e-4,np.pi/3-k,4000); s,C=np.sin(a),np.cos(a); L=np.log1p(a/k); T2=a-2*k*L+k*a/(k+a)
    I1=(s/k-C*L-(s-a*C)/(k+a)-s/2*T2)/9+5/18*(1-C); I2=np.sqrt(3)/2*(1-C); I3=np.where(k+a<=np.pi/6,np.cos(k+a)/np.sin(3*(k+a))**2*(1-C),0)
    N=A*np.sin(3*k+a)-B*s; q=2*Fw*np.maximum(np.maximum(I1,I2),I3)*N*np.sin(3*k)/s**2/F**2-1; res.append((q.min(),k,a[q.argmin()]))
print("smallest relative margin %.4f at kappa=%.4f, a=%.4f"%min(res))

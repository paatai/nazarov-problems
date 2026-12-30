# Curated by Paata Ivanisvili
"""Second half: Theta_1(z,t)<=Theta_1(0,1) for nu_1=H^2|_E, z in R^4, t>0 (then the product has its maximal Gaussian density at (0,1))."""
import numpy as np
from scipy.special import erf
from scipy.optimize import minimize, brentq
a=0.3; b=brentq(lambda b:b*np.exp(-b*b/2)-a*np.exp(-a*a/2),1.2,3)
psi=lambda u,t: np.sqrt(np.pi/2)*(erf((b-u)/np.sqrt(2*t))-erf((a-u)/np.sqrt(2*t))+erf((-a-u)/np.sqrt(2*t))-erf((-b-u)/np.sqrt(2*t)))
def Th(v):
    z=v[:4]; t=np.exp(v[4]); return np.exp(-(z[2]**2+z[3]**2)/(2*t))*psi(z[0],t)*psi(z[1],t)+np.exp(-(z[0]**2+z[1]**2)/(2*t))*psi(z[2],t)*psi(z[3],t)
T0=Th(np.zeros(5)); print('b=%.8f Theta_1(0,1)=%.10f'%(b,T0))
g=np.linspace(0,2.6,27); best=0
for L in np.linspace(-6,6,121):
    t=np.exp(L); P=psi(g,t); E=np.exp(-g**2/(2*t)); A=np.outer(P,P).ravel(); B=np.outer(E,E).ravel(); M=np.outer(A,B)+np.outer(B,A); best=max(best,M.max()); 
print('maximum on the grid / Theta_1(0,1) = %.8f'%(best/T0))
rng=np.random.default_rng(1); w=0
for _ in range(400):
    v0=np.concatenate([rng.uniform(-2.5,2.5,4),[rng.uniform(-4,4)]]); r=minimize(lambda v:-Th(v),v0,method='BFGS'); w=max(w,-r.fun)
print('maximum of 400 local searches / Theta_1(0,1) = %.10f'%(w/T0))
h=1e-3; I=np.eye(5); H=np.array([[(Th(h*(I[i]+I[j]))-Th(h*(I[i]-I[j]))-Th(h*(-I[i]+I[j]))+Th(-h*(I[i]+I[j])))/(4*h*h) for j in range(5)] for i in range(5)]); print('eigenvalues of the Hessian at (0,1):',np.round(np.linalg.eigvalsh(H)/T0,4))

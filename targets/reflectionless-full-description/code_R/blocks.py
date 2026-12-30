# Curated by Paata Ivanisvili
# check of formula (1) of constructor_R3.md: linear response of four layers, phase zeta = pi/2, against E, O, T
import numpy as np
from scipy.special import kv, gamma, zeta as Z
from multi import field, th, M
s=1.5; k=1.7; b=s-1; L=4; ze=np.pi/2; xi=k; j=np.arange(L); de=1e-4
nu=(2-s)/2
phi=lambda v: 2*np.sqrt(np.pi)/gamma((s-1)/2)/(s-1)*(xi/(2*v))**(-nu)*kv(nu,xi*v)
d1=lambda v,h=1e-3:(phi(v+h)-phi(v-h))/(2*h); d2=lambda v,h=1e-3:(phi(v+h)-2*phi(v)+phi(v-h))/h**2
v=np.arange(1,30.0); c1=np.sqrt(np.pi)*gamma(s/2)/gamma((s+1)/2)
E=-2*gamma(-s)*np.cos(np.pi*s/2)*xi**s+2*(d2(v)*np.cos(ze*v)).sum()-2*b*c1*Z(s)
O=2*(np.sin(ze*v)*d1(v)).sum()
Cs=None
T=2*gamma(1-s)*np.cos(np.pi*s/2)*xi**(s-1)+2*xi*(np.cos(ze*v)*phi(v)).sum()
print("formula  E %.6f  O %.6f  T %.6f  det=E T+xi O^2 = %.6f"%(E,O,T,E*T+xi*O*O))
one=np.ones(L)
H=np.zeros((L,2)); S=np.zeros((L,2)); H[:,0]=de*np.cos(ze*j)
Fx,Fy=field(k,j*1.0,H,S,one,s)
cy=2*(Fy*np.cos(th)).mean(1)/de; sx=2*(Fx*np.sin(th)).mean(1)/de
print("h = cos(zeta j)cos: F_y coeff",np.round(cy,5)," expected E cos(zeta j)",np.round(E*np.cos(ze*j),5)); print("                    F_x coeff",np.round(sx,5)," expected -xi O sin(zeta j)",np.round(-xi*O*np.sin(ze*j),5))
H[:]=0; S[:,0]=de*np.cos(ze*j); Fx,Fy=field(k,j*1.0,H,S,one,s)
cy=2*(Fy*np.cos(th)).mean(1)/de; sx=2*(Fx*np.sin(th)).mean(1)/de
print("sigma = cos(zeta j)cos: F_y coeff",np.round(cy,5)," expected -O sin(zeta j)",np.round(-O*np.sin(ze*j),5)); print("                    F_x coeff",np.round(sx,5)," expected T cos(zeta j)",np.round(T*np.cos(ze*j),5))

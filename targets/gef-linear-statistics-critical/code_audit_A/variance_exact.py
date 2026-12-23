# Curated by Paata Ivanisvili
# exact Var X_r/(4 pi^2 r^2) = r^2 Var nbar for h=(1-|x|^2)^4, via radial Hankel transform; C(z)=Li2(e^{-|z|^2})/4, hat C(k)=sum_j (pi/j) e^{-k^2/(4j)}/(4 j^2)
import numpy as np
from scipy.special import j0
q=np.linspace(0,1,4001); g=16*(1-q**2)**2*(4*q**2-1); k=np.linspace(1e-6,60,3000)
trap=np.trapezoid if hasattr(np,'trapezoid') else np.trapz
gh=np.array([trap(2*np.pi*q*g*j0(kk*q),q) for kk in k])
def V(r):
    # Var X_r = int |hat g_r(k)|^2 hat C(k) dk/(2pi)^2, hat g_r(k)=r^2 gh(r k) -> sub u=rk : r^2 int gh(u)^2 hatC(u/r) 2 pi u du/(2pi)^2
    hc=sum((np.pi/j)*np.exp(-(k/r)**2/(4*j))/(4*j*j) for j in range(1,200)); return r*r*trap(gh**2*hc*2*np.pi*k,k)/(2*np.pi)**2
for r in (3,4,5,6,8,10,14,20,50): print(r,'r^2 Var nbar =',round(V(r)/(4*np.pi**2*r*r),4),' limit',round(0.0239145*68.93,4))

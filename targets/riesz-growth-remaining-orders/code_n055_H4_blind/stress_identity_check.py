# Curated by Paata Ivanisvili
# Check of (2.2) for n=3, s=2 (a=-1): omega = Gaussian charge (width sg, mass q1) at b1 e + Gaussian (q2) at b2 e, P = 0,
# phi = rho^{-1}-R^{-1} (r<=rho), r^{-1}-R^{-1} (rho<=r<=R), 0 (r>=R).  c_1 = 4 pi.  Axisymmetric quadrature.
import numpy as np
from scipy.special import erf
sg=0.12; q=[1.0,0.7]; b=[0.55,-0.35]; rho=0.2; R=1.0; s=2
def pot(dx,h):               # radial derivative factor of U for one Gaussian: U(t)=erf(t/(sqrt2 sg))/t
    t=np.sqrt(dx*dx+h*h)+1e-300
    U=erf(t/(np.sqrt(2)*sg))/t
    dU=(np.sqrt(2/np.pi)/sg*np.exp(-t*t/(2*sg*sg))-U)/t
    return dU*dx/t,dU*h/t
def dens(dx,h): return np.exp(-(dx*dx+h*h)/(2*sg*sg))/(2*np.pi*sg*sg)**1.5
nr,nt=1600,800
xr,wr=np.polynomial.legendre.leggauss(nr//4)
seg=[(0,rho),(rho,0.5),(0.5,R)]
r=np.concatenate([(hi-lo)/2*xr+(hi+lo)/2 for lo,hi in seg]); w_r=np.concatenate([(hi-lo)/2*wr for lo,hi in seg])
ct,wt=np.polynomial.legendre.leggauss(nt)
Rg,C=np.meshgrid(r,ct,indexing='ij'); W=np.outer(w_r,wt)*2*np.pi*Rg**2
z=Rg*C; h=Rg*np.sqrt(1-C*C)
gz=sum(qi*pot(z-bi,h)[0] for qi,bi in zip(q,b)); gh=sum(qi*pot(z-bi,h)[1] for qi,bi in zip(q,b))
f=sum(qi*dens(z-bi,h) for qi,bi in zip(q,b))
phi=np.where(Rg<=rho,1/rho-1/R,1/Rg-1/R); rdphi=np.where(Rg<=rho,0.0,-1/Rg)
g2=gz**2+gh**2; ur=gz*C+gh*np.sqrt(1-C*C)
lhs=np.sum(W*(0.5*((s-1)*phi+rdphi)*g2-rdphi*ur**2))
# F(Y)= int (K*omega).Y domega,  K*omega = -grad U/(s-1)
Fy=np.sum(W*f*phi*Rg*(-ur)/(s-1))
print("left side of (2.2):",lhs,"  (s-1)c_1 F(Y):",(s-1)*4*np.pi*Fy)

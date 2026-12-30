# Curated by Paata Ivanisvili
# exact transforms int_a^{a+c} g(t) e(-t xi) dt of (piecewise) polynomials through spherical Bessel functions
import numpy as np
from scipy.special import spherical_jn
def legcoef(g,a,c,n=40):
    x,w=np.polynomial.legendre.leggauss(n); v=g(a+c*(1+x)/2); V=np.polynomial.legendre.legvander(x,n-1); k=np.arange(n); return (V.T @ (w*v))*(2*k+1)/2
def ft(co,a,c,xi):
    xi=np.asarray(xi,float); om=np.pi*c*xi; s=0
    for k,q in enumerate(co):
        if abs(q)>1e-18*abs(co).max(): s=s+q*2*(-1j)**k*spherical_jn(k,abs(om))*np.where(om<0,(-1)**k,1)
    return c/2*np.exp(-2j*np.pi*xi*(a+c/2))*s

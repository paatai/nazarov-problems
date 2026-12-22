"""Remark on multiplicities larger than 6 (not a claim of the audited file, but of its proposed sheet text): A = x^2 (x-sqrt2)^8.  Pattern alpha_n = 2c cos(pi n/4) - c^3 cos(3 pi n/4)
+ 2e cos(pi n/2) with e << c^2 (period N = 4 for J; the cubic correction is included).  The gap at the critical energy 0 (multiplicity 2) has length g ~ 8e, but it is shifted by d ~ 4 sqrt2 c^2, so
its term in Theorem 6 is g^2 (g+d)^2 ~ 2^11 e^2 c^4.  With c_n = n^{-s}, e_n = n^{-t}, s > 1/10, t > 1/4, 4s+2t <= 1 this is not summable, although Lukic's conditions (exponents 10 and 4) hold."""
import numpy as np
from cubic_form_test import edgesJ
n=np.arange(8)
for c in (.1,.05,.025,.0125):
    e=c**2.5/4; al=2*c*np.cos(np.pi*n/4)-c**3*np.cos(3*np.pi*n/4)+2*e*np.cos(np.pi*n/2); t,b,g=edgesJ(al,4); lo,hi=g[1]
    print("c=%.4f: g/(8e) = %.4f, |centre|/(4 sqrt2 c^2) = %.4f, d/(4 sqrt2 c^2) = %.4f"%(c,(hi-lo)/(8*e),abs(lo+hi)/2/(4*2**.5*c*c),max(lo,-hi,0)/(4*2**.5*c*c)))

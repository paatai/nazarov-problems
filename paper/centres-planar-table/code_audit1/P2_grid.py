# Curated by Paata Ivanisvili
# paper audit 1, N121: (P2) on grids, from the formulas of Section 5.1
import numpy as np
from mpmath import mp, mpf, sin, cos, tan, atanh, pi, nstr
mp.dps=30
def q(c):
    A=atanh(sin(c)); k=(pi-c-sin(c))/(A+tan(c)); t=(sin(c)+k*A)/pi; V=(2*k*(A-sin(c))+k*k*(sin(c)/cos(c)**2-A))/(2*pi); return t*(1+cos(c))*(1-k/cos(c))-V,V/t
a=max(q(mpf(x))[0] for x in np.linspace(.7,1.02531,2001)); b=min(q(mpf(x))[0] for x in np.linspace(1.025314,1.2,2001)); m=max(q(mpf('1.02531')+mpf(i)*mpf('4e-9'))[1] for i in range(1001))
print("max D on [0.7,1.02531]",nstr(a,4)," min D on [1.025314,1.2]",nstr(b,4)," max V/t between",nstr(m,14)," V/t(1.02531212)",nstr(q(mpf('1.02531212'))[1],14))

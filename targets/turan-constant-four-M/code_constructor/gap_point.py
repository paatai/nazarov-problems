# Curated by Paata Ivanisvili
# E = two tiny intervals at -1 and 1, base point 0 in the gap: two clusters at distance s*n grow faster than polynomials.
# (1/n) log |q(0)/q(1+e)| compared with (1/n) log |p(0)/p(1+e)|, zeros: n/2 at -1, n/2-1 at 1; limit formula u'(x)=(x/(2(x^2-1)))(1+sqrt(1+s^2(1-x^2)))
import numpy as np
from kernelE import *
from scipy.integrate import quad
def lim(s): f=lambda x: -(x/(2*(x*x-1)))*(np.sqrt(1+s*s*(1-x*x))-1); return quad(f,0,1-1e-12)[0]
n=121; e=1e-3
for s in (0.5,1.0,2.0,3.0):
    cl=[(-s*n/2,60),(s*n/2,61)]; T=[-1+1e-7*j for j in range(60)]+[1-1e-7*j for j in range(60)]
    F=Fam(cl,T,0.37,prec=9000,c=0.0); v=lambda x: F.logq(x)-np.log(np.abs(x-np.array(T))).sum()
    print("s=%.1f: (1/n)[v(0)-v(1)] = %.4f, limit formula %.4f (polynomials: 0)"%(s,(v(0.0)-v(1+e))/n,lim(s)))

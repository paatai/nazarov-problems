# Curated by Paata Ivanisvili : Corollary 4 if K=J is only the hull of components of T: literal statement versus the statement for the bounds (T' interval: A_x(T,T')=u_T(x), exact formula)
import numpy as np
from tt1 import Mart
T=[(-.5,-.1),(.1,.5),(1.1,1.4)]; M=Mart(T); x=.3; xp=0.
print('A_{-.3}(T,T\')=u_T(-.3)=%.4f ; A_0(T,T\')=0 (0 lies in the gap (-.1,.1) of T): the literal statement fails for x\'=0'%M.u(-.3))
print('also with both points in T: x=.3, x\'=.12: u_T(-.3)=%.4f > u_T(.12)=%.4f'%(M.u(-.3),M.u(.12)))
# the version for T_0=J u N with weight b (=beta on F, 0 elsewhere): random check A^b_{-x} <= A^b_{x'} for -x<x'<x, F and N on the right
import jt2; from jt2 import *
rng=np.random.default_rng(4); worst=-9
for _ in range(3000):
    T0=Kc.copy(); l=np.zeros(n); k=1
    for c in range(int(rng.integers(1,5))):
        k+=int(rng.integers(1,U)); e=k+int(rng.integers(1,U)); m=(idx>=half+k)&(idx<half+e)
        if rng.random()<.35: T0|=m
        else: l[m]=rng.random()*2
        k=e+1
        if k>3*U: break
    hh,V=value(T0,np.where(T0,0,l)); a=hh[Kc]; L=len(a)
    for i in range(L//2):                                               # -x = cell i, x = cell L-1-i ; x' between
        worst=max(worst,a[i]-a[i+1:L-1-i].min() if L-1-i>i+1 else -9)
print('weighted version (T_0=J u N, weights beta_i on F, 0 elsewhere), 3000 random configurations: largest A_{-x}-min A_{x\'} = %.2e (must be <= 0)'%worst)

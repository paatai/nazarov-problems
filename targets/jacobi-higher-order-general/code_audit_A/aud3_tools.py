# Curated by Paata Ivanisvili
import numpy as np
from numpy.polynomial import Polynomial as Po
def TU(m):
    x=Po([0,1]); T=[Po([2.]),x]; U=[Po([0.]),Po([1.])]
    for j in range(2,m+1): T.append(x*T[-1]-T[-2]); U.append(x*U[-1]-U[-2])
    return T[m],U[m]
mom=lambda k:0. if k%2 else 2*np.prod([(2*j+1)*2./(j+2) for j in range(k//2)])  # (1/pi) int t^k sqrt(4-t^2)=2*Catalan
def Phi_a0(A):
    c=A.coef; d=[0.]*(len(c)+1)
    for k,ck in enumerate(c):
        d[k+1]+=ck
        for i in range(k): d[i]-=ck*mom(k-1-i)
    return Po(d).integ(), sum(ck*mom(k) for k,ck in enumerate(c))

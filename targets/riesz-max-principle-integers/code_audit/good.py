# Curated by Paata Ivanisvili
from mpmath import mp, digamma as psi, mpf
mp.dps = 30
def f(n,d,k=0):
    k=mpf(k); s=mpf(n)+k/2
    return psi(mpf(3)/2+k/4)+psi(mpf(d+1)/2-k/4)-psi(s/2)-psi((d-s)/2)
for d in range(4,41):
    g=[n for n in range(2,d-1) if f(n,d)>0]
    b=[n for n in range(2,d-1) if f(n,d)<=0]
    if d<=20 or d in (30,40): print(d,'not good:',b,' min|f|=',mp.nstr(min(abs(f(n,d)) for n in range(2,d-1)),4))
print('kappa->2 limit: smallest d with a non-positive pair for which s+2<d-3 and s>3')
for d in range(8,60):
    b=[n for n in range(4,d-5) if f(n,d,2)<=0]
    if b: print(d,b); break
print('f(4,15),f(4,16),f(5,12),f(6,12),f(5,13)=',[mp.nstr(x,6) for x in (f(4,15),f(4,16),f(5,12),f(6,12),f(5,13))])
# real s, d = 11: minimum over s in (1,11)
import numpy as np
for d in (11,12):
    print(d, mp.nstr(min(f(s,d) for s in np.linspace(1.05,d-0.05,2001)),6))

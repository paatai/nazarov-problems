# Curated by Paata Ivanisvili
# Theorem E, n=3 (constructor_A2.md): exact certificate (Bernstein coefficients, rational arithmetic) that 1.69 D(tau) - N(tau) > 0 on all of [0,1]; so the constant 1.3 needs no bound for C.
from fractions import Fraction as F
from math import comb
D=[F(1,3),F(-1),F(35,24),F(-6,5),F(23,40),F(-3,20),F(1,60)]; N=[F(1,3),F(-1,2),F(1,5)]
W=[F(169,100)*d for d in D]
for i,c in enumerate(N): W[i]-=c
ev=lambda a,t:sum(c*t**i for i,c in enumerate(a))
def bern(a,lo,hi):                       # Bernstein coefficients of a on [lo,hi] (exact)
    n=len(a)-1; b=[F(0)]*(n+1)           # substitute t=lo+(hi-lo)s
    for i,c in enumerate(a):
        for k in range(i+1): b[k]+=c*comb(i,k)*lo**(i-k)*(hi-lo)**k
    return [sum(F(comb(j,k),comb(n,k))*b[k] for k in range(j+1)) for j in range(n+1)]
def cert(lo,hi,d=0):
    m=min(bern(W,lo,hi))
    if m>0: return [(lo,hi,m)]
    assert d<20; mid=(lo+hi)/2; return cert(lo,mid,d+1)+cert(mid,hi,d+1)
c=cert(F(0),F(1)); print('W=1.69 D - N > 0 on [0,1]: certified on',len(c),'intervals, smallest Bernstein coefficient',float(min(x[2] for x in c)))
g=max((float(ev(N,F(i,4000))/ev(D,F(i,4000))),i/4000) for i in range(4001)); t=g[1]; print('max ratio on grid',g[0],'sqrt',g[0]**.5,'at tau',t,' C/|K| =',1/(2*(1-t+t*t/3)))
# cross-check of D,N by direct integration of the two extremal profiles for some rational tau
for tau in (F(0),F(1,3),F(1,2),F(4,5),F(1)):
    L=(3*tau-tau*tau)/2; assert 0<=L<=1 and 1-2*L/3==1-tau+tau*tau/3
    mm=(1-L)**3/3+(L/3-L*L/2+L**3/5); assert mm==ev(D,tau); assert F(1,3)-tau/2+tau*tau/5==ev(N,tau)
print('profiles ok')

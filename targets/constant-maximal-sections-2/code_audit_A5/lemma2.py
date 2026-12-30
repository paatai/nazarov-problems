# Curated by Paata Ivanisvili
# [C1, Lemma 2] for m=1: (E1) exactly for i<=60, (E2)/(E3) with 60 digits for i<=40
from fractions import Fraction as Q
from math import comb
import mpmath as mp
mp.mp.dps=60
def coef(n): # P_n(s)=2^-n sum_k (-1)^k C(n,k)C(2n-2k,n) s^(n-2k)
    return {n-2*k:Q((-1)**k*comb(n,k)*comb(2*n-2*k,n),2**n) for k in range(n//2+1)}
def poch(a,i):
    r=Q(1)
    for k in range(i): r*=a+k
    return r
ok=all(sum(c*(1 if e==0 else Q(-1,e-1)) for e,c in coef(2*i).items())==(-1)**i*poch(Q(1),i)/poch(Q(1,2),i) for i in range(61)); print('(E1) exact, i<=60:',ok)
err=0; K0=None
for i in range(41):
    c=coef(2*i); f=lambda x:mp.cos(mp.mpf(2)/3*(x-mp.pi/2))*mp.legendre(2*i,mp.cos(x))
    # exact: P_2i(cos x)=sum g_k g_{2i-k} cos((2i-2k)x)
    g=lambda k:mp.mpf(comb(2*k,k))/4**k; a=mp.mpf(2)/3; K=mp.mpf(0)
    for k in range(2*i+1):
        m=2*i-2*k; K+=g(k)*g(2*i-k)*(-1)**(m//2 if m>=0 else (-m)//2)*(mp.sin((m+a)*mp.pi/2)/(m+a)+mp.sin((m-a)*mp.pi/2)/(m-a))
    if i==0: K0=K
    P0=(-1)**i*mp.rf(mp.mpf(1)/2,3*i)/mp.rf(2,3*i); l=(-1)**i*mp.rf(1,i)/mp.rf(mp.mpf(1)/2,i)
    err=max(err,abs(K/P0/K0/l-1))
print('K_i/P_{6i}(0)=K_0 l(P_2i), i<=40, max relative error',mp.nstr(err,3))

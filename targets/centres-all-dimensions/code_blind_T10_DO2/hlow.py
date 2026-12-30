# Curated by Paata Ivanisvili
"""Rational lower bounds for h_{m,d} with the admissible function T = sqrt(q), q = sum_{i<j} w_i w_j = (1-|w|^2)/2.
E = mean over the uniform distribution on the simplex. k = d-m, h_{m,d} >= k/(k+1) * E q^{(k+1)/2} / E q^{k/2}."""
from fractions import Fraction as Fr
from math import factorial, comb, isqrt, sqrt
from functools import lru_cache
@lru_cache(None)
def mom_w(m,j):
    # E (sum w_i^2)^j for w uniform on the simplex in R^{m+1}
    a=[Fr(factorial(2*i),factorial(i)) for i in range(j+1)]
    p=[Fr(1)]+[Fr(0)]*j
    base=a[:]; e=m+1
    def mul(x,y): return [sum(x[i]*y[n-i] for i in range(n+1)) for n in range(j+1)]
    while e:
        if e&1: p=mul(p,base)
        base=mul(base,base); e>>=1
    return p[j]*factorial(j)*Fr(factorial(m),factorial(m+2*j))
@lru_cache(None)
def Eq(m,j):
    return sum(Fr((-1)**i*comb(j,i))*mom_w(m,i) for i in range(j+1))/2**j
def hlow(m,d):
    k=d-m
    # a ~ sqrt of the typical value of q under the weight q^{k/2}
    j=k//2
    a=Fr(round(1000*sqrt(Eq(m,j+1)/Eq(m,j))),1000); a2=a*a
    def Epoly(j0,co):  # E q^{j0} sum co_i (q-a2)^i
        s=Fr(0)
        for i,ci in enumerate(co):
            for l in range(i+1): s+=ci*comb(i,l)*(-a2)**(i-l)*Eq(m,j0+l)
        return s
    if k%2==1:
        num=Eq(m,(k+1)//2)
        den=Epoly((k-1)//2,[a,1/(2*a),-1/(8*a**3),1/(16*a**5)])       # sqrt(q) <= cubic Taylor polynomial (4th derivative < 0)
    else:
        den=Eq(m,k//2)
        num=Epoly(k//2+1,[1/a,-1/(2*a**3),Fr(3,8)/a**5,-Fr(5,16)/a**7])  # q^{-1/2} >= cubic Taylor polynomial (4th derivative > 0)
    return Fr(k,k+1)*num/den
def hstar_low(d):
    best=max((hlow(m,d),m) for m in range(1,d))
    v=Fr(int(best[0]*10**6),10**6)  # rounded down
    return v,best[1]
if __name__=='__main__':
    for d in range(4,52):
        v,m=hstar_low(d)
        A2=Fr(d*d,2*(d+1)*(d+2))
        print(d,m,float(v),'(A) alone sufficient' if A2<=(Fr(105,100)*v)**2 else '')

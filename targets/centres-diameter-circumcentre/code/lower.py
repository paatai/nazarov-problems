# Curated by Paata Ivanisvili
"""Rigorous lower bounds for h_{m,d} in closed form: for X=q_m(w), w uniform on the simplex, k=floor((N+1)/2), N=d-m,
h_{m,d} > N/(N+1) * (E X^k/E X^(k-1))^(1/2)   (log-convexity of a -> E X^a).  Exact rational moments."""
from fractions import Fraction
from math import factorial, comb, sqrt
from functools import lru_cache
import sys
@lru_cache(None)
def S(M,k):
    """E (sum_{j<=M} w_j^2)^k for w uniform on the simplex with M coordinates: = (M-1)!/(M-1+2k)! * sum k!/(prod k_j!) prod (2k_j)!"""
    # coefficient extraction: (sum_{a} (2a)!/a! x^a)^M, coefficient of x^k, times k!
    c=[Fraction(factorial(2*a),factorial(a)) for a in range(k+1)]; r=[Fraction(1)]+[Fraction(0)]*k; b=c; e=M
    while e:
        if e&1: r=[sum(r[i]*b[j-i] for i in range(j+1)) for j in range(k+1)]
        b=[sum(b[i]*b[j-i] for i in range(j+1)) for j in range(k+1)]; e>>=1
    return r[k]*factorial(k)*Fraction(factorial(M-1),factorial(M-1+2*k))
@lru_cache(None)
def EX(m,k):  # E q_m^k, q=(1-sum w^2)/2
    return sum(comb(k,i)*(-1)**i*S(m+1,i) for i in range(k+1))/Fraction(2**k)
def low(m,d):
    N=d-m; k=(N+1)//2; r=EX(m,k)/EX(m,k-1); return N/(N+1)*sqrt(r)
if __name__=="__main__":
    for d in [int(a) for a in sys.argv[1:]] or [4,5,6,7,8,9,10,11,12,16,20,24,32,40,60,80,95,100]:
        L=max((low(m,d),m) for m in range(1,min(d,d//2+3))); print("d=%d  L_d=%.5f (m=%d)   (1/sqrt2)(1-2/d)/L=%.4f  (1/sqrt2)/L=%.4f"%(d,L[0],L[1],(1-2/d)/sqrt(2)/L[0],1/sqrt(2)/L[0]))

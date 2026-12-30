# Curated by Paata Ivanisvili
# m = 2: closed form of T(a) by Beta functions (analytic continuation), against the integral of Section 7 (cross.py).
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mpmath import *
from cross import T
def Bt(x, y): return gamma(x)*gamma(y)*rgamma(x+y)
def Tc(a, s): return Bt(a+1, 1-s)-Bt(s-a-1, 1-s)+Bt(a+1, s-a-1)+Bt((a+1)/2, (s-a)/2)
for s, a in [(1.5, 0.2), (1.5, 0.9), (1.2, 0.7), (1.8, 0.1), (1.8, 1.5)]:
    s, a = mpf(s), mpf(a); print(nstr(s, 4), nstr(a, 4), nstr(T(a, s, 2), 12), nstr(Tc(a, s), 12))

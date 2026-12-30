# Curated by Paata Ivanisvili
# functions A(k), eta, C(tau), m(k) of Part I (same code as in random_test_partI.py)
import numpy as np, math, sys
from scipy.spatial import ConvexHull
def A(k): return 2*math.sqrt(1-k*k)-2*k*math.acos(k)
def eta(k, sg):
    if sg <= -k/2: return -sg
    lo, hi = k/2, k*(1-1e-15); ct = math.sqrt(1-sg*sg)
    for _ in range(70):
        e = (lo+hi)/2; c = e*(k-e); f = c*(math.acosh((k+sg)/c)-math.acosh(1/e))-ct+math.sqrt(1-e*e)
        if f > 0: lo = e
        else: hi = e
    return (lo+hi)/2
def Cfun(k, sg):
    e = eta(k, sg); c = e*(k-e); P = lambda s: (s*math.sqrt(max(s*s-c*c, 0))+c*c*math.acosh(max(s/c, 1)))/2
    return (P(k+sg)-P(k-e) if sg > -k/2 else 0)+k*(math.asin(k)-math.asin(e))-(math.sqrt(1-e*e)-math.sqrt(1-k*k))
def m(k): return A(k)-2*k-2*Cfun(k, 0.)

# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Section 2: Lemma 2.2 (constant 2.71) and Corollaries 2.3, 2.4 (T(s,delta)).
import sys
sys.path.insert(0, '/tmp/pylib')
import mpmath as mp
mp.mp.dps = 30
pi = mp.pi; L9 = mp.log(9)
K1 = lambda t: (t*t-1)/(t*t+1)**2/pi
K2 = lambda t: 2*t/(t*t+1)**2/pi
# layer-cake functionals:  int_K weight  sup over admissible h of the two one-sided integrals (exact, not the printed majorants)
def layer(K, a, b, tm, A):
    """int_0^max (t2-t1)*log(9*A(t2)/(t2-t1)) dlam over superlevel sets [t1,t2] of K on (a,b), maximum at tm"""
    M = K(tm)
    def t1(l):
        return bis(K, l, a, tm)
    def t2(l):
        hi = tm*2+1
        while K(hi) > l: hi *= 2
        return bis(K, l, hi, tm)
    def bis(K, l, lo, hi):   # K(lo) <= l <= K(hi)
        for _ in range(80):
            m = (lo+hi)/2
            if K(m) < l: lo = m
            else: hi = m
        return (lo+hi)/2
    f = lambda l: (lambda u, v: (v-u)*mp.log(9*A(v)/(v-u)) if v-u > 1e-12 else mp.mpf(0))(t1(l), t2(l))
    # substitution lam = M*y^2 (integrable singularity at 0)
    return mp.quad(lambda y: f(M*y*y)*2*M*y, [0, 0.01, 0.1, 0.5, 0.9, 1], maxdegree=5)
mp.mp.dps = 15
# d/dY, upper: int_{|t|>1} (9|t|)K1 + int_{|t|<1}(A0-h)|K1|
up1 = 2*mp.quad(lambda t: mp.log(9*t)*K1(t), [1, 3, 10, mp.inf])
r_of = lambda l: mp.sqrt((-(2*l*pi+1)+mp.sqrt((2*l*pi+1)**2-4*l*pi*(l*pi-1)))/(2*l*pi)) if l > 0 else mp.mpf(1)
up2 = mp.quad(lambda l: 2*r_of(l)*mp.log(9/r_of(l)), [1e-12, 0.05, 0.2, 1/pi-1e-12])
print('d/dY upper :', mp.nstr(up1, 10), mp.nstr(up2, 10), 'sum', mp.nstr(up1+up2, 10), ' printed 2.081;  closed form', mp.nstr(2*L9/pi+1-1/pi, 10))
lo1 = 2*layer(K1, mp.mpf(1), mp.inf, mp.sqrt(3), lambda t2: 1+t2)
lo2 = L9/pi
print('d/dY lower :', mp.nstr(lo1, 8), mp.nstr(lo2, 8), 'sum', mp.nstr(lo1+lo2, 8), ' printed 1.581; printed majorant', mp.nstr(2*L9/pi+(2/mp.e)*(3*mp.sqrt(3)/(8*pi)+1/(8*pi)), 8))
x1 = mp.quad(lambda t: mp.log(9*max(1, t))*K2(t), [0, 1, 3, 10, mp.inf])
x2 = layer(K2, mp.mpf(0), mp.inf, 1/mp.sqrt(3), lambda t2: 1+max(1, t2))
t2int = K2(1/mp.sqrt(3))-K2(1)+K2(1)+mp.quad(K2, [1, 10, mp.inf])
print('d/dX       :', mp.nstr(x1, 8), mp.nstr(x2, 8), 'sum', mp.nstr(x1+x2, 8), ' printed 1.725; printed majorant', mp.nstr(2*L9/pi+mp.log(2)/(2*pi)+0.585/mp.e, 8), ' int max(1,t2)dlam =', mp.nstr(t2int, 8), ' max K2 =', mp.nstr(K2(1/mp.sqrt(3)), 8))
print('norm of printed numbers', mp.nstr(mp.sqrt(mp.mpf('2.081')**2+mp.mpf('1.725')**2), 8), '; norm of my values', mp.nstr(mp.sqrt((up1+up2)**2+(x1+x2)**2), 8))
print('int_1^oo log t (t^2-1)/(t^2+1)^2 =', mp.nstr(mp.quad(lambda t: mp.log(t)*(t*t-1)/(t*t+1)**2, [1, 3, 10, mp.inf]), 10), ' pi/4 =', mp.nstr(pi/4, 10))

import numpy as np
from numpy.polynomial.legendre import leggauss
xg, wg = leggauss(400)
# int_0^1 f(tau)dtau with tau = u^3 near 0 (log singularity)
u = (xg+1)/2; tau = u**3; wt = wg/2*3*u**2
def Tval(s, d, e, c0=2.71):
    mu = 1+3*s/(4*np.pi)-e
    B = (c0+mu)/5+3.98*e+1.15*s
    return np.sum(wt*np.log(np.sqrt(4*mu*mu/tau**2+d*d*s*s)+d*B))
def T(s, d, c0=2.71):
    es = np.linspace(0, 1+3*s/(4*np.pi), 4001)
    v = [Tval(s, d, e, c0) for e in es]
    j = int(np.argmax(v))
    return v[j], es[j]
print('log 4 =', np.log(4))
for (s, d) in [(11, .1), (35, .3), (11, .3), (10, .1), (9, .1), (30, .3), (1000, .3), (1000, .1), (1e6, .3)]:
    v, e = T(s, d)
    print('s=%g delta=%g: T-log(s/2) = %.6f at e=%.4f (range up to %.3f)' % (s, d, v-np.log(s/2), e, 1+3*s/(4*np.pi)))
for d in (.05, .1, .2, .3):
    vals = [T(s, d)[0]-np.log(s/2) for s in (2, 4, 6, 8, 10, 11, 12, 16, 20, 30, 35, 40, 60, 100, 400)]
    print('delta', d, 'decreasing in s:', all(vals[i] > vals[i+1] for i in range(len(vals)-1)), ['%.3f' % v for v in vals])

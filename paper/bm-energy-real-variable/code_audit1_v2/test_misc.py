"""Small checks.

1. Energy of an even function v(x) = V(log 1/|x|):
   E(v) = 4 int_0^inf G(q) [ (1-e^-q)^-2 + (1+e^-q)^-2 ] e^-q dq,  G(q) = int_R (V(p+q)-V(p))^2 dp.
   (7.1): V(p) = min(B, p_+), G(q) = B q^2 - q^3/3 (q <= B), B^2 q - B^3/3 (q > B).
   Example after Theorem 1.1: V(p) = log p for p > 1, V = 0 for p <= 1.
2. The commutator identity (4.9), formula (2.1) and formula (4.2) by quadrature.
3. The constant in Lemma 6.2: sup |R(y)| (1+y^2), R = regular part of |D| Phi.
"""
import numpy as np
from scipy import integrate
def W(q): return ((1 - np.exp(-q))**-2 + (1 + np.exp(-q))**-2)*np.exp(-q)
def E_from_G(G, pts=()):
    a = 0; edges = [1e-9, *pts, 1, 5, 20, 80]; edges = sorted(set(edges))
    for l, r in zip(edges[:-1], edges[1:]): a += integrate.quad(lambda q: G(q)*W(q), l, r, limit=400)[0]
    return 4*a
for B in (1, 2, 5, 20, 100):
    G = lambda q, B=B: B*q*q - q**3/3 if q <= B else B*B*q - B**3/3
    print(f"(7.1): B={B:3d}  E(m_B)/B = {E_from_G(G, (B,) if 1 < B < 80 else ())/B:.3f}")
V = lambda p: np.log(p) if p > 1 else 0.0
def Gv(q):
    f = lambda p: (V(p + q) - V(p))**2
    a = integrate.quad(f, 1 - q, 1, limit=200)[0] + integrate.quad(f, 1, 1 + 10*q, limit=200)[0]
    return a + integrate.quad(f, 1 + 10*q, np.inf, limit=200)[0]
# bound used in the report: G(q) <= q^2 + q^3
qs = np.geomspace(1e-3, 40, 25); g = np.array([Gv(q) for q in qs])
print("example v = log log 1/|x|: max G(q)/(q^2+q^3) =", round((g/(qs**2 + qs**3)).max(), 3), "(must be <= 1)")
q = np.geomspace(1e-4, 60, 500); gg = np.array([Gv(t) for t in q])
print("example v: E(v) =", round(4*np.trapezoid(gg*W(q)*q, np.log(q)), 3))

# 2.
ph = lambda x: np.exp(-(x - .4)**2)*(1 + .3*x)
def D(f, x):
    h = lambda r: (2*f(x) - f(x + r) - f(x - r))/r**2
    return (integrate.quad(h, 1e-6, 1, limit=300)[0] + integrate.quad(h, 1, 40, limit=300)[0] + 2*f(x)/40)/np.pi
def H(f, x):
    h = lambda r: (f(x - r) - f(x + r))/r
    return integrate.quad(h, 1e-9, 40, limit=400, points=[1, 5])[0]/np.pi
m = max(abs(D(lambda t: t*ph(t), x) - x*D(ph, x) - H(ph, x)) for x in (-2.3, -.4, .3, 1.1, 3.7))
print(f"(4.9): largest error {m:.1e}")
def K(x, t, e): return e/np.pi*(1/((x - t)**2 + e*e) - 1/((x + t)**2 + e*e))
m = 0
for e in (.1, 1., 3.):
    for x in (.05, .7, 4.):
        v = sum(integrate.quad(lambda t: K(x, t, e)/t, a, b, limit=400)[0] for a, b in ((1e-9, x), (x, 2*x), (2*x, 50), (50, np.inf)))
        m = max(m, abs(v - x/(x*x + e*e)))
print(f"(4.2): largest error {m:.1e}")
from test_explicit import yR, RR, farR
print(f"Lemma 6.2: sup |R(y)|(1+y^2) = {np.max(np.abs(RR)*(1 + yR**2)):.3f}, inf R(y)(1+y^2) = {np.min(RR*(1 + yR**2)):.3f}")

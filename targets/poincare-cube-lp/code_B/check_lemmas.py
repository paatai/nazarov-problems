"""Numerical sanity checks (evidence only) of the elementary lemmas of constructor_B.md, Step 2.
(E1) |1+t|^q <= 1 + q t + 2^{2-q} |t|^q                      (all real t, 1<q<=2)
(E2) |1+t|^q <= 1 + q t + t^2                                  (all real t, 1<q<=2)
(E3) Q_q(v) >= q(q-1)/2 * v^2 (1+|v|)^{q-2},  Q_q(v)=|1+v|^q-1-qv
(M)  A_p(a) = 1 + |a|^p - E|a+Z|^p  versus the bound of Lemma M
(Lin) theta_a(z) = F(a+z)-alpha-beta z,  F(y)=|y|^{-delta} y : check |theta| <= 13 delta (1+z^2)
"""
import numpy as np
from scipy.integrate import quad
import math

def phi(x):
    return np.exp(-x*x/2)/math.sqrt(2*math.pi)

ts = np.concatenate([-np.logspace(-6, 4, 20001), np.logspace(-6, 4, 20001), np.linspace(-5, 5, 20001)])
worst = {'E1': 1e9, 'E2': 1e9, 'E3': 1e9}
for q in np.linspace(1.0001, 2.0, 200):
    lhs = np.abs(1+ts)**q
    e1 = 1 + q*ts + 2**(2-q)*np.abs(ts)**q - lhs
    e2 = 1 + q*ts + ts**2 - lhs
    Q = lhs - 1 - q*ts
    e3 = Q - q*(q-1)/2*ts**2*(1+np.abs(ts))**(q-2)
    # relative slacks
    worst['E1'] = min(worst['E1'], np.min(e1/np.maximum(1e-300, np.abs(ts)**q)))
    worst['E2'] = min(worst['E2'], np.min(e2/np.maximum(1e-300, ts**2)))
    worst['E3'] = min(worst['E3'], np.min(e3/np.maximum(1e-300, ts**2*(1+np.abs(ts))**(q-2))))
print("min relative slack (should be >= 0 up to rounding):", worst)

# K_q = sup (|1+t|^q-1-qt)/|t|^q versus 2^{2-q}
for q in [1.5, 1.8, 1.9, 1.99]:
    r = (np.abs(1+ts)**q - 1 - q*ts)/np.abs(ts)**q
    print(f"q={q}: K_q={r.max():.6f} <= 2^(2-q)={2**(2-q):.6f}")

# Lemma M: A_p(a) and the bound
def EabsZa(a, p):
    f = lambda z: abs(a+z)**p*phi(z)
    return quad(f, -np.inf, -a, limit=200)[0] + quad(f, -a, np.inf, limit=200)[0]
kappa0 = 0.3974965  # E[(1-Z^2)^2; |Z|<=1]
for p in [1.99, 1.95, 1.9]:
    d = 2-p
    mins = []
    for a in np.concatenate([np.linspace(0, 5, 101), [10, 30, 100, 1e3, 1e5, 1e10, 1e30]]):
        A = 1 + abs(a)**p - EabsZa(a, p)
        bound = max(p*d*kappa0/2**(4+d/2)*(1+a*a)**(-d/2), 1 - p/2*abs(a)**(-d) if a > 0 else 0)
        mins.append((A/d, bound/d, a))
    m = min(mins)
    mb = min(x[1] for x in mins)
    print(f"p={p}: min_a A_p(a)/delta = {m[0]:.4f} at a={m[2]}; min of the Lemma-M lower bound /delta = {mb:.4f}")

# Lemma Lin: theta bound
zs = np.linspace(-40, 40, 400001)
for delta in [0.5, 0.2, 0.1, 0.01, 0.001]:
    worst = 0
    for a in np.concatenate([np.linspace(-2, 2, 81), np.linspace(2.01, 50, 200), [100, 1e3, 1e5]]):
        F = lambda y: np.abs(y)**(-delta)*y if True else None
        with np.errstate(divide='ignore', invalid='ignore'):
            if abs(a) <= 2:
                th = np.where(a+zs == 0, 0.0, F(a+zs)) - a - zs
            else:
                th = np.where(a+zs == 0, 0.0, F(a+zs)) - F(np.array(a)) - (1-delta)*abs(a)**(-delta)*zs
        worst = max(worst, np.max(np.abs(th)/(delta*(1+zs**2))))
    print(f"delta={delta}: max |theta|/(delta(1+z^2)) = {worst:.4f}  (claimed <= 13)")

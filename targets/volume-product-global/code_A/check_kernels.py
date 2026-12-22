# Curated by Paata Ivanisvili
"""Checks of the kernel formulas in constructor_A.md (Section 3).  Not used in the proof.
(1) Funk-Hecke multipliers of K(t)=c_n(1-t^2)^{-3/2}((n-3)t^2-1) are E_k lam_k^2, and those of K2=-Lap K are E_k^2 lam_k^2 (numerical integration);
(2) signs of the Taylor coefficients of K and K2 (exact);
(3) the pointwise inequality 1-rho/h <= <grad log h, grad log rho> for random smooth planar-type norms in R^3 (sampled)."""
from fractions import Fraction as F
from mpmath import mp, mpf, quad, gamma, gegenbauer, sqrt, pi
import numpy as np
mp.dps = 20
def lam(n, k):
    r = mpf(1)
    for i in range(k//2):
        r *= -mpf(2*i+1)/(n-1+2*i)
    return r
def P(n, k, t):
    a = mpf(n-2)/2
    return gegenbauer(k, a, t)/gegenbauer(k, a, 1)
for n in (8, 12):
    w = lambda t: (1-t*t)**(mpf(n-3)/2)
    Z = quad(w, [-1, 0, 1])
    cn = Z/quad(lambda t: (1-t*t)**(mpf(n-4)/2), [-1, 0, 1])
    K = lambda t: cn*(1-t*t)**(-mpf(3)/2)*((n-3)*t*t-1)
    z = lambda t: 1-t*t
    K2 = lambda t: cn*(3*(n-4)*(n-6)*z(t)**(-mpf(5)/2)-(n-4)*(4*n-18)*z(t)**(-mpf(3)/2)+(n-3)**2*z(t)**(-mpf(1)/2))
    for k in (0, 2, 4, 6):
        E = k*(k+n-2)
        a = quad(lambda t: K(t)*P(n, k, t)*w(t), [-1, 0, 1])/Z
        b = quad(lambda t: K2(t)*P(n, k, t)*w(t), [-1, 0, 1])/Z
        print(n, k, mp.nstr(a, 10), mp.nstr(E*lam(n, k)**2, 10), mp.nstr(b, 10), mp.nstr(E*E*lam(n, k)**2, 10))
def ff(a, m):
    r = F(1)
    for i in range(m):
        r *= (a+i)/F(i+1)
    return r
for n in range(6, 200):
    q = [(n-4)*ff(F(3, 2), m)-(n-3)*ff(F(1, 2), m) for m in range(0, 60)]
    assert all(x > 0 for x in q[1:]) and q[0] == -1
for n in range(12, 200):
    q = [3*(n-4)*(n-6)*ff(F(5, 2), m)-(n-4)*(4*n-18)*ff(F(3, 2), m)+(n-3)**2*ff(F(1, 2), m) for m in range(0, 60)]
    assert all(x > 0 for x in q[1:]), n
print("Taylor coefficients of order >= 1 positive: K for n >= 6, K2 for n >= 12 (tested up to n = 199, order 118)")
rng = np.random.default_rng(1)
worst = 1e9
for trial in range(20):
    A = [np.linalg.qr(rng.normal(size=(3, 3)))[0]@np.diag(rng.uniform(.5, 2, 3)) for _ in range(4)]
    N = lambda x: sum((np.abs(a.T@x)**4).sum() for a in A)**.25           # gauge of K
    dN = lambda x: sum(a@((a.T@x)**3) for a in A)/N(x)**3
    U = rng.normal(size=(4000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    def h(w):                                                              # support function and point, by fixed point + local ascent
        x = max(U, key=lambda u: (u@w)/N(u)); x = x/N(x)
        for _ in range(4000):
            g = w-(x@w)*dN(x); x = x+.02*g; x = x/N(x)
        return x@w, x
    for w in U[:3]:
        hw, x = h(w)
        gpsi = x/hw-w                                                       # grad_T log h
        gphi = -(dN(w)/N(w)-w)                                              # grad_T log rho = - grad_T log N
        worst = min(worst, gpsi@gphi-(1-1/(N(w)*hw)))
print("min of <grad psi, grad phi> - (1 - rho/h):", worst)

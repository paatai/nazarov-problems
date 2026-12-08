"""Paper audit 2: the duality constant Theta_m(s) = sup_{|a|^2+b^2=1} int P_1(u)|a+bu| du (Corollary 3.6).

The paper proves Theta_m(s) = rho_m(s) for m >= 2 and s >= 1 (Cauchy--Schwarz with weight |u|).  Here:
  * m = 2, s in {1, 1.5, 1.9}: check that the maximum over the angle is at (a,b) = (0,1) and equals rho_2(s);
  * m = 2, s in {0.5, 0.8}: outside the proved range (s < 1), see whether Theta_2(s) > rho_2(s);
  * m = 1, s in {0.3, 0.5, 0.9}: the case m = 1 (abstract item (1) without m >= 2), not covered by the proof.
Evidence only.  Single-threaded.
"""
import math

import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import minimize_scalar


def rho(m, s):
    return float(mp.gamma((m - s) / 2) * mp.gamma((m + 1) / 2) / (mp.gamma(m / 2) * mp.gamma((m + 1 - s) / 2)))


def cP(m, s):
    a = m + 1 - s
    return math.gamma((m + a) / 2) / (math.pi ** (m / 2) * math.gamma(a / 2)), a


def J1(phi, s):
    """m = 1: int_R P_1(u) |cos phi + sin phi * u| du."""
    c, a = cP(1, s)
    A, B = math.cos(phi), math.sin(phi)
    f = lambda u: c * (1 + u * u) ** (-(1 + a) / 2) * abs(A + B * u)
    pts = [-A / B] if abs(B) > 1e-14 else []
    tot = 0.0
    edges = sorted(set([-math.inf] + [p for p in pts] + [0.0, math.inf]))
    for lo, hi in zip(edges[:-1], edges[1:]):
        tot += quad(f, lo, hi, limit=400, epsabs=1e-14, epsrel=1e-12)[0]
    return tot


def J2(phi, s):
    """m = 2: a = (cos phi, 0), b = sin phi; int_{R^2} P_1(u)|a + b u| du in polar coordinates u = r(cos t, sin t).
    |a + b u|^2 = A^2 + 2ABr cos t + B^2 r^2.  The t-integral is done by quad, then the r-integral."""
    c, al = cP(2, s)
    A, B = math.cos(phi), math.sin(phi)

    def inner(r):
        g = lambda t: math.sqrt(max(A * A + 2 * A * B * r * math.cos(t) + B * B * r * r, 0.0))
        return 2 * quad(g, 0, math.pi, limit=200, epsabs=1e-13, epsrel=1e-12)[0]

    w = lambda r: c * (1 + r * r) ** (-(2 + al) / 2) * r * inner(r)
    r0 = abs(A / B) if abs(B) > 1e-14 else 1.0
    pts = sorted(set([0.0, min(r0, 50.0), 1.0, 10.0]))
    tot = sum(quad(w, lo, hi, limit=400, epsabs=1e-13, epsrel=1e-11)[0] for lo, hi in zip(pts[:-1], pts[1:]))
    tot += quad(w, pts[-1], math.inf, limit=400, epsabs=1e-13, epsrel=1e-11)[0]
    return tot


for m, J, slist in [(2, J2, [1.0, 1.5, 1.9, 0.5, 0.8]), (1, J1, [0.3, 0.5, 0.9])]:
    for s in slist:
        phis = [k * (math.pi / 2) / 60 for k in range(61)]
        vals = [J(p, s) for p in phis]
        i = max(range(len(vals)), key=lambda k: vals[k])
        lo, hi = phis[max(i - 1, 0)], phis[min(i + 1, len(phis) - 1)]
        res = minimize_scalar(lambda p: -J(p, s), bounds=(lo, hi), method="bounded", options={"xatol": 1e-9})
        best = max(-res.fun, vals[i])
        argbest = res.x if -res.fun >= vals[i] else phis[i]
        r = rho(m, s)
        print(f"m={m} s={s}: max_phi J = {best:.10f} at phi = {argbest:.6f} (pi/2 = {math.pi / 2:.6f});"
              f" rho_m(s) = {r:.10f}; J(pi/2) = {vals[-1]:.10f}; J(0) = {vals[0]:.10f};"
              f" Theta - rho = {best - r:.2e}")

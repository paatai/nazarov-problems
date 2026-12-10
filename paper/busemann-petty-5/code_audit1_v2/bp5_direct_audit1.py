"""Paper audit 1 (version 2): (BP5) tested directly in R^n, without the reduction of Lemma 3.1 to A_n.

For a body of revolution K in R^n with meridian M = {(r, y) : |r| <= f(y)} (axis e_n) and theta at angle alpha
from the axis, every point of theta^perp is t v + u with v = (cos a) e_1 - (sin a) e_n and u in
span(e_2, ..., e_{n-1}), so
     vol_{n-1}(K cap theta^perp) = kappa_{n-2} int (f(-t sin a)^2 - t^2 cos^2 a)_+^{(n-2)/2} dt,
and h_K(theta) = max over the meridian of r sin a + y cos a. The script evaluates h vol / kappa_{n-1} over
s = sin a in [0, 1] for
  (1) ellipsoids E_{R,Z}: the relative oscillation max/min - 1 must be at quadrature level;
  (2) the non-elliptic Radon meridian of Section 6.7 (A = 1/4; B and theta* from the two matching equations),
      with R = Z = 1: max_s |h vol / kappa_{n-1} - 1| is compared with the violations quoted in the paper.
The meridian is rebuilt from its defining formulas; f(y) is found by root finding on the parametrized arcs, and
h by maximisation over the two arcs.

Run: python3 bp5_direct_audit1.py > bp5_direct_audit1.txt
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, fsolve, minimize_scalar
from scipy.special import gamma


def kappa(m):
    return np.pi ** (m / 2) / gamma(m / 2 + 1)


def section_volume(f, n, a, ymax):
    """kappa_{n-2} int (f(-t sin a)^2 - t^2 cos^2 a)_+^{(n-2)/2} dt for a meridian symmetric in y."""
    sa, ca = np.sin(a), np.cos(a)

    def G(t):
        yy = t * sa
        if yy >= ymax:
            return -1.0
        return f(yy) ** 2 - (t * ca) ** 2

    tmax = ymax / sa if sa > 0 else np.inf
    hi = min(tmax, f(0.0) / ca if ca > 1e-15 else np.inf)
    if G(hi) < 0:
        hi = brentq(G, 0.0, hi, xtol=1e-15, rtol=1e-15)
    val, _ = quad(lambda t: max(G(t), 0.0) ** ((n - 2) / 2), 0.0, hi, limit=400, epsabs=0, epsrel=1e-13)
    return 2 * kappa(n - 2) * val


print("(1) ellipsoids: relative oscillation of h(theta) vol_{n-1}(K cap theta^perp) over s = sin(alpha) in [0,1]")
svals = np.linspace(0, 1, 41)
for R, Z in [(1.0, 0.6), (2.0, 0.5), (1.0, 3.0)]:
    f = lambda yy, R=R, Z=Z: R * np.sqrt(max(1 - (yy / Z) ** 2, 0.0))
    for n in (3, 4, 5, 6, 7, 8):
        vals = []
        for s in svals:
            a = np.arcsin(s)
            h = np.sqrt((R * np.sin(a)) ** 2 + (Z * np.cos(a)) ** 2)
            vals.append(h * section_volume(f, n, a, Z))
        vals = np.array(vals)
        print(f"  (R,Z)=({R},{Z}) n={n}: max/min - 1 = {vals.max() / vals.min() - 1:.1e}; "
              f"value / (kappa_(n-1) R^(n-1) Z) = {vals.mean() / (kappa(n - 1) * R ** (n - 1) * Z):.12f}")

print("\n(2) the Radon meridian of Section 6.7 (R = Z = 1)")
A = 0.25


def h1(t, B):
    return 1 + A * np.sin(t) ** 2 + B * np.sin(t) ** 4


def dh1(t, B):
    return 2 * A * np.sin(t) * np.cos(t) + 4 * B * np.sin(t) ** 3 * np.cos(t)


def gamma1(t, B):
    return h1(t, B) * np.array([np.cos(t), np.sin(t)]) + dh1(t, B) * np.array([-np.sin(t), np.cos(t)])


def gamma2(t, B):
    return np.array([np.sin(t), np.cos(t)]) / h1(t, B)


B, ts = fsolve(lambda v: gamma1(v[1], v[0]) - gamma2(v[1], v[0]), [-0.1, 0.7], xtol=1e-15)
print(f"  B = {B:.12f}, theta* = {ts:.12f}, matching residual {np.abs(gamma1(ts, B) - gamma2(ts, B)).max():.1e}")
yjoin = gamma1(ts, B)[1]


def f_radon(yy):
    """half-width x at height yy in [0, 1] of the quarter boundary gamma_1 (y <= yjoin), gamma_2 (y >= yjoin)."""
    if yy <= yjoin:
        t = brentq(lambda t: gamma1(t, B)[1] - yy, 0.0, ts, xtol=1e-15, rtol=1e-15)
        return gamma1(t, B)[0]
    if yy >= 1.0:
        return 0.0
    t = brentq(lambda t: gamma2(t, B)[1] - yy, 0.0, ts, xtol=1e-15, rtol=1e-15)
    return gamma2(t, B)[0]


def support_radon(a):
    d = np.array([np.sin(a), np.cos(a)])
    best = -np.inf
    for arc in (gamma1, gamma2):
        tt = np.linspace(0, ts, 2001)
        vals = np.array([arc(t, B) @ d for t in tt])
        i = int(vals.argmax())
        lo, hi = tt[max(i - 1, 0)], tt[min(i + 1, len(tt) - 1)]
        r = minimize_scalar(lambda t: -(arc(t, B) @ d), bounds=(lo, hi), method="bounded",
                            options={"xatol": 1e-14})
        best = max(best, vals.max(), -r.fun)
    return best


ys = np.linspace(0, 1, 201)
dev = max(abs(np.hypot(f_radon(yy), yy) - 1) for yy in ys)
print(f"  max | |x| - 1 | over the quarter meridian (sampled in y) = {dev:.4f}")
H = np.array([support_radon(np.arcsin(s)) for s in svals])
for n in (3, 4, 5, 6, 7, 8):
    res = [H[i] * section_volume(f_radon, n, np.arcsin(s), 1.0) / kappa(n - 1) - 1 for i, s in enumerate(svals)]
    res = np.array(res)
    print(f"  n={n}: max_s |h vol / kappa_(n-1) - 1| = {np.abs(res).max():.4f} (at s = {svals[np.abs(res).argmax()]:.3f});"
          f" range of h vol / kappa_(n-1): [{1 + res.min():.4f}, {1 + res.max():.4f}]")

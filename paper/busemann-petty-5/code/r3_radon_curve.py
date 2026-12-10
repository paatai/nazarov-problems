"""R3 evidence: a non-elliptic Radon meridian (symmetric in both axes, R = Z = 1) and the bodies of revolution it generates.

Construction (R = Z = 1; the Radon property and (BP5) are invariant under diag(R,..,R,Z), so this is no loss):
for a meridian M symmetric in both axes, "M is a Radon curve" <=> M° = sigma M, sigma(x,y) = (y,x)
(equivalently H(s) u(s) = RZ).  Take an equatorial arc gamma_1 with support function h1(theta) = 1 + A sin^2 + B sin^4,
theta in [0, theta*] (normal angle from the x-axis), and put gamma_2 = sigma(gamma_1°) = {(sin t, cos t)/h1(t)}.
gamma_1 and gamma_2 join C^1 at the self-conjugate point iff gamma_1(theta*) = (sin theta*, cos theta*)/h1(theta*);
these two equations fix (B, theta*) for given A (Newton).  The quarter-boundary gamma_1 + gamma_2 is reflected.

Checks (independent brute-force geometry: radial function by ray/polygon intersection, support function by maximisation):
  1. planar Radon residual  max_s |H(s) u(s) - 1|          (should be at discretisation level)
  2. (BP5) residual in R^n   max_s |H(s) A_n[u^{n-1}](s)/C - 1|, n = 3..8   (non-zero: not a solution)
  3. sign test of the comparison principle of R3: with b(s) = (u^-2 - 1)/s^2 and
        D_n(s) = int_0^1 u(sx)^{n-1} dm_n(x) - u(s)     (R = 1),
     at every s where b attains its running maximum on (0,s], D_n(s) > 0; at running minima, D_n(s) < 0.
"""
import numpy as np
from scipy.optimize import fsolve
from scipy.special import roots_jacobi, beta as Beta

A = 0.25


def h1(t, B):
    return 1 + A * np.sin(t) ** 2 + B * np.sin(t) ** 4


def dh1(t, B):
    return 2 * A * np.sin(t) * np.cos(t) + 4 * B * np.sin(t) ** 3 * np.cos(t)


def gamma1(t, B):
    n = np.array([np.cos(t), np.sin(t)])
    nperp = np.array([-np.sin(t), np.cos(t)])
    return h1(t, B) * n + dh1(t, B) * nperp


def match(v):
    B, ts = v
    p = gamma1(ts, B)
    q = np.array([np.sin(ts), np.cos(ts)]) / h1(ts, B)
    return p - q


B, ts = fsolve(match, [-0.1, 0.7], xtol=1e-14)
print(f"A = {A}, solved B = {B:.12f}, theta* = {ts:.12f}, matching residual = {np.abs(match([B, ts])).max():.2e}")
# convexity of gamma_1: h1'' + h1 > 0 on [0, theta*]
tt = np.linspace(0, ts, 20001)
d2 = np.gradient(np.gradient(h1(tt, B), tt), tt)
print(f"min (h1'' + h1) on [0, theta*] = {(d2 + h1(tt, B))[5:-5].min():.4f} (> 0: gamma_1 convex)")

# quarter boundary from (1,0) to (0,1), ordered by angle
N = 40001
t1 = np.linspace(0, ts, N)
G1 = np.array([gamma1(t, B) for t in t1])
t2 = np.linspace(ts, 0, N)
G2 = np.array([[np.sin(t), np.cos(t)] for t in t2]) / h1(t2, B)[:, None]
Q = np.vstack([G1, G2[1:]])
ang = np.arctan2(Q[:, 1], Q[:, 0])
assert np.all(np.diff(ang) > -1e-13), "quarter boundary not star-shaped/ordered"
# full boundary (for support-function maximisation)
P = np.vstack([Q, Q[::-1] * [-1, 1], Q * [-1, -1], Q[::-1] * [1, -1]])
# convexity check of the full polygon: cross products of consecutive edges
E = np.diff(np.vstack([P, P[:1]]), axis=0)
cross = E[:-1, 0] * E[1:, 1] - E[:-1, 1] * E[1:, 0]
print(f"full meridian polygon convex (all turning cross products >= -1e-12): {np.all(cross > -1e-12)}")
# distance from the ellipse (here the unit circle, R = Z = 1)
r = np.hypot(Q[:, 0], Q[:, 1])
print(f"max | |x| - 1 | along the meridian = {np.abs(r - 1).max():.4f} (non-elliptic)")


def radial_elev(phi):
    """radial function at elevation phi in [0, pi/2] by interpolation in the angle (polygon ray intersection)."""
    i = np.searchsorted(ang, phi)
    i = np.clip(i, 1, len(ang) - 1)
    p0, p1 = Q[i - 1], Q[i]
    d = np.array([np.cos(phi), np.sin(phi)])
    # solve p0 + lam (p1 - p0) = rho d
    M = np.array([[d[0], -(p1 - p0)[0]], [d[1], -(p1 - p0)[1]]])
    rho, lam = np.linalg.solve(M, p0)
    return rho


def support(theta_from_x):
    d = np.array([np.cos(theta_from_x), np.sin(theta_from_x)])
    return (P @ d).max()


def u(s):  # radial function at angle arccos(s) from the axis = elevation arcsin(s)
    return radial_elev(np.arcsin(np.clip(s, 0, 1)))


def H(s):  # support function at normal angle arcsin(s) from the axis = angle arccos(s) from the x-axis
    return support(np.arccos(np.clip(s, 0, 1)))


svals = np.linspace(0, 1, 201)
U = np.array([u(s) for s in svals])
Hs = np.array([H(s) for s in svals])
print(f"1. planar Radon residual max |H u - 1| = {np.abs(Hs * U - 1).max():.2e}")


def mean_mn(f, n, m=200):
    """int_0^1 f(x) dm_n(x), dm_n proportional to (1-x^2)^((n-4)/2) dx, via Gauss-Jacobi on [-1,1] (even extension)."""
    a = (n - 4) / 2.0
    x, w = roots_jacobi(m, a, a)  # weight (1-x)^a (1+x)^a = (1-x^2)^a on [-1,1]
    vals = np.array([f(abs(xi)) for xi in x])
    return (w * vals).sum() / w.sum()


print("2. (BP5) residual of the body of revolution with this meridian (R = Z = 1, C = kappa_{n-1}):")
for n in [3, 4, 5, 6, 7, 8]:
    res = []
    for s in np.linspace(0, 1, 41):
        A_over_kappa = mean_mn(lambda x: u(s * x) ** (n - 1), n)
        res.append(H(s) * A_over_kappa - 1)
    res = np.array(res)
    print(f"   n = {n}: max |H A/C - 1| = {np.abs(res).max():.4e}")

print("3. comparison-principle sign test (R = 1): D_n(s) = int u(sx)^{n-1} dm_n - u(s) at running extrema of b")
sg = np.linspace(0.005, 1, 400)
bvals = np.array([(u(s) ** -2 - 1) / s ** 2 for s in sg])
for n in [3, 4, 6, 8]:
    nmax_ok = nmin_ok = nmax = nmin = 0
    run_max, run_min = -np.inf, np.inf
    for s, bb in zip(sg, bvals):
        D = mean_mn(lambda x: u(s * x) ** (n - 1), n) - u(s)
        if bb >= run_max:
            run_max = bb
            nmax += 1
            nmax_ok += (D > 0)
        if bb <= run_min:
            run_min = bb
            nmin += 1
            nmin_ok += (D < 0)
    print(f"   n = {n}: running maxima {nmax} (D > 0 at {nmax_ok}), running minima {nmin} (D < 0 at {nmin_ok})")
print(f"   b(s) on [0.005, 1]: min {bvals.min():.4f}, max {bvals.max():.4f}; support-line bound b >= -R^-2 = -1: "
      f"{bvals.min() >= -1}")

# Curated by Paata Ivanisvili
"""Lemma 2.4 / 2.5: harmonic measure facts. (i) density of C \\ J from p-d; (ii) monotonicity omega_{G_r} <= omega_{C\\J};
(iii) averaged density bounded uniformly in x (sup over x and y, with and without averaging = control);
(iv) half-disc harmonic measure <= C|z-x|/r; (v) sup over [p,q] of |H_{G_r}phi - H_G phi| -> 0 for a bounded non-decaying phi."""
import numpy as np
from scipy.integrate import quad
from comb import *

# (i)
def dens(d, L, s):
    if np.isinf(L):
        return np.sqrt(d) / ((s + d) * np.sqrt(s)) / np.pi
    return np.sqrt(d * (d + L)) / ((s + d) * np.sqrt(s * (L - s))) / np.pi
for d, L in ((.1, .3), (2., .5), (.7, 40.)):
    I = quad(lambda th: dens(d, L, L * np.sin(th) ** 2) * 2 * L * np.sin(th) * np.cos(th), 0, np.pi / 2)[0]
    # second check: conformal map of C\[0,L] to the outside of the disc, harmonic measure of [0,s0]
    s0 = .37 * L
    J = lambda z: (lambda w: w + np.sign(w) * np.sqrt(w * w - 1))((2 * z - L) / L)
    R = abs(J(-d))
    th0 = np.arccos((2 * s0 - L) / L)       # [0,s0] <-> angles th in (th0, 2pi-th0)
    pk = lambda th: (R * R - 1) / (R * R + 1 + 2 * R * np.cos(th)) / (2 * np.pi)   # start at -R
    m1 = 2 * quad(pk, th0, np.pi)[0]
    m2 = quad(lambda th: dens(d, L, L * np.sin(th) ** 2) * 2 * L * np.sin(th) * np.cos(th), 0, np.arcsin(np.sqrt(.37)))[0]
    print("(i) d,L", d, L, " total mass", I, "  measure of [0,.37L]: density", m2, " conformal", m1)

# p_G(x,y) for a finite union: harmonic measure density from Theta-type product formula is awkward; use u_{G'} differences:
# omega_G(x, .) density at y  = lim (u_{G u [y-e,y+e]} - u_G)(x) / int u over the small interval
def pG(G, x, y, e=2e-4):
    E = np.vstack([G, [y - e, y + e]]); E = E[np.argsort(E[:, 0])]
    C1, C0 = Comb(E), Comb(G)
    i = int(np.where(np.isclose(E[:, 0], y - e))[0][0])
    h = C1.h[i]
    return (C1.u(x) - C0.u(x)) / (np.pi * e * h / 2)
G = np.array([[0, 1.], [1.6, 2.4]])
worst = 9
for x in (.2, .9, 1.7, 2.3):
    for y in (1.25, 1.45, 1.1, 3.0, -.4):
        p = pG(G, x, y)
        for (l, r) in ((1., 1.6), (2.4, np.inf), (-np.inf, 0.)):
            if l < y < r:
                if x < l: b = dens(l - x, r - l, y - l)
                elif x > r: b = dens(x - r, r - l, r - y)
        worst = min(worst, b / p)
print("(ii) min of (density for C\\J)/(density for D_G) =", worst, "(must be >= 1)")

# (iii) one interval G=[0,1]: density of omega_{G_r}(x,.) at y>1+r exact
def p1(x, y, r):
    if y <= 1 + r: return 0.
    c, R = .5, .5 + r
    X, Y = (x - c) / R, (y - c) / R
    return np.sqrt((1 - X * X) / (Y * Y - 1)) / abs(Y - X) / np.pi / R
for rho in (.1, .02):
    sup = 0; single = 0
    for x in (0., .5, .9, 1.):
        for y in np.concatenate([1 + rho * np.array([1.001, 1.2, 1.5, 1.8, 1.999, 2.001, 2.2, 3.]), [2.]]):
            top = min(2 * rho, y - 1)
            v = quad(lambda q: p1(x, y, top - q * q) * 2 * q, 0, np.sqrt(max(top - rho, 0)))[0] / rho
            sup = max(sup, v); single = max(single, p1(x, y, 2 * rho))
    print("(iii) rho", rho, " sup of averaged density", sup, "= %.3f/rho" % (sup * rho), "  control, one r only (unbounded near the end point):", single)

# (iv)
m = 0
for z in np.exp(1j * np.linspace(1e-3, np.pi - 1e-3, 200)):
    for q in np.linspace(.01, .999, 100):
        w = q * z
        ang = np.angle((1 - w) / (-1 - w)) % (2 * np.pi)
        ang = min(ang, 2 * np.pi - ang)
        m = max(m, (2 - 2 * ang / np.pi) / q)
print("(iv) sup of harmonic measure of the half-circle / (|z-x|/r) =", m)

# (v)
phi = lambda y: 1 + np.sin(y) / 1.2
def H(x, r):
    f = lambda t: 0
    c, R = .5, .5 + r
    X = (x - c) / R
    s = 0
    for sg in (1, -1):   # Y = sg*cosh-type substitution Y = 1/cos(th)
        th = (np.arange(4000) + .5) / 4000 * np.pi / 2
        Y = sg / np.cos(th)
        dY = np.tan(th) / np.cos(th)
        s += np.sum(phi(c + R * Y) * np.sqrt(1 - X * X) / np.tan(th) / np.abs(Y - X) * dY) / np.pi * (np.pi / 2 / 4000)
    return s
xs = np.linspace(.0005, .9995, 60)
for r in (.1, .01, .001):
    print("(v) r", r, " sup|H_{G_r}phi-H_G phi| on G:", max(abs(H(x, r) - H(x, 0.)) for x in xs))

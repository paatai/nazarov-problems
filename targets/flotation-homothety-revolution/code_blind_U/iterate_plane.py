# Curated by Paata Ivanisvili
"""Sanity check (evidence only): iterate K -> B_delta(K) (rescaled to the same area) for unconditional planar bodies.

If there were an attracting unconditional fixed point other than an ellipse, the iteration could find it.
Printed: relative residual of the best fit h^2 = a cos^2 + b sin^2 (0 for ellipses) along the iteration.

Translations: B_delta(K+v) = B_delta(K)+v, and the rescaling multiplies v by 1/lambda > 1 in every step.  So rounding errors
that break the symmetry K = -K grow geometrically (mode "raw"); this has nothing to do with unconditional bodies.  In the mode
"sym" the exact symmetry of the class is restored in every step.
"""
import numpy as np

M = 720                                   # directions and boundary points
ang = np.arange(M) * 2 * np.pi / M
U = np.stack([np.cos(ang), np.sin(ang)], 1)


def buoyancy(P, dens, grid=3000):
    """boundary points x(u) of B_delta for the convex polygon P (counterclockwise), delta = dens*area"""
    out = np.empty((M, 2))
    for k in range(M):
        u = U[k]
        v = np.array([-u[1], u[0]])
        s, r = P @ u, P @ v
        i0, i1 = int(np.argmin(s)), int(np.argmax(s))
        n = len(s)
        c1 = np.arange(i0, i0 + (i1 - i0) % n + 1) % n
        c2 = np.arange(i1, i1 + (i0 - i1) % n + 1) % n
        g = 0.5 * (1 - np.cos(np.linspace(0, np.pi, grid)))
        g = s[i0] + (s[i1] - s[i0]) * g
        a = np.interp(g, s[c1], r[c1])
        b = np.interp(g, s[c2][::-1], r[c2][::-1])
        wd = np.abs(b - a)
        mid = 0.5 * (a + b)
        ds = np.diff(g)

        def cum(f):                        # integral of f from g[i] to the top
            c = 0.5 * (f[1:] + f[:-1]) * ds
            return np.concatenate([np.cumsum(c[::-1])[::-1], [0.0]])

        A, S, R = cum(wd), cum(wd * g), cum(wd * mid)
        d = dens * A[0]
        x_s = np.interp(-d, -A, S) / d
        x_r = np.interp(-d, -A, R) / d
        out[k] = x_s * u + x_r * v
    return out


def symmetrize(P):
    k = np.arange(M)
    a, b, c = P[(-k) % M], P[(M // 2 - k) % M], P[(k + M // 2) % M]
    return 0.25 * (P + a * [1, -1] + b * [-1, 1] - c)


def area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - y * np.roll(x, -1))


def residual(P):
    h2 = (P @ U.T).max(0) ** 2
    X = np.stack([U[:, 0] ** 2, U[:, 1] ** 2], 1)
    c, *_ = np.linalg.lstsq(X, h2, rcond=None)
    return np.max(np.abs(h2 - X @ c)) / np.max(h2), np.sqrt(c[1] / c[0])


def start(name):
    c, s = np.abs(np.cos(ang)), np.abs(np.sin(ang))
    if name == "p=8, axes 1:1.6":
        r = (c**8 + (s / 1.6) ** 8) ** (-1 / 8)
    elif name == "p=1.1":
        r = (c**1.1 + s**1.1) ** (-1 / 1.1)
    else:                                  # disc cut by the vertical strip |x| <= 0.6
        r = np.minimum(1.0, 0.6 / np.maximum(c, 1e-9))
    return r[:, None] * U


cases = [(nm, d, "sym") for nm in ("p=8, axes 1:1.6", "p=1.1", "disc cut by |x|<=0.6") for d in (0.05, 0.25, 0.5, 0.8)]
cases.append(("disc cut by |x|<=0.6", 0.8, "raw"))
for name, dens, mode in cases:
    P = start(name)
    A0 = area(P)
    rs = [residual(P)[0]]
    for it in range(12):
        P = buoyancy(P, dens)
        if mode == "sym":
            P = symmetrize(P)
        lam = np.sqrt(area(P) / A0)
        P /= lam
        rs.append(residual(P)[0])
    print(f"{name:22s} dens={dens:4.2f} {mode} lambda={lam:.4f} centre={np.abs(P.mean(0)).max():.0e} residual: " + " ".join(f"{x:.1e}" for x in rs[:1] + rs[1::2]) + f"  ratio of axes {residual(P)[1]:.4f}", flush=True)

"""Numerical test of the claim: two different origin-symmetric C^infinity star bodies of revolution in R^3
with equal perimeters of all central sections (draft of A. Vazquez Velasco, 13 December 2026, conclusion 1, n=3, k=2).

Boundary near the pole: h(r)(x,1), r=|x|^2<=R.  Body f: f'=-w (bump up), body g: g'=w*u (dent), f(R)=g(R)=1, same outside.
Step 1 solves for u from the reduced equation E_f=E_g (product integration, from the seam to the pole).
Step 2 measures the lengths of the section curves directly, from points in R^3 (chord sums, Richardson), without the reduced equation.
"""
import numpy as np
from scipy.interpolate import CubicSpline

R = 0.1
AMP = 0.5


def w(r):
    x = np.clip(r / R, 0, 1)
    out = np.zeros_like(x)
    m = x < 1
    out[m] = AMP * np.exp(-x[m] / (1 - x[m]))
    return out


def Q(s, r, z, p):
    a = z + 2 * (r - s) * p
    return 1.0 / (np.sqrt(a * a + 4 * (r - s) * (1 + s) * p * p) + a)


def solve(N):
    e = np.linspace(0, R, N + 1)
    mid = (e[:-1] + e[1:]) / 2
    d = R / N
    wf = w(mid)
    # f at the midpoints: 1 + int_r^R w
    ff = 1 + np.concatenate([np.cumsum((wf * d)[::-1])[::-1], [0]])
    fm = (ff[:-1] + ff[1:]) / 2
    p = np.zeros(N)
    gg = np.ones(N + 1)
    for i in range(N - 1, -1, -1):
        s = e[i]
        W = (2 / 3) * ((e[i + 1:] - s) ** 1.5 - (e[i:-1] - s) ** 1.5)
        Ef = np.sum(W * wf[i:] ** 2 * Q(s, mid[i:], fm[i:], -wf[i:]))
        gm = (gg[i + 1:-1] + gg[i + 2:]) / 2
        Eg = np.sum(W[1:] * p[i + 1:] ** 2 * Q(s, mid[i + 1:], gm, p[i + 1:]))
        rest = Ef - Eg
        if wf[i] < 1e-140:
            p[i] = wf[i]
        else:
            q = wf[i]
            for _ in range(60):
                z = gg[i + 1] - q * d / 2
                q = np.sqrt(max(rest, 0) / (W[0] * Q(s, mid[i], z, q)))
            p[i] = q
        gg[i] = gg[i + 1] - p[i] * d
    return e, mid, ff, gg, wf, p


def length(h, s, M):
    """length of the curve t -> h(s+t^2)(sqrt(s), t, 1), |t|<=sqrt(R-s), from points in R^3"""
    T = np.sqrt(R - s)
    t = T * np.sin(np.linspace(-np.pi / 2, np.pi / 2, M + 1))
    H = h(np.minimum(s + t * t, R))
    X = np.stack([H * np.sqrt(s), H * t, H], 1)
    return np.sqrt((np.diff(X, axis=0) ** 2).sum(1)).sum()


def rich(h, s):
    L1, L2, L3 = (length(h, s, m) for m in (4000, 8000, 16000))
    a, b = L2 + (L2 - L1) / 3, L3 + (L3 - L2) / 3
    return b + (b - a) / 15


prev = None
for N in (500, 1000, 2000, 4000):
    e, mid, ff, gg, wf, p = solve(N)
    f = CubicSpline(e, ff)
    g = CubicSpline(e, gg)
    g0 = CubicSpline(e, 2 - ff)          # the plain mirror image, u=1
    flat = lambda r: np.ones_like(r)
    print(f"N={N}: f(0)={ff[0]:.6f} g(0)={gg[0]:.6f}  u in [{np.min((p/np.maximum(wf,1e-300))[wf>1e-60]):.4f}, {np.max((p/np.maximum(wf,1e-300))[wf>1e-60]):.4f}]")
    worst = worst0 = 0
    for s in np.array([0, .05, .1, .2, .3, .4, .5, .6, .7]) * R:
        Lf, Lg, L0, Lflat = rich(f, s), rich(g, s), rich(g0, s), rich(flat, s)
        ex = Lf - Lflat
        a, b = (Lg - Lf) / ex, (L0 - Lf) / ex
        worst, worst0 = max(worst, abs(a)), max(worst0, abs(b))
        if N == 4000:
            print(f"   s/R={s/R:.2f}  excess of f over the flat cap {ex: .3e}   (L_g-L_f)/excess {a: .2e}   mirror image {b: .2e}")
    print(f"   largest relative difference: g {worst:.2e}, plain mirror image {worst0:.2e}")

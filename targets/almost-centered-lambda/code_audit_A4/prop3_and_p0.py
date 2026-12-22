# Curated by Paata Ivanisvili
# (A) Proposition 3(b) for the ball of R^3 and a fixed point with a KINK: F = min(1,1/|x|) (equilibrium potential), F^theta.
#     For radial non-increasing f the best centre is a = x - lam r x/|x|.  Printed: sup_{x,r} (A_r(F^theta)(a)/F^theta(x) - 1)/lam^2.
#     Prediction: bounded for fixed theta < 1; for theta = 1 of the order 1/lam.
# (B) lam = 0, dimensions 1 and 2 (interval, square): p_0 = infinity, i.e. the gain of M_0 is positive for every p.
#     For f = |x|^{-n/p} (the critical power), the pointwise factor sup_r A_r f(x)/f(x) is homogeneous of degree 0; the L^p gain of
#     truncations of f tends to the L^p mean of this factor over directions.  This is only an upper bound for the best constant.
import numpy as np
from scipy.integrate import quad

g, gw = np.polynomial.legendre.leggauss(40)


def ball_avg(th, a, r):                               # average of min(1,1/|y|)^th over B(a e, r) in R^3, a >= 0
    a = max(a, 1e-12)

    def shell(t):                                     # fraction (area) of the sphere |y| = t inside the ball, times 4 pi t^2
        if t <= r - a:
            return 4 * np.pi * t * t
        if t >= r + a or t <= a - r:
            return 0.0
        return np.pi * t * (r * r - (a - t) ** 2) / a
    pts = sorted({max(a - r, 0), abs(r - a), min(max(1.0, max(a - r, 0)), a + r), a + r})
    s = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        if hi > lo:
            t = (lo + hi) / 2 + (hi - lo) / 2 * g
            s += (hi - lo) / 2 * sum(w * shell(x) * min(1.0, 1 / x) ** th for x, w in zip(t, gw))
    return s / (4 / 3 * np.pi * r ** 3)


print("(A) check: theta=1, average over B(0,2) of min(1,1/|y|): %.6f, exact %.6f" % (ball_avg(1.0, 0, 2.0), (1 / 3 + 1.5) / (8 / 3)))
for th in (0.5, 0.8, 0.95, 1.0):
    row = []
    for lam in (0.1, 0.03, 0.01, 0.003):
        best = -1
        rs = np.concatenate([np.geomspace(1e-3, 3, 70), lam * np.geomspace(0.05, 40, 50)])
        for X in np.concatenate([1 + lam * np.linspace(-3, 6, 28), np.linspace(1.05, 4, 16)]):
            for rr in rs:
                r = rr * X
                best = max(best, ball_avg(th, abs(X - lam * r), r) / min(1.0, 1 / X) ** th - 1)
        row.append("lam=%.3f: %8.3f" % (lam, best / lam ** 2))
    print("(A) theta=%.2f  sup(M_lam(F^th)/F^th - 1)/lam^2:  " % th + "  ".join(row), flush=True)

print("(B) n=1, interval: factor sup_r A_r|x|^{-1/p}(1)")
for p in (2, 4, 8, 16, 64):
    al = 1 / p
    f = lambda r: ((1 + r) ** (1 - al) + np.sign(r - 1) * abs(r - 1) ** (1 - al)) / (2 * r * (1 - al))
    print("    p=%3d: %.5f" % (p, max(f(r) for r in np.linspace(0.02, 4, 4000))))
print("(B) n=2, square: L^p mean over directions of sup_r A_r|x|^{-2/p}(e)")
x1, w1 = np.polynomial.legendre.leggauss(24)
for p in (3, 4, 8, 16, 64):
    al, acc = 2 / p, []
    for phi in (np.arange(12) + 0.5) * np.pi / 48:
        e = np.array([np.cos(phi), np.sin(phi)])
        bst = 1.0
        for r in np.concatenate([np.linspace(0.05, 2, 60), [2.5, 3]]):
            tot = 0.0                                  # split at the origin and use polar-free graded panels
            def pan(lo, hi):
                br = [lo, hi] + ([0.0] + [s * max(-lo, hi) * 4.0 ** -k for k in range(1, 7) for s in (1, -1)] if lo < 0 < hi else [])
                br = sorted(b for b in br if lo <= b <= hi)
                return np.concatenate([(a + b) / 2 + (b - a) / 2 * x1 for a, b in zip(br[:-1], br[1:])]), np.concatenate([(b - a) / 2 * w1 for a, b in zip(br[:-1], br[1:])])
            X, WX = pan(e[0] - r, e[0] + r)
            Y, WY = pan(e[1] - r, e[1] + r)
            tot = WX @ (X[:, None] ** 2 + Y[None, :] ** 2) ** (-al / 2) @ WY / (4 * r * r)
            bst = max(bst, tot)
        acc.append(bst ** p)
    print("    p=%3d: %.5f" % (p, np.mean(acc) ** (1 / p)), flush=True)

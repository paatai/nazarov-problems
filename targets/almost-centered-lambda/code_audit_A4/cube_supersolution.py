# Curated by Paata Ivanisvili
# Is the case p > p_0(K) non-empty for the cube in R^3?  If |x|^{-beta} is in S_K (A_r F <= F for all r), then
# min(1,|x|^{-beta}) is a non-zero fixed point of M_0 in L^p, p > 3/beta, so p_0(cube) <= 3/beta < infinity.
# G(beta; e, s) = avg over e + s[-1,1]^3 of |y|^{-beta}, |e| = 1.  Needed: sup_{e,s} G <= 1.
# Also L(e,s) = avg of log|y| over e + s[-1,1]^3; L > 0 for all e, s means that small beta > 0 work.
# Floating point, evidence only.
import sys
import numpy as np

NG, LV = (8, 7) if 'fine' in sys.argv else (5, 5)

gx, gw = np.polynomial.legendre.leggauss(NG)


def panels(lo, hi):                                  # split at 0 and grade towards 0 (singularity of |y|^{-beta} at the origin)
    pts = {lo, hi}
    if lo < 0 < hi:
        pts.add(0.0)
    m = max(abs(lo), abs(hi))
    for k in range(0, LV):
        for t in (m * 3.0 ** -k, -m * 3.0 ** -k):
            if lo < t < hi:
                pts.add(t)
    p = sorted(pts)
    X = np.concatenate([(a + b) / 2 + (b - a) / 2 * gx for a, b in zip(p[:-1], p[1:])])
    W = np.concatenate([(b - a) / 2 * gw for a, b in zip(p[:-1], p[1:])])
    return X, W / (hi - lo)


def r2_grid(e, s):
    P = [panels(ei - s, ei + s) for ei in e]
    r2 = P[0][0][:, None, None] ** 2 + P[1][0][None, :, None] ** 2 + P[2][0][None, None, :] ** 2
    w = P[0][1][:, None, None] * P[1][1][None, :, None] * P[2][1][None, None, :]
    return r2, w


dirs = []
for a in np.linspace(0, 1, 5):
    for b in np.linspace(0, a, 1 + int(round(4 * a))):
        d = np.array([1.0, a, b])
        dirs.append(d / np.linalg.norm(d))
S = np.concatenate([np.linspace(0.1, 1.6, 16), np.array([2.0, 3, 6])])
betas = np.array([0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 1.0])
best = np.full(len(betas), -np.inf)
arg = [None] * len(betas)
Lmin = (np.inf, None)
for d in dirs:
    for s in S:
        r2, w = r2_grid(d, s)
        L = 0.5 * float((np.log(r2) * w).sum()) / min(1.0, s * s)
        if L < Lmin[0]:
            Lmin = (L, (np.round(d, 3), round(float(s), 3)))
        for i, b in enumerate(betas):
            g = float((r2 ** (-b / 2) * w).sum() - 1) / min(1.0, s * s)
            if g > best[i]:
                best[i], arg[i] = g, (np.round(d, 3), round(float(s), 3))
print("cube, n=3: min over (e,s) of avg log|e+sw| / min(1,s^2) = %.4f at %s   (> 0: |x|^{-beta} in S_K for small beta)" % Lmin)
for b, g, a in zip(betas, best, arg):
    print("beta=%.2f: max (G-1)/min(1,s^2) = %+.5f at e=%s s=%s  -> %s" % (b, g, a[0], a[1], "in S_K (numerically), p_0(cube) <= %.2f" % (3 / b) if g < 0 else "NOT in S_K"))

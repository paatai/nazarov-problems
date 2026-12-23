# Curated by Paata Ivanisvili
# Cube in R^3. (A) refined search for sup_{e,s} (avg_{e+sQ}|y|^{-beta} - 1)/min(1,s^2) near the worst direction and on random directions,
#     with two quadratures.  (B) f = (1+|x|^2)^{-alpha/2}, alpha < beta: sup (M_lam f/f - 1)/lam^2 over a finite set (a lower
#     approximation of the sup), centres shifted by -lam*r*sign(x).  Floating point, evidence only.
import numpy as np


def panels(lo, hi, NG, LV):
    gx, gw = np.polynomial.legendre.leggauss(NG)
    pts = {lo, hi}
    if lo < 0 < hi:
        pts.add(0.0)
        m = max(-lo, hi)
        pts |= {t for k in range(LV) for t in (m * 3.0 ** -k, -m * 3.0 ** -k) if lo < t < hi}
    p = sorted(pts)
    return (np.concatenate([(a + b) / 2 + (b - a) / 2 * gx for a, b in zip(p[:-1], p[1:])]),
            np.concatenate([(b - a) / 2 * gw for a, b in zip(p[:-1], p[1:])]) / (hi - lo))


def G(e, s, betas, NG=6, LV=6):
    P = [panels(x - s, x + s, NG, LV) for x in e]
    r2 = P[0][0][:, None, None] ** 2 + P[1][0][None, :, None] ** 2 + P[2][0][None, None, :] ** 2
    w = P[0][1][:, None, None] * P[1][1][None, :, None] * P[2][1][None, None, :]
    return np.array([(r2 ** (-b / 2) * w).sum() - 1 for b in betas]) / min(1.0, s * s)


betas = (0.5, 0.55, 0.6, 0.62, 0.64, 0.66)
rng = np.random.default_rng(1)
near = [np.array([1, 1, 1.0]) + t * rng.normal(size=3) for t in (0, .02, .05, .1, .1, .2, .2, .3)]
far = [np.sort(rng.uniform(0, 1, 3))[::-1] for _ in range(40)]
best = np.full(len(betas), -9.0)
arg = [None] * len(betas)
for e in near + far:
    e = e / np.linalg.norm(e)
    for s in (np.arange(0.44, 0.9, 0.02) if e.min() > 0.4 else np.concatenate([np.arange(0.1, 1.3, 0.06), [1.6, 2.5, 5]])):
        g = G(e, s, betas)
        for i in range(len(betas)):
            if g[i] > best[i]:
                best[i], arg[i] = g[i], (e, s)
for b, g, (e, s) in zip(betas, best, arg):
    print("(A) beta=%.2f: max %+.5f at e=%s s=%.2f; finer quadrature there %+.5f" % (b, g, np.round(e, 3), s, G(e, s, (b,), 9, 8)[0]))



def gpan(lo, hi, NG):                                 # panels graded towards the point of [lo,hi] nearest to 0, down to scale 1/2
    gx, gw = np.polynomial.legendre.leggauss(NG)
    c = min(max(0.0, lo), hi)
    pts = {lo, hi, c}
    h = 0.5
    while h < hi - lo:
        pts |= {t for t in (c + h, c - h) if lo < t < hi}
        h *= 2.5
    p = sorted(pts)
    return (np.concatenate([(a + b) / 2 + (b - a) / 2 * gx for a, b in zip(p[:-1], p[1:])]),
            np.concatenate([(b - a) / 2 * gw for a, b in zip(p[:-1], p[1:])]) / (hi - lo))


def ratio(x, r, lam, al, NG):
    a = x - lam * r * np.sign(x)
    P = [gpan(c - r, c + r, NG) for c in a]
    r2 = P[0][0][:, None, None] ** 2 + P[1][0][None, :, None] ** 2 + P[2][0][None, None, :] ** 2
    w = P[0][1][:, None, None] * P[1][1][None, :, None] * P[2][1][None, None, :]
    return ((1 + r2) ** (-al / 2) * w).sum() * (1 + x @ x) ** (al / 2) - 1


for al in (0.3, 0.5):
    for lam in (0.1, 0.03, 0.01, 0.003):
        b, wh = -1, None
        for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, .5, .2), (1, .7, .7)):
            d = np.array(d) / np.linalg.norm(d)
            for t in (0, .2, .4, .7, 1, 1.5, 2, 3, 5, 10, 30):
                x = t * d
                for rho in np.concatenate([lam * np.geomspace(.1, 30, 22), np.geomspace(.05, 3, 14)]):
                    v = ratio(x, rho * np.sqrt(1 + t * t), lam, al, 5)
                    if v > b:
                        b, wh = v, (x, rho * np.sqrt(1 + t * t), t, rho)
        fine = ratio(wh[0], wh[1], lam, al, 10)
        print("(B) cube, alpha=%.1f lam=%.3f: sup(M_lam f/f-1)/lam^2 >= %.4f (|x|=%.1f, r/<x>=%.3f); finer quadrature at that point %.4f" % (al, lam, b / lam ** 2, wh[2], wh[3], fine / lam ** 2), flush=True)

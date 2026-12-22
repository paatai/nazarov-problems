# Curated by Paata Ivanisvili
# Lemma 9.2: sup over (v, v_*) of  g E_sigma[ |xi'|^{-1} exp(-tau |v'|/(2|xi'|)) ] / K0(tau),
# K0(tau) = (1 + tau^{-1/2}) exp(-tau/4).  By scaling r = g/2 = 1.
# xi' = t is uniform on [m-1, m+1]; given t, v_perp' is uniform on the circle with
# centre q >= 0 (first axis) and radius r_t = sqrt(1-(t-m)^2).
import numpy as np

nth = 400
th = (np.arange(nth) + 0.5) * np.pi / nth


def value(tau, m, q):
    # t = m + cos(a), substitution resolves r_t; refine near t = 0 by a second substitution
    pts = []
    a = (np.arange(4000) + 0.5) * np.pi / 4000
    t = m + np.cos(a)
    w = np.sin(a) * np.pi / 4000
    # log-refined part near t = 0
    lo, hi = m - 1, m + 1
    tot = 0.0
    if lo < 0 < hi:
        cut = min(0.05, -lo, hi)
        mask = np.abs(t) > cut
        for sgn in (1, -1):
            u = np.linspace(np.log(1e-12), np.log(cut), 2001)
            um = 0.5 * (u[1:] + u[:-1])
            tt = sgn * np.exp(um)
            pts.append((tt, np.exp(um) * np.diff(u)))
        # boundary slices of the coarse grid near |t| = cut are neglected (relative size 1e-3)
        pts.append((t[mask], w[mask]))
    else:
        pts.append((t, w))
    for tt, ww in pts:
        rt = np.sqrt(np.maximum(1 - (tt - m) ** 2, 0))
        vp = np.sqrt((q + rt[:, None] * np.cos(th)[None, :]) ** 2 + (rt[:, None] * np.sin(th)[None, :]) ** 2)
        vabs = np.sqrt(vp**2 + tt[:, None] ** 2)
        with np.errstate(divide="ignore", over="ignore"):
            ex = np.exp(-tau * vabs / (2 * np.abs(tt)[:, None])).mean(axis=1) / np.abs(tt)
        tot += (ex * ww).sum()
    return tot  # g * (1/g) dt integral


for tau in (1e-4, 1e-3, 1e-2, 0.1, 0.5, 1, 3, 10, 30):
    best = (0, None)
    for m in np.concatenate([np.linspace(0, 1.2, 13), [0.95, 0.99, 0.999, 1.001, 1.01, 1.5, 2, 4, 10]]):
        for q in np.concatenate([[0.0, 0.01, 0.03], np.linspace(0.1, 1.2, 12), [2.0, 5.0]]):
            r = value(tau, m, q) / ((1 + tau**-0.5) * np.exp(-tau / 4))
            if r > best[0]:
                best = (r, (m, q))
    print(f"tau={tau:8.4g}  sup ratio ~ {best[0]:.3f}  at (m,q)={best[1]}")

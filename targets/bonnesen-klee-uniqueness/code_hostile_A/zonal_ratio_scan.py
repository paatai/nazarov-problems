"""Distribution of r = m_beta'(rho0)/beta'(rho0) at zeros rho0 of D = beta - m_beta in (0,1), for random even polynomials
beta of degree <= 2J (J = 3..8).  gamma > 0 (alpha_t continuous) needs r in (2/3, 1); r in (0, 2/3) gives gamma in (-1, 0)
(alpha_t integrable but unbounded, a not C^1); r < 0 or r > 1: no power-law start (gamma <= -1 or complex/none).
Run: nice -n 10 python3 zonal_ratio_scan.py"""
import numpy as np
from scipy.special import comb
c = np.array([comb(2 * n, n, exact=True) / 4.0**n for n in range(40)])
rr = np.linspace(1e-3, 1 - 1e-9, 4001)
def ev(b, y, mom=False, der=False):
    js = np.arange(1, len(b) + 1); w = b * (c[js] if mom else 1)
    if der:
        return np.sum(w * 2 * js * np.asarray(y)[..., None]**(2 * js - 1), -1)
    return np.sum(w * np.asarray(y)[..., None]**(2 * js), -1)
rng = np.random.default_rng(1)
for J in (3, 4, 5, 6, 8):
    allr, lastr = [], []
    for _ in range(20000):
        b = rng.normal(size=J) / np.arange(1, J + 1)**0.5
        D = ev(b, rr) - ev(b, rr, mom=True)
        idx = np.where(np.sign(D[1:]) != np.sign(D[:-1]))[0]
        for k, i in enumerate(idx):
            lo, hi = rr[i], rr[i + 1]
            f = lambda y: ev(b, y) - ev(b, y, mom=True)
            for _ in range(50):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if np.sign(f(mid)) == np.sign(f(lo)) else (lo, mid)
            r0 = (lo + hi) / 2
            r = ev(b, r0, mom=True, der=True) / ev(b, r0, der=True)
            allr.append(r)
            if k == len(idx) - 1:
                lastr.append(r)
    allr, lastr = np.array(allr), np.array(lastr)
    fr = lambda a, lo, hi: np.mean((a > lo) & (a < hi)) if len(a) else np.nan
    print(f"J={J}: zeros {len(allr)}; share with r in (2/3,1): all zeros {fr(allr, 2/3, 1):.4f}, largest zero {fr(lastr, 2/3, 1):.4f}; "
          f"r in (0,2/3): all {fr(allr, 0, 2/3):.3f}, largest {fr(lastr, 0, 2/3):.3f}; max r at largest zero (r<1): "
          f"{np.max(lastr[lastr < 1]) if np.any(lastr < 1) else np.nan:.4f}; quantiles of r at largest zero: "
          f"{np.round(np.quantile(lastr, [0.05, 0.5, 0.95]), 3)}")

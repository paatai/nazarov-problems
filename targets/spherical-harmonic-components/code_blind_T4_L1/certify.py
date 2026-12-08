"""Numerical (floating point, NOT rigorous) evaluation of the octagon criterion of the proof for
g = Yhat^m - delta*Yhat^n + eps*Yhat^k,  n = 4 s k, m = n/2, s odd.
Row-wise sufficient conditions exactly as in the proof (with actual function values instead of the
analytic lower bounds).  Prints the certified number of components versus the EJN count m(m+1)."""
import sys
import numpy as np
from legendre_log import logP

LOG2 = np.log(2.0)


def zeros_in(n, j, a, b, npts):
    th = np.linspace(a, b, npts)
    sg, _ = logP(n, j, th)
    idx = np.where(sg[:-1] * sg[1:] < 0)[0]
    lo, hi = th[idx].copy(), th[idx + 1].copy()
    slo = sg[idx]
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        sm, _ = logP(n, j, mid)
        left = sm == slo
        lo = np.where(left, mid, lo)
        hi = np.where(left, hi, mid)
    return 0.5 * (lo + hi)


def logmax(n, j):
    nu = n + 0.5
    tt = np.arcsin(min(np.sqrt(j * j - 0.25) / nu, 1.0))
    th = np.concatenate([np.linspace(max(tt - 0.05, 1e-3), min(tt + 0.4, np.pi / 2), 20000),
                         np.linspace(1e-3, np.pi / 2, 4000)])
    _, lp = logP(n, j, th)
    return np.max(lp), tt


def run(n, s=7, skip_list=(0, 1, 2, 3, 5, 8)):
    assert n % (4 * s) == 0
    m, k = n // 2, n // (4 * s)
    nu = n + 0.5
    lMm, ttm = logmax(n, m)
    lMk, ttk = logmax(n, k)
    lPm = lambda th: logP(n, m, th)[1] - lMm      # log |Phat_m|
    lPk = lambda th: logP(n, k, th)[1] - lMk
    # band zeros in (ttm, pi/2]; P_n^m even about pi/2 (n-m even), pi/2 not a zero
    zb = zeros_in(n, m, ttm, np.pi / 2, 40 * m + 2000)
    zb = np.concatenate([zb, np.pi - zb[::-1]])
    assert len(zb) == n - m, (len(zb), n - m)
    Am = 2 / np.pi * np.sqrt(np.sin(ttm))
    delta = Am * np.sin(np.pi / 4) * np.sin(np.pi / 8) / (4 * nu)
    # band rows: row i = (zb[i], zb[i+1]); octagon uses quarter points of neighbouring rows
    nb = len(zb) - 1
    band_ok = np.zeros(nb, bool)
    theta_top = np.full(nb, np.nan)
    for i in range(1, nb - 1):
        a, b = zb[i], zb[i + 1]
        tq_top = a - (a - zb[i - 1]) / 4
        tq_bot = b + (zb[i + 2] - b) / 4
        side = np.linspace(a + (b - a) / 4, b - (b - a) / 4, 9)
        lv_tb = lPm(np.array([tq_top, tq_bot]))
        lv_side = lPm(side)
        thr = np.log(np.sin(np.pi / 8)) + np.minimum(lv_tb.min(), lv_side.min() + np.log(np.sin(np.pi / 4) / np.sin(np.pi / 4)))
        band_ok[i] = (np.exp(thr) > 2 * delta)          # delta + eps < 2 delta
        theta_top[i] = min(tq_top, np.pi - tq_bot)
    # cap zeros of P_n^k between ttk and ttm
    zc = zeros_in(n, k, ttk, ttm, 200000)
    res = []
    for skip in skip_list:
        # count band rows symmetric: drop 'skip' extra rows at each edge
        idx = np.where(band_ok)[0]
        idx = idx[(idx >= idx.min() + skip) & (idx <= idx.max() - skip)]
        nrows_band = len(idx)
        thB = np.nanmin(theta_top[idx])
        # band segment condition: eps < delta sin^n(thB)/sqrt2  -> choose eps = delta sin^n(thB)/2
        leps = np.log(delta) + n * np.log(np.sin(thB)) - LOG2
        ncap = 0
        good = []
        for i in range(1, len(zc) - 2):
            a, b = zc[i], zc[i + 1]
            tq_top = a - (a - zc[i - 1]) / 4
            tq_bot = b + (zc[i + 2] - b) / 4
            side = np.linspace(a + (b - a) / 4, b - (b - a) / 4, 9)
            pts = np.concatenate([[tq_top, tq_bot], side])
            lk = lPk(pts)
            lm = lPm(pts)
            lG = np.logaddexp(lm, np.log(delta) + n * np.log(np.sin(pts)))
            lB = leps + lk + np.log(np.sin(np.pi / 4)) + np.log(np.sin(np.pi / (16 * s)))
            # top/bottom pointwise, side: min B vs max G
            ok = (lB[0] > lG[0]) and (lB[1] > lG[1]) and (lB[2:].min() > lG[2:].max())
            good.append(ok)
        good = np.array(good)
        ncap = int(good.sum())
        Ncert = m * nrows_band + 2 * k * ncap
        res.append((skip, nrows_band, ncap, Ncert))
    ejn = m * (m + 1)
    print(f"n={n} m={m} k={k}  theta_t^m={ttm:.5f} theta_t^k={ttk:.5f}  band rows total={nb} ok={band_ok.sum()}  cap zeros={len(zc)}")
    for skip, nr, nc, N in res:
        print(f"   skip={skip}: band rows {nr}, cap rows/cap {nc}, N_cert={N}, N_cert-m(m+1)={N-ejn}, N_cert/n^2={N/n**2:.6f}, (N_cert-n^2/4)/n^2={(N-n*n/4)/n**2:.6f}")
    return res


if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]]:
        run(n)

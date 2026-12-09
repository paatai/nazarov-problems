"""Constructor E, evidence only (float64): hypothesis (Mon) of Proposition E11.

For each body: drift a(t) of tau = sigma^2 in the Koenigs-Fatou time t of chi (as in drift_svd_E.py),
window W = {a > frac * a_max}; reports the sign changes of a'(t) on W, the monotone stretches
with |a'| > eta * max|a'| (eta = 0.02), and compares their lengths with 2 + 3 a_max.
Usage: OMP_NUM_THREADS=2 python mon_check_E.py frac coeffs1.txt [coeffs2.txt ...]
"""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from dynamics_E import load, Body, deriv, koenigs

frac = float(sys.argv[1])
for fn in sys.argv[2:]:
    B = Body(load(fn))
    lam = deriv(B.chi, np.array([0.0]))[0]
    xs = np.linspace(0, np.pi / 2, 6001)[1:-1]
    xs = xs[(xs > 2e-3) & (xs < np.pi / 2 - 2e-3)]
    t = koenigs(B, 0.0, lam, xs)
    a = koenigs(B, 0.0, lam, B.tau(xs)) - t
    o = np.argsort(t)
    t, a = t[o], a[o]
    asp = CubicSpline(t, a)
    amax = a.max()
    inW = t[a > frac * amax]
    Ta, Tb = inW.min(), inW.max()
    tw = np.linspace(Ta, Tb, 200001)
    da = asp(tw, 1)
    sgn = np.sign(da)
    changes = tw[1:][sgn[1:] != sgn[:-1]]
    eta = 0.02 * np.abs(da).max()
    print(f"# {fn}: delta={B.c[2]}, W=[{Ta:.3f},{Tb:.3f}], a_max={amax:.5f}, 2+3a_max={2 + 3 * amax:.3f}")
    print(f"  sign changes of a' on W: {len(changes)} at t = {np.round(changes, 3).tolist()}")
    for s in (+1, -1):
        good = s * da > eta
        idx = np.flatnonzero(np.diff(np.r_[0, good.astype(int), 0]))
        runs = [(tw[i], tw[j - 1]) for i, j in zip(idx[::2], idx[1::2])]
        best = max(runs, key=lambda r: r[1] - r[0]) if runs else (np.nan, np.nan)
        print(f"  longest stretch with {'+' if s > 0 else '-'}a' > 0.02 max|a'|: [{best[0]:.3f},{best[1]:.3f}]"
              f"  length {best[1] - best[0]:.3f};  min |a'| there = {np.abs(da[(tw >= best[0]) & (tw <= best[1])]).min():.3e}")

"""Degenerate good pairs (Delta'(0)=0) and the arithmetic lemma for integer s.

Delta'(0) = psi(3/2)+psi((d+1)/2)-psi(s/2)-psi((d-s)/2).
(1) exact arithmetic: Delta'(0) != 0 for all integers 1<s<d<=DMAX  (psi at half-integers = -gamma [-2log2] + rational);
(2) Delta'''(0) = -int u^2 w(u) du > 0 at the zeros s*(d) of Delta'(0);  w has exactly one sign change;
(3) at s*(d): theta_l in (0,pi) on a grid (the pair is good) and b_0(tau) ~ const tau^4.
"""
from fractions import Fraction as Fr
import numpy as np
from scipy.special import digamma, polygamma
from scipy.optimize import brentq
from check_good_pairs import good, theta, k, D0

DMAX = 160
H = [Fr(0)]; O = [Fr(0)]
for j in range(1, DMAX + 5):
    H.append(H[-1] + Fr(1, j)); O.append(O[-1] + Fr(1, 2 * j - 1))
def psi2(m):            # psi(m/2) = -gamma + a*log2 + q ; returns (a,q)
    return (0, H[m // 2 - 1]) if m % 2 == 0 else (-2, 2 * O[(m - 1) // 2])
mn = (9, None)
for d in range(3, DMAX + 1):
    for s in range(2, d):
        a = [psi2(3), psi2(d + 1), psi2(s), psi2(d - s)]
        la = a[0][0] + a[1][0] - a[2][0] - a[3][0]; q = a[0][1] + a[1][1] - a[2][1] - a[3][1]
        assert not (la == 0 and q == 0), (s, d)
        v = abs(la * np.log(2) + float(q))
        if v < mn[0]: mn = (v, (s, d))
print("no integer pair 1<s<d<=%d has Delta'(0)=0; smallest |Delta'(0)| = %.3e at (s,d)=%s" % (DMAX, *mn))

for d in [12, 13, 15, 20, 40, 100]:
    s = brentq(lambda x: D0(x, d), 3, d / 2, xtol=1e-14, rtol=1e-14)
    D3 = -polygamma(2, 1.5) - polygamma(2, (d + 1) / 2) + polygamma(2, s / 2) + polygamma(2, (d - s) / 2)
    u = np.linspace(1e-6, 60, 600001)
    w = (np.exp(-s * u / 2) + np.exp(-(d - s) * u / 2) - np.exp(-1.5 * u) - np.exp(-(d + 1) * u / 2)) / (1 - np.exp(-u))
    D3i = -np.trapezoid(u ** 2 * w, u); sc = int(np.sum(np.diff(np.sign(w[w != 0])) != 0))
    r = [float(tt * k(0, np.array([tt]), s, d)[0].imag / tt ** 4 / abs(k(0, np.array([1e-3]), s, d)[0])) for tt in (.05, .1, .2)]
    print(f"d={d} s*={s:.8f} D'''(0)={D3:.6f} (integral {D3i:.6f}), sign changes of w: {sc}, good on grid: {good(s, d, 30)}, tau Im k_0/(tau^4 |k_0(0)|) at .05,.1,.2: {np.round(r,5)}  (D'''/48={D3/48:.5f})")

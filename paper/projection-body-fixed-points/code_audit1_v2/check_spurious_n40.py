"""psi(0) of the spurious solution of the n = 40 Newton search, at n and at 2n (paper audit 1, version 2).

Repeats the search loop of ../code/newton_search.py (n = 40, 200 starts, seed 1) with its own discretization class,
and for every nonconstant solution prints psi(0), psi(1) at n and after re-solving at 2n, and where the sup-norm
difference max |psi_2n - psi_n| on the grid of the script is attained (that difference is the stored "diff_n_2n").

Run: python3 -B check_spurious_n40.py
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np  # noqa: E402
from numpy.polynomial import chebyshev as C  # noqa: E402
from newton_search import Disc, fit  # noqa: E402

n, nstarts, seed = 40, 200, 1
rng = np.random.default_rng(seed)
D = Disc(n=n)
D2 = Disc(n=2 * n)
tt = np.linspace(0, 1, 401)
for i in range(nstarts):
    amp = [0.2, 0.5, 1.0, 2.0][i % 4]
    deg = 1 + (i // 4) % 6
    a = rng.normal(0, amp, deg + 1)
    c0 = fit(n, lambda t: np.exp(C.chebval(2 * t - 1, a)))
    c, nr, it, ok = D.newton(c0)
    if not ok:
        continue
    vals = C.chebval(2 * tt - 1, c)
    if np.max(np.abs(vals - 1)) < 1e-8 or np.max(np.abs(vals)) < 1e-8:
        continue
    c2 = np.zeros(2 * n)
    c2[:n] = c
    c2, nr2, it2, ok2 = D2.newton(c2)
    vals2 = C.chebval(2 * tt - 1, c2)
    j = int(np.argmax(np.abs(vals2 - vals)))
    p0, p0b = C.chebval(-1.0, c), C.chebval(-1.0, c2)
    if abs(p0 - 5.07) > 0.01:
        print(f"start {i}: n=40 psi(0)={p0:.6f} psi(1)={C.chebval(1.0, c):.4f} | n=80 psi(0)={p0b:.6f} "
              f"psi(1)={C.chebval(1.0, c2):.4f} | change of psi(0) {p0b - p0:+.4f}; sup-change {np.max(np.abs(vals2 - vals)):.4f} "
              f"at t={tt[j]:.4f}; converged at 2n: {ok2}")

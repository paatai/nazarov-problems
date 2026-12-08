"""Paper audit 1: the gluing scale of Section 6 (two Chebyshev blocks of size n at distance D).

eta(D) = max_l sum_k |X_{kl}(D)|, X_{kl}(D) the cross term (5.3) of the blocks e_0 U_k and e_D U_l.
D_* = smallest D such that eta(D') <= 1/2 for all scanned D' >= D (scan window below, step h).
For two blocks the estimate in the proof of Theorem C gives eta(D) <= K_W n^2 (n+1) (3D/2)^(-3/2),
which is <= 1/2 for D >= Dg = (2/3)(2 K_W n^2 (n+1))^(2/3); the scan window always extends past Dg.
Run:  OMP_NUM_THREADS=1 nice -n 10 python3 audit1_gluing_scale.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import time
import numpy as np
from scipy import special

OUT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit1_gluing_scale_output.txt"), "w")


def say(s=""):
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


def eta_many(n, Ds):
    """Column-sum norm of the cross block for each D in Ds (vectorised over D)."""
    Ds = np.asarray(Ds, float)
    Lam = 1.5 * Ds
    nus = np.arange(1, 2 * n)
    J = special.jv(nus[None, :], Lam[:, None])
    k = np.arange(n)
    K, L = np.meshgrid(k, k, indexing="ij")
    d = np.abs(K - L)
    mu = np.minimum(K, L)
    absX = np.zeros((Ds.size, n, n))
    for dd in range(n):
        jmax = n - 1 - dd
        m = dd + 2 * np.arange(jmax + 1)
        terms = (1j ** m)[None, :] * (m + 1)[None, :] * J[:, m]
        S = np.cumsum(terms, axis=1)
        mask = d == dd
        absX[:, mask] = np.abs(S[:, mu[mask]])
    absX *= (2 / Lam)[:, None, None]
    return absX.sum(axis=1).max(axis=1)


say("Section 6: eta(n) and D_*/n^2 for two Chebyshev blocks (column-sum criterion eta <= 1/2)")
say("paper (n=2,4,8,16,32): eta(n) = 1.040 1.498 1.995 2.751 3.714; D_*/n^2 = 0.905 0.841 0.733 0.707 0.691")
KW = np.sqrt(2 / np.pi) * (4 / 3) ** 0.25
for n in [2, 4, 8, 16, 32, 64, 128]:
    t0 = time.time()
    Dg = (2 / 3) * (2 * KW * n * n * (n + 1)) ** (2 / 3)
    if n <= 32:
        lo, hi, h = 0.05, 3.0 * n * n, 0.02
    elif n == 64:
        lo, hi, h = 0.25 * n * n, 1.5 * n * n, 0.1
    else:
        lo, hi, h = 0.25 * n * n, 1.2 * n * n, 0.25
    assert hi > Dg
    Ds = np.arange(lo, hi, h)
    etas = np.concatenate([eta_many(n, Ds[i:i + 1000]) for i in range(0, Ds.size, 1000)])
    above = np.nonzero(etas > 0.5)[0]
    Dstar = Ds[above[-1] + 1] if above.size else Ds[0]
    step = f"step {h}"
    if n <= 64:
        loc = np.arange(Dstar - 4 * h, Dstar + h, 0.001)
        eloc = eta_many(n, loc)
        Dstar = loc[np.nonzero(eloc > 0.5)[0][-1] + 1]
        step += ", refined to 0.001 near D_*"
    eta_n = eta_many(n, [float(n)])[0]
    say(f"  n={n:<4} eta(D=n) = {eta_n:.3f}   D_* = {Dstar:.2f} = {Dstar / n ** 2:.3f} n^2   "
        f"(window [{lo / n ** 2:.2f}, {hi / n ** 2:.2f}] n^2, {step}; Dg = {Dg / n ** 2:.3f} n^2; "
        f"eta > 1/2 at the window start: {bool(etas[0] > 0.5)})   ({time.time() - t0:.0f}s)")
say("done")
OUT.close()

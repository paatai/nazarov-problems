"""Best coefficients on the two-block sets Lambda_M^{1/2} = {0,...,M-1} U {M+1/2,...,2M-1/2}, N = 2M (Section 6.5).

Alternating cone program (core.best_coeffs) from three kinds of start:
  * common phase, b = 1, as in families.py;
  * translated window: for the common-phase optimum f, the coefficients a_j e(alpha lam_j) give f(t + alpha), with
    the same W(a); alpha in [0, 2) is chosen to minimise int_{I+alpha}|f| (f is 2-periodic), and b_j = e(alpha lam_j);
  * random phases.
Every value is recomputed with core.l1norm_graded.  The best configuration is written to configs/twoblock_N{N}.txt,
and r_N is its ratio to the value for {0,...,N-1} (configs/int_N{N}.txt).

usage: OMP_NUM_THREADS=1 python3 -u two_block.py 16 32 64 128 > two_block.txt
"""
import os
import sys
import time

import numpy as np

from core import best_coeffs, evalp, l1norm_graded, mps_sum

HERE = os.path.dirname(os.path.abspath(__file__))
RANDOM_STARTS = {16: 6, 32: 6, 64: 2, 128: 1}


def two_block(N):
    M = N // 2
    return np.concatenate([np.arange(M, dtype=float), M + 0.5 + np.arange(M, dtype=float)])


def rho(lam, a):
    return l1norm_graded(lam, a) / mps_sum(a)


def best_shift(lam, a):
    span = lam.max() - lam.min()
    n = int(128 * span) + 1024
    t = np.linspace(-0.5, 2.5, 3 * n + 1)
    v = np.concatenate([np.abs(evalp(lam, a, t[s:s + 8192])) for s in range(0, len(t), 8192)])
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (v[1:] + v[:-1]) * (t[1] - t[0]))])
    J = cum[n:3 * n + 1] - cum[:2 * n + 1]
    k = int(np.argmin(J))
    return t[k] + 0.5


if __name__ == "__main__":
    for N in [int(x) for x in sys.argv[1:]]:
        lam = two_block(N)
        d = np.loadtxt(os.path.join(HERE, "configs", f"int_N{N}.txt"), ndmin=2)
        r_int = rho(d[:, 0], d[:, 1] + 1j * d[:, 2])
        rng = np.random.default_rng(N)
        t0 = time.time()
        _, a_c = best_coeffs(lam)
        results = [("common phase", rho(lam, a_c), a_c)]
        alpha = best_shift(lam, a_c)
        a_s = a_c * np.exp(2j * np.pi * alpha * lam)
        results.append((f"translate alpha={alpha:.4f}, before polishing", rho(lam, a_s), a_s))
        _, a = best_coeffs(lam, b0=a_s / np.abs(a_s))
        results.append((f"translate alpha={alpha:.4f}, polished", rho(lam, a), a))
        for k in range(RANDOM_STARTS.get(N, 1)):
            _, a = best_coeffs(lam, b0=np.exp(2j * np.pi * rng.random(N)))
            results.append((f"random phases #{k + 1}", rho(lam, a), a))
        for name, r, _ in results:
            print(f"N={N:4d}  {name:42s} rho={r:.12f}  r_N={r / r_int:.6f}", flush=True)
        name, r, a = min(results, key=lambda z: z[1])
        a = a / mps_sum(a)
        hdr = f"N={N} two-block set Lambda_{N // 2}^(1/2), start: {name}, rho={r:.12f}\nlambda  Re(a)  Im(a)"
        np.savetxt(os.path.join(HERE, "configs", f"twoblock_N{N}.txt"), np.column_stack([lam, a.real, a.imag]),
                   fmt="%.12f", header=hdr)
        steps = np.angle(a[1:] / a[:-1]) / np.pi
        print(f"N={N:4d}  best: {name}; rho={r:.12f}, integers {r_int:.12f}, r_N={r / r_int:.6f}; "
              f"median phase step {np.median(steps):+.3f} pi per index  ({time.time() - t0:.0f}s)\n", flush=True)

"""DP26 weight (arXiv:2611.29784, Sec. 3) with constant bias a, untruncated, as a self-similar weight (ifs_testing.py).

With b -> b + B a congruence by S_B = [[1,0],[-B,1]] and p, q scalings a congruence by diag(p^-1/2, q^1/2), the weight on
a continuing grandchild is A_w^T (canonical weight) A_w with, independently of the level,
    A_w = [[ (2s)^-1/2, 0 ], [ -w sqrt(N) sqrt(2s(1+w a)), sqrt(2s(1+w a)) ]],   w = -1 (K1 = [1/4,1/2)), +1 (K2 = [3/4,1)),
and the exiting grandchildren carry the constant weights  p_e = 2/N, q_e = 2(1+w a)/N, b_e = w sqrt(N)  (canonical frame).
Output: [W]^dy and the exact local testing constants of L_S (S = all continuing intervals) for growing N.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ifs_testing import analyse


def dp26_ifs(N, a):
    s = 1 - 1 / N
    A, G = [], []
    for w in (-1.0, 1.0):
        t = np.sqrt(2 * s * (1 + w * a))
        A.append(np.array([[1 / np.sqrt(2 * s), 0.0], [-w * np.sqrt(N) * t, t]]))
        pe, qe, be = 2 / N, 2 * (1 + w * a) / N, w * np.sqrt(N)
        We = np.array([[1 / pe + qe * be ** 2, -qe * be], [-qe * be, qe]])
        G.append((We, np.linalg.inv(We)))
    return A[0], A[1], G[0], G[1]


if __name__ == "__main__":
    for a in (0.0, 0.1, 0.25):
        print(f"bias a={a}")
        for N in (6, 10, 18, 30, 100, 300, 1000, 3000, 10000, 30000):
            r = analyse(*dp26_ifs(N, a))
            if r is None:
                print(f"  N={N}: not integrable"); continue
            q = r['a2']
            print(f"  N={N:6d} [W]^dy={q:10.3f} ([W]/N={q/N:.3f})  T_W/[W]={r['TW']/q:.4f}  T_V/[W]={r['TV']/q:.4f}  "
                  f"cross_W/[W]^2={r['ZW']/q**2:+.4f} cross_V/[W]^2={r['ZV']/q**2:+.4f}  rho=({r['rhoW']:.5f},{r['rhoV']:.5f})", flush=True)

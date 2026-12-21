"""Sign of the real covariance for even d (positive association, Section 14.3).

Same toric family as toric_cp1.py: X = CP^1, L = O(1), phi(z) = log(1+|z|^2) + b|z|^2/(1+|z|^2), |b| < 1 (b = 0 is Fubini-Study).
For even d the value of a real section at the unit vector (cos th, sin th) is a well-defined function on RP^1, and its covariance is
    K(th, th') = sum_k a_k (cos th cos th')^(d-k) (sin th sin th')^k,   a_k = 1/||z^k||^2.
Pitt's theorem (association) needs K >= 0 everywhere; a negative value at one pair rules association out (association forces
nonnegative covariances).  For b = 0, K = cos(th - th')^d >= 0.
Reports min r = K/sqrt(K(th,th)K(th',th')) over a grid, and the cancellation ratio |K|/sum|terms| at the minimiser (the sign is reliable
when this ratio is far above 1e-12).
Run: nice -n 10 python3 pitt_sign.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from toric_cp1 import log_norms


def scan(d, b, n1=181, n2=721):
    la = -log_norms(d, b)
    la -= la.max()
    a = np.exp(la)
    k = np.arange(d + 1)
    th1 = np.linspace(0.0, np.pi, n1, endpoint=False) + 1e-3
    th2 = np.linspace(0.0, np.pi, n2, endpoint=False) + 2e-3

    def feats(th):
        c, s = np.cos(th), np.sin(th)
        return c[:, None] ** (d - k)[None, :] * s[:, None] ** k[None, :]

    F1, F2 = feats(th1), feats(th2)
    K = (F1 * a) @ F2.T
    S = (np.abs(F1) * a) @ np.abs(F2).T
    v1 = (F1 * F1 * a).sum(1)
    v2 = (F2 * F2 * a).sum(1)
    r = K / np.sqrt(v1[:, None] * v2[None, :])
    i, j = np.unravel_index(np.argmin(r), r.shape)
    return r[i, j], th1[i], th2[j], abs(K[i, j]) / S[i, j]


def main():
    lines = ["b d min_r theta theta' |K|/sum|terms|"]
    for b in (0.0, 0.5, 0.9, -0.9):
        for d in (8, 16, 32, 64):
            mr, t1, t2, canc = scan(d, b)
            lines.append("%.2f %d %.6e %.4f %.4f %.3e" % (b, d, mr, t1, t2, canc))
            print(lines[-1], flush=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pitt_sign_out.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

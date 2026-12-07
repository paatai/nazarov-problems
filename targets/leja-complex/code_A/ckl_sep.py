"""Test of the separated complex Key Lemma (CKL_sep):
  y_0 = 0; y_1..y_{q-1} mutually 1-separated, 1 <= |y_j| <= D; y_q with |y_q| <= D.   Is I_tau(y) <= C D^A ?
Point sets: square-lattice points in the annulus 1 <= |z| <= D (q-1 of them); we optimise the ORDER (and y_q)
by swap annealing to maximise log I_tau.  If log I grew like (number of points) ~ D^2, CKL_sep would fail.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from ikey import log_I

np.seterr(divide="ignore")


def lattice_annulus(D):
    r = int(np.ceil(D))
    P = [complex(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1) if 1 <= abs(complex(a, b)) <= D]
    return np.array(P)


def anneal_order(P, tau, iters, rng, T0=1.0):
    q = len(P) + 1
    best_overall = -np.inf
    perm = rng.permutation(len(P))
    yq = P[perm[-1]] * 0.5 + 0.25j  # y_q: free point (not a lattice point)
    def val(pm, yq):
        return log_I(np.concatenate([[0], P[pm], [yq]]), tau)
    cur = val(perm, yq)
    best = cur
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-3
        pm = perm.copy()
        nyq = yq
        if rng.random() < 0.85:
            i, j = rng.integers(0, len(P), 2)
            pm[i], pm[j] = pm[j], pm[i]
        else:
            nyq = yq + 0.3 * (rng.normal() + 1j * rng.normal())
            if abs(nyq) > D_glob or abs(nyq) < 1e-3:
                continue
        v = val(pm, nyq)
        if not np.isfinite(v):
            continue
        if v > cur or rng.random() < np.exp((v - cur) / T):
            perm, yq, cur = pm, nyq, v
            best = max(best, v)
    return best, q


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    for tau in (1.0, 0.5):
        for D in (2.0, 3.0, 4.0, 6.0, 8.0):
            D_glob = D
            P = lattice_annulus(D)
            b = max(anneal_order(P, tau, 8000 if D < 6 else 4000, rng)[0] for _ in range(2))
            print("tau=%.1f D=%.0f  #points=%3d  max log I=%.3f  log I/log D=%.2f  log I/#points=%.3f"
                  % (tau, D, len(P), b, b / np.log(D), b / len(P)), flush=True)

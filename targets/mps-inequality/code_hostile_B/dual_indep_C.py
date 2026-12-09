"""Hostile audit B: Theorem C dual (top run, global ranks a + r_B, no cutoffs) against OFF-COSET points packed below.

Lower points lambda_k = theta + min B - 1 - tau - k (k = 0..a-1), tau in (0, 1), so lambda - theta is never an integer and
the T0 (discrete Hilbert) part of the leakage is active; u_n = (-1)^n makes it coherent (worst case).
Compared with the bounds of constructor_B.md Thm C(c): T0 part <= (H_a/a + pi^2/6)/pi, D part <= 2 kappa^2 eta sqrt(a/(a+1)).
Usage: OMP_NUM_THREADS=2 nice -n 10 python3 dual_indep_C.py > dual_indep_C.txt
"""
import numpy as np
from dual_indep import Dual, KAPPA, phases

ETA = 0.0335
THETA = 0.37


def main():
    E = 1 / (1 - np.exp(-ETA))
    print(f"eta={ETA}: E_eta={E:.2f}, own bound 4 kappa eta={4*KAPPA*ETA:.3f}, D bound 2 kappa^2 eta={2*KAPPA**2*ETA:.4f}")
    for a, b in ((1, 4096), (10, 4096), (50, 16384), (500, 16384), (2000, 2048)):
        Ha = np.sum(1.0 / np.arange(1, a + 1))
        t0b = (Ha / a + np.pi ** 2 / 6) / np.pi
        for kind in ("alt", "rand"):
            G = np.arange(0, b)
            u = phases(kind, G)
            D = Dual(G, a + np.arange(1, b + 1), u, ETA, None)
            for tau in (0.5, 0.1):
                lam1 = THETA + G.min() - 1 - tau - np.arange(a)
                X = D.pair(lam1, THETA)
                T0 = np.array([np.sum(u / D.R * np.sinc(l_ - THETA - G)) for l_ in lam1])
                Dp = X - T0
                print(f"  a={a:5d} b={b:5d} u={kind:4s} tau={tau:.1f}: sup={np.abs(D.S).max():.3f} "
                      f"own={D.own_error():.4f} down={np.sum(np.abs(X)):.4f} = T0 {np.sum(np.abs(T0)):.4f} "
                      f"(bound {t0b:.4f}) + D {np.sum(np.abs(Dp)):.4f} (bound {2*KAPPA**2*ETA*np.sqrt(a/(a+1)):.4f})",
                      flush=True)


if __name__ == "__main__":
    main()

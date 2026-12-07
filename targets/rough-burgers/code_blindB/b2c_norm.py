"""Evidence for B2(c): the per-mode Duhamel operator
    V_lam g(t) = int_0^t lam * exp(-lam (t-s)) g(s) ds   on L^2(0,T)
has norm in [sqrt(1 - 2/(lam T)), 1 - exp(-lam T)], so sup over modes = 1 (not attained).

Galerkin matrix on piecewise constants (orthonormal basis h^{-1/2} 1_{I_j}); its norm is a lower
bound for ||V_lam|| that converges to it as the mesh is refined (V_lam is Hilbert-Schmidt).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np


def galerkin_matrix(lam_T, n):
    lam, h = lam_T, 1.0 / n  # T = 1 by scaling
    i = np.arange(n)
    d = i[:, None] - i[None, :]
    # for j < i:  int_{I_i} int_{I_j} lam e^{-lam(t-s)} ds dt = e^{-lam h (i-j)} (e^{lam h}-1)(1-e^{-lam h})/lam
    off = np.where(d > 0, np.exp(-lam * h * np.maximum(d, 0)) * np.expm1(lam * h) * (-np.expm1(-lam * h)) / lam, 0.0)
    diag = h - (-np.expm1(-lam * h)) / lam
    A = off + np.diag(np.full(n, diag))
    return A / h


def main():
    print(f"{'lam*T':>8} {'n':>6} {'||V|| (Galerkin)':>18} {'lower sqrt(1-2/(lamT))':>24} {'upper 1-e^-lamT':>16}")
    for lam_T in [1.0, 3.0, 10.0, 30.0, 100.0, 300.0, 1000.0]:
        n = int(min(3000, max(400, 4 * lam_T)))
        A = galerkin_matrix(lam_T, n)
        s = np.linalg.svd(A, compute_uv=False)[0]
        low = np.sqrt(max(0.0, 1 - 2 / lam_T))
        up = -np.expm1(-lam_T)
        print(f"{lam_T:8.0f} {n:6d} {s:18.6f} {low:24.6f} {up:16.6f}")


if __name__ == "__main__":
    main()

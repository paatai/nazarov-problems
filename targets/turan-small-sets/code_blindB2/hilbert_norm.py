"""Spectral norm of the finite Hilbert matrix A_{jk} = 1/(j-k) (j != k), A_{jj} = 0, 0 <= j,k < m.

Lemma 5.1 of blind_B2.md claims ||A_m|| <= pi for every m. A_m is real skew-symmetric, so i*A_m is Hermitian and
||A_m|| = max |eigenvalue of i*A_m|.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")

import numpy as np


def hilbert_norm(m: int) -> float:
    j = np.arange(m)
    diff = j[:, None] - j[None, :]
    with np.errstate(divide="ignore"):
        A = np.where(diff != 0, 1.0 / np.where(diff != 0, diff, 1), 0.0)
    ev = np.linalg.eigvalsh(1j * A)
    return float(np.max(np.abs(ev)))


if __name__ == "__main__":
    for m in [2, 3, 5, 10, 30, 100, 300, 1000, 2000]:
        nm = hilbert_norm(m)
        print(f"m={m:5d}  ||A_m||={nm:.10f}  pi-||A_m||={np.pi - nm:.3e}")

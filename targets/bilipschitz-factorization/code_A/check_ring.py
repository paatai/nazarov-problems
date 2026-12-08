"""Check B(conj G/G)(1) = 1 - H_N for G = (w^N-1)/(w-1) (zeros: nontrivial N-th roots of unity), z0 = 1.
Residue formula vs independent polar quadrature (first_order.py). Evidence only."""
import numpy as np
from first_order import bnu_residue, bnu_quadrature
for N in (3, 5, 9):
    zs = [np.exp(2j*np.pi*k/N) for k in range(1, N)]
    H = sum(1.0/j for j in range(1, N+1))
    r = bnu_residue(zs, 1.0)[0]
    q = bnu_quadrature(zs, 1.0, R=60, n=2400)
    print(f"N={N}: 1-H_N={1-H:.6f}  residue={r:.6f}  quadrature={q:.6f}", flush=True)

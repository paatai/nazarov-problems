"""Thin tetrahedron T_eps = conv{(0,+-eps,0),(1,0,0),(1,0,eps^2)}: |c - c_d| / wbar -> 1/3 (claim A5)."""
import numpy as np
from families3 import ratios
for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
    P = np.array([[0, -eps, 0], [0, eps, 0], [1, 0, 0], [1, 0, eps**2]], float)
    mw, wr = ratios(P)
    print(f"eps={eps:g}: |c-c_d|/wbar = {mw:.7f} (limit 1/3), |c-c_d|/w(u) = {wr:.7f} (limit 1/6)")

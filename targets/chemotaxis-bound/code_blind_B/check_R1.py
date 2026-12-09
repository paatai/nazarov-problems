"""Evidence for R1: e^{H(0)} q_u(x,x) <= 8 x^-2 + 4 x^-1 u^-1/2 (0 < x <= r1, u > 0, all gamma)."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from scipy.linalg import eigh
from radial import RadialChain, make_grid, R1

us = np.logspace(-4, 2, 61)
xs = [0.02, 0.1, 0.3, 0.5, 0.65, R1]
print("gamma  N   x      max_u ratio  (u at max)   e^H0 q at u=1e-4,1e-2,1,100 ; 1/m_total")
for gamma in [1.0, 10.0, 100.0, 1e3, 1e4, 1e5]:
    if gamma < 100:
        edges = make_grid(gamma, r_max=30.0, growth=0.05, d_far=0.05)
    else:
        edges = make_grid(gamma, growth=0.02)
    assert len(edges) < 6000, len(edges)
    ch = RadialChain(gamma, edges)
    S = ch.sym_matrix()
    lam, V = eigh(S)
    lam = np.maximum(lam, 0.0)
    mt = np.exp(ch.logm)
    for x in xs:
        i = ch.index(x)
        xc = ch.c[i]
        vals = (np.exp(-np.outer(us, lam)) * V[i, :] ** 2).sum(axis=1) / mt[i]
        bound = 8 / xc ** 2 + 4 / (xc * np.sqrt(us))
        rat = vals / bound
        k = int(np.argmax(rat))
        pick = [vals[np.argmin(abs(us - u0))] for u0 in (1e-4, 1e-2, 1.0, 100.0)]
        print(f"{gamma:7.0e} {ch.n:5d} {xc:.4f}  {rat[k]:.4f}  ({us[k]:.1e})   "
              + " ".join(f"{p:9.3f}" for p in pick) + f" ; {1/mt.sum():.3f}")

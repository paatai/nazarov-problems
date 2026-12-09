"""Evidence for Lemma 7 (R3): P_{r1}(R_v >= r1) <= Psi(v) and the inner-layer mass after arrival."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from scipy.linalg import eigh
from radial import RadialChain, make_grid, R1
from constants import Mout_bound, Sout_bound, e1_bound

SQ2 = np.sqrt(2.0)
for gamma in [1e4, 1e6, 1e8]:
    g12 = gamma ** -0.5
    r_max = max(R1 + 15 * g12, 1.05) if gamma <= 1e4 else R1 + 15 * g12
    edges = make_grid(gamma, r_min=1e-3, r_max=r_max, growth=0.02)
    ch = RadialChain(gamma, edges)
    lam, V = eigh(ch.sym_matrix())
    lam = np.maximum(lam, 0)
    mh = np.exp(0.5 * ch.logm)
    out = (ch.c >= R1).astype(float)
    print(f"gamma={gamma:.0e} N={ch.n}")
    i_in = int(np.max(np.where(ch.c < R1)[0]))
    for i0 in (i_in, i_in + 1):
        for vf in (0.6, 1.2, 6.0, 60.0):
            v = vf * g12
            # P_i(R_v in A) = sum_j (M^-1/2 e^{-vS} M^1/2)_{ij} 1_A(j)
            row = (V[i0, :] * np.exp(-v * lam)) @ (V.T * mh[None, :]) / mh[i0]
            p_out = row @ out
            a = 16 + 4 * SQ2 / np.sqrt(v)
            psi = a * Mout_bound(gamma) + np.sqrt(a / v) * Sout_bound(gamma)
            print(f"  start r={ch.c[i0]:.6f}  v={vf:5.1f} g^-1/2 : P(R_v>=r1) = {p_out:.5f}   Psi(v) = {psi:.5f}")
# Starting points with tiny speed density (e.g. r = 1 for large gamma) are NOT computed here: their
# eigenvector components are below double precision relative to the bulk; use time stepping instead.

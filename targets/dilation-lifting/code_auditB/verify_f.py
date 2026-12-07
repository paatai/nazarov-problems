"""Denser (D1) check of a saved dual function from kappa_half_dual.py (evidence only).

Usage: [KAPPA=1/3] python3 verify_f.py /tmp/auditB_f_k0.5000_40_30.npz [nz nfr]   (same KAPPA as the run that saved f)
"""
import sys
import numpy as np
import kappa_half_dual as k

path = sys.argv[1]
nz = int(sys.argv[2]) if len(sys.argv) > 2 else 241
nfr = int(sys.argv[3]) if len(sys.argv) > 3 else 5
d = np.load(path)
f, edges = d["f"], d["edges"]
nJ = int(np.sum(edges[1:] <= k.B + 1e-15))
N = len(edges) - 1
u, v = edges[:-1], edges[1:]
mu = k.tail(u) - k.tail(v)
cp = k.cellpair_search(f, edges, nJ, nz=nz, n_refine=nJ * (N - nJ), nfr=nfr)
obj = float(mu @ f)
vmin = cp[0, 0]
print(f"{path}: cells {N} (J: {nJ}); grid {nfr}x{nfr}x{nz} per cell pair, Nelder-Mead in every pair")
print(f"  int f dmu = {obj:.7f}; min (D1) slack = {vmin:.3e} at (s, t, a) = ({cp[0, 1]:.6f}, {cp[0, 2]:.6f}, {cp[0, 3]:.5g})")
print(f"  five worst: {np.round(cp[:5], 6).tolist()}")
print(f"  U = {obj + max(0.0, -vmin):.7f}   U - target = {obj + max(0.0, -vmin) - k.TARGET:.4e}")

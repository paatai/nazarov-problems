"""Rerun of the constructor's cylinder-linearisation matrix (code_A/cyl_linear.py) at N = 60, 120 only,
plus a sensitivity test in the azimuthal resolution Nphi.  Uses code_A/rev_zonoid.RevGrid unchanged (read-only import).
Note: RevGrid builds the ring x ring tables as well (N^2 Nphi memory); N <= 120 keeps this small."""
import numpy as np, sys
sys.dont_write_bytecode = True  # keep code_A/ untouched (no __pycache__)
sys.path.insert(0, "/workspace/targets/projection-body-fixed-points/code_A")
from rev_zonoid import RevGrid

def perron(N, Nphi):
    G = RevGrid(N=N, Nphi=Nphi, sub=1)
    B = np.pi / 2
    M = np.zeros((N, N))
    for k in range(N):
        e = np.zeros(N); e[k] = 1.0
        ms = G.src_masses(e)
        md = np.zeros(N)
        np.add.at(md, G.EQ_bins.ravel(), ((ms[:, None] * G.EQ_w) * (4 * B)).ravel())
        _, _, out = G.apply_T(0.0, 0.0, md, 1 / 4.0, 1 / np.pi)
        M[:, k] = out
    ev = np.linalg.eigvals(M)
    colsum = M.sum(axis=0)
    return ev.real.max(), colsum[0], colsum[-1]

for N, Nphi in [(60, 256), (60, 1024), (60, 4096), (120, 512), (120, 2048)]:
    r, c0, c1 = perron(N, Nphi)
    print(f"N={N:4d} Nphi={Nphi:5d}  Perron = {r:.6f}   column sums: first cell {c0:.6f} (pi/2={np.pi/2:.6f}), last cell {c1:.6f} (4/pi={4/np.pi:.6f})")

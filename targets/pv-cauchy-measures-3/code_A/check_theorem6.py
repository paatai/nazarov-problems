# Curated by Paata Ivanisvili
"""Theorem 6 on a curve, complex measure: nu = (i/pi) dw/rho_+ on the circular arc {e^{it}: |t|<1}, a complex solution.
Cells: J equal subarcs; segments: chords, half-length ratio r/2 of the cell in the core, graded near the ends;
nu' = elementary solution with nu'(s_j)=nu(I_j).  Printed: relative total variation distance on the core cells (projected cell by
cell), the same number for the exact lattice profile (the limit for J -> infinity), and the mass outside the core."""
import numpy as np
from check_lattice_core import solve

def g(t):                                   # density of nu with respect to dt on the arc w=e^{it}
    a, b, w = np.exp(-1j), np.exp(1j), np.exp(1j * t)
    rho = 2 * np.exp(1j * t / 2) * np.sqrt(np.sin((t + 1) / 2) * np.sin((1 - t) / 2))   # |(w-a)(w-b)|^{1/2} up to a constant phase
    return w / rho / np.pi

def mass(t0, t1):                           # t = sin(u) removes the end point singularity
    u, W = np.polynomial.legendre.leggauss(40)
    u0, u1 = np.arcsin(t0), np.arcsin(t1); v = (u0 + u1) / 2 + (u1 - u0) / 2 * u
    return np.sum(W * g(np.sin(v)) * np.cos(v)) * (u1 - u0) / 2

for r in (.9, .98):
    for J in (40, 80, 160, 320):
        N = 6; ed = np.linspace(-1, 1, J + 1); h = 2 / J
        depth = np.minimum(np.arange(J), np.arange(J)[::-1]) + 1.
        ratio = r * np.clip(depth / N, 0, 1)
        mid = (ed[1:] + ed[:-1]) / 2
        A, B = np.exp(1j * (mid - ratio * h / 2)), np.exp(1j * (mid + ratio * h / 2))
        p, l, e = (A + B) / 2, abs(B - A) / 2, (B - A) / abs(B - A)
        m = np.array([mass(ed[j], ed[j + 1]) for j in range(J)])
        c, Q = solve(p, e, l, m, 8)
        # coefficients of Q_j as polynomial in x/l, then compare densities on a fine grid of each cell
        dist = 0; core = depth >= N
        th = (np.arange(4000) + .5) * np.pi / 4000; X = np.cos(th)
        for j in range(J):
            q = np.polyval(np.polyfit(c, Q[j], 7), X)
            t = mid[j] + ratio[j] * h / 2 * X
            nup = q / 4000                                       # masses of nu' in d(theta)
            nuu = g(t) * ratio[j] * h / 2 * np.sin(th) * np.pi / 4000
            out = abs(m[j] - nuu.sum())                          # mass of nu in the two gaps of the cell (same phase to first order)
            if core[j]: dist += np.sum(np.abs(nup - nuu)) + out
        x = np.linspace(-.5, .5, 400001)[1:-1]; L = r / 2
        w = np.where(abs(x) < L, np.cos(np.pi * x) / np.sqrt(np.maximum(np.sin(np.pi * L) ** 2 - np.sin(np.pi * x) ** 2, 1e-15)), 0)
        ref = np.mean(np.abs(w - 1)[abs(x) < L * (1 - 1e-6)]) * L * 2 + (1 - r)
        M = np.abs(m); print(f'r={r}, J={J}: core distance / core mass = {dist / M[core].sum():.4f}, lattice value = {ref:.4f}, mass outside the core = {M[~core].sum():.4f}, max|arg(Q/m)| = {np.abs(np.angle(Q / m[:, None])).max():.4f}')

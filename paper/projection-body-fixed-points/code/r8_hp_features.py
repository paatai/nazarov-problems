"""Features of the high-precision R8 solutions: residual of (E) and (E') at random points off the collocation grid
(40 digits, exact trapezoidal evaluation of W and U), zeros of psi, minimum, psi(1).  Saves the Chebyshev coefficients
(in x = 2t - 1) of each solution to r8_hp_sol{k}_cheb.txt.

Usage: python3 r8_hp_features.py N
"""
import sys
import numpy as np
import mpmath as mp
from r8_highprec import MPColloc, refine
from r8_solver import Ops, bary_matrix, lobatto01

mp.mp.dps = 40
N = int(sys.argv[1]) if len(sys.argv) > 1 else 128
rng = np.random.default_rng(7)
for k in (2, 3, 1):
    p_src = np.load(f"r8_search_N32_seed0_sol{k}_N256.npy")
    t_src, w_src = lobatto01(len(p_src) - 1)
    ops = Ops(N)
    P, c, _ = refine(bary_matrix(t_src, w_src, ops.t) @ p_src, N, verbose=False)
    mc = MPColloc(N)
    f = lambda t: MPColloc.clenshaw(c, 2 * t - 1)
    ci = [mp.mpf(0)] * (N + 2)  # antiderivative in t of sum c_j T_j(2t-1)
    for j, cj in enumerate(c):
        if j == 0:
            ci[1] += cj
        elif j == 1:
            ci[2] += cj / 4
        else:
            ci[j + 1] += cj / (2 * (j + 1))
            ci[j - 1] -= cj / (2 * (j - 1))
    ci = [x / 2 for x in ci]  # d x = 2 d t
    Fint = lambda t: MPColloc.clenshaw(ci, 2 * t - 1)
    resE = resEp = mp.mpf(0)
    for s in list(rng.random(40)) + [0.0, 1.0, 0.5]:
        s = mp.mpf(s)
        W, U = mc.WU(c, s)
        resE = max(resE, abs(f(1 - s) - U * W))
        resEp = max(resEp, abs(s * W ** 2 - (Fint(mp.mpf(1)) - Fint(1 - s))))
    grid = np.linspace(0, 1, 2001)
    vals = np.array([float(f(mp.mpf(x))) for x in grid])
    roots = []
    for i in np.where(np.diff(np.sign(vals)) != 0)[0]:
        roots.append(mp.findroot(f, (mp.mpf(grid[i]), mp.mpf(grid[i + 1])), solver='anderson'))
    i0 = int(np.argmin(vals))
    cd = [mp.mpf(0)] * (N + 1)  # derivative coefficients (in x), via the standard recurrence
    for j in range(N, 0, -1):
        cd[j - 1] = (cd[j + 1] if j + 1 <= N else 0) + 2 * j * c[j]
    cd[0] /= 2
    df = lambda t: MPColloc.clenshaw(cd[:N], 2 * t - 1)
    tmin = mp.findroot(df, mp.mpf(grid[i0])) if 0 < i0 < len(grid) - 1 else mp.mpf(grid[i0])
    print(f"solution #{k} (N={N}): psi(0) = {mp.nstr(P[0], 22)}, psi(1) = {mp.nstr(P[N], 22)}")
    print(f"   off-grid residuals (43 points, 40 digits): max|(E)| = {mp.nstr(resE, 3)}, max|(E')| = {mp.nstr(resEp, 3)}")
    print(f"   zeros of psi in [0,1]: {[mp.nstr(r, 15) for r in roots]}")
    print(f"   min psi = {mp.nstr(f(tmin), 15)} at t = {mp.nstr(tmin, 15)};  max|psi| = {np.max(np.abs(vals)):.6f}")
    with open(f"r8_hp_sol{k}_cheb.txt", "w") as fh:
        fh.write(f"# Chebyshev coefficients c_j, psi(t) = sum_j c_j T_j(2t-1), N = {N}, 40 digits\n")
        for cj in c:
            fh.write(mp.nstr(cj, 36) + "\n")

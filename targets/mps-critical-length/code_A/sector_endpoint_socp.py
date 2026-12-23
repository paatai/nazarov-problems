# Curated by Paata Ivanisvili
"""Coefficients centred at the end point t = 1/2 with arguments in a sector: is the inequality uniform?

For a_j = v_j e(-lambda_j/2) one has int_{-1/2}^{1/2} |sum a_j e(lambda_j t)| dt = int_{-1}^{0} |g(s)| ds, g = sum v_j e(lambda_j s).
We compute (second-order cone program, clarabel)
   m(alpha) = min int_{-1}^{0} |g|   subject to   sum_j Re(v_j)/j = 1,  |Im v_j| <= tan(alpha) Re v_j,
so that inf {rho : arguments of v in the sector of half-width alpha} lies in [cos(alpha) m(alpha), m(alpha)].
alpha = 0: nonnegative v (covered by the symmetrization argument of constructor_A2.md); alpha = 'free': no constraint, and the
normalization Re sum v_j/j = 1 (then m bounds the general constant C_N(1) from above).
Quadrature: composite Gauss-Legendre on [-1, 0] (numerical evidence only).
Usage: OPENBLAS_NUM_THREADS=1 PYTHONPATH=/tmp/pylib nice -n 10 python3 sector_endpoint_socp.py N
"""
import sys
import numpy as np
import scipy.sparse as sp
from numpy.polynomial.legendre import leggauss
import clarabel


def quad(a, b, panels, deg=10):
    x, w = leggauss(deg)
    e = np.linspace(a, b, panels + 1)
    mid = (e[:-1] + e[1:]) / 2; half = (e[1:] - e[:-1]) / 2
    return (mid[:, None] + half[:, None] * x).ravel(), (half[:, None] * w).ravel()


def solve(lam, alpha, t, w):
    N = len(lam); M = len(t)
    C = np.cos(2 * np.pi * np.outer(t, lam)); S = np.sin(2 * np.pi * np.outer(t, lam))
    # variables x = [p (N), q (N), s (M)], v = p + i q
    nx = 2 * N + M
    q = np.concatenate([np.zeros(2 * N), w])
    rows = []; b = []; cones = []
    # equality: sum p_j / j = 1
    Aeq = sp.csr_matrix(np.concatenate([1.0 / np.arange(1, N + 1), np.zeros(N + M)])[None, :])
    rows.append(Aeq); b.append(np.array([1.0])); cones.append(clarabel.ZeroConeT(1))
    if alpha != 'free':
        ta = np.tan(alpha)
        I = sp.identity(N, format='csr'); Z = sp.csr_matrix((N, M))
        A1 = sp.hstack([-ta * I, I, Z]); A2 = sp.hstack([-ta * I, -I, Z])
        rows += [A1, A2]; b += [np.zeros(N), np.zeros(N)]; cones.append(clarabel.NonnegativeConeT(2 * N))
    # SOC: (s_m, Re g_m, Im g_m),  Re g = C p - S q,  Im g = S p + C q ; constraint b - A x in SOC with b = 0
    blocks = []
    for m in range(M):
        r0 = np.zeros(nx); r0[2 * N + m] = -1.0
        r1 = -np.concatenate([C[m], -S[m], np.zeros(M)])
        r2 = -np.concatenate([S[m], C[m], np.zeros(M)])
        blocks.append(np.vstack([r0, r1, r2]))
    Asoc = sp.csr_matrix(np.vstack(blocks))
    rows.append(Asoc); b.append(np.zeros(3 * M)); cones += [clarabel.SecondOrderConeT(3)] * M
    A = sp.vstack(rows).tocsc(); bb = np.concatenate(b)
    P = sp.csc_matrix((nx, nx))
    settings = clarabel.DefaultSettings(); settings.verbose = False
    sol = clarabel.DefaultSolver(P, q, A, bb, cones, settings).solve()
    x = np.array(sol.x)
    v = x[:N] + 1j * x[N:2 * N]
    return sol.obj_val, v, str(sol.status)


def sets(N, rng):
    out = {}
    out['integers'] = np.arange(N, dtype=float)
    out['dilation 1.5'] = 1.5 * np.arange(N)
    out['random gaps [1,2]'] = np.cumsum(np.concatenate([[0.0], rng.uniform(1, 2, N - 1)]))
    lam = [0.0]
    while len(lam) < N:
        lam.append(lam[-1] + (1.5 if (len(lam) & (len(lam) - 1)) == 0 else 1.0))
    out['dyadic jumps 1/2'] = np.array(lam)
    out['Z u (Z+1/2), runs of 4'] = np.cumsum(np.concatenate([[0.0], [1.5 if (k % 4 == 0) else 1.0 for k in range(1, N)]]))
    return out


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    rng = np.random.default_rng(3)
    for name, lam in sets(N, rng).items():
        span = lam[-1] - lam[0]
        t, w = quad(-1.0, 0.0, int(1.5 * span) + 20)
        res = []
        for alpha in [0.0, np.pi / 8, np.pi / 4, 3 * np.pi / 8, 'free']:
            val, v, st = solve(lam - lam[0], alpha, t, w)
            res.append(f"{(alpha if alpha == 'free' else round(alpha / np.pi, 3))}:{val:.4f}")
        print(f"N={N} {name:24s} m(alpha) [alpha/pi:value]  " + "  ".join(res), flush=True)

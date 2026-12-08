"""Numerical evidence for blind_reconstruction.md (evidence only, not proof).

Part 1 (Z4): smallest eigenvalue of T_J on L^2_{S_p} for the Erdos-Turan Sidon set S_p and the
    centred arc J_p of length 2/(3 pi e^2 p); compares C = 1/lambda_min with (3 pi/2) e^{2p}, and the
    Rayleigh quotient of the moment-vanishing test vector used in the proof.
Part 2 (Z5): number of eigenvalues <= mu/4 of T_J, |J| = mu = 1/(12 pi e p), versus ceil(p/2).
Part 3 (Z3): Swiss cheese on an integer grid; ratio mu(E_t)/mu(E) for continuous-type shifts t
    (multiples of the grid unit) and for lattice shifts t in d_2 Z.
Single-threaded; mpmath for the ill-conditioned eigenproblems.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import math
import numpy as np
import mpmath as mp


def sidon(p):
    return [2 * p * k + (k * k) % p for k in range(p)]


def arc_matrix(spec, mu):
    n = len(spec)
    T = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            r = spec[i] - spec[j]
            T[i, j] = mu if r == 0 else mp.sin(mp.pi * r * mu) / (mp.pi * r)
    return T


def moment_vector(spec, order):
    """Nonzero c with sum_k c_k (a_k - c)^j = 0 for j < order (c = midpoint of spec)."""
    mid = mp.mpf(min(spec) + max(spec)) / 2
    p = len(spec)
    V = mp.matrix(order, p)
    for j in range(order):
        for k in range(p):
            V[j, k] = (spec[k] - mid) ** j
    # null vector: fix last coordinate = 1 when order = p - 1
    A = V[:, : p - 1]
    b = -V[:, p - 1]
    x = mp.lu_solve(A, b)
    c = mp.matrix(p, 1)
    for k in range(p - 1):
        c[k] = x[k]
    c[p - 1] = 1
    return c


def part1(out):
    mp.mp.dps = 120
    out.append("Part 1 (Z4): C(J_p,S_p) vs (3pi/2)e^{2p}")
    for p in [3, 5, 7, 11, 13]:
        S = sidon(p)
        mu = mp.mpf(2) / (3 * mp.pi * mp.e ** 2 * p)
        T = arc_matrix(S, mu)
        ev = mp.eigsy(T, eigvals_only=True)
        lam_min = min(ev)
        c = moment_vector(S, p - 1)
        rq = (c.T * T * c)[0] / (c.T * c)[0]
        bound = 1.5 * mp.pi * mp.e ** (2 * p)
        out.append(
            f"  p={p:2d} mu={mp.nstr(mu,6)}  log C_true={mp.nstr(mp.log(1/lam_min),8)}  "
            f"log(1/RQ_test)={mp.nstr(mp.log(1/rq),8)}  log claimed bound={mp.nstr(mp.log(bound),8)}  "
            f"test>=bound: {1/rq >= bound}"
        )


def part2(out):
    mp.mp.dps = 80
    out.append("Part 2 (Z5): #eig(T_J) <= mu/4 vs ceil(p/2), mu = 1/(12 pi e p)")
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        S = sidon(p)
        mu = 1 / (12 * mp.pi * mp.e * p)
        T = arc_matrix(S, mu)
        ev = mp.eigsy(T, eigvals_only=True)
        cnt = sum(1 for x in ev if x <= mu / 4)
        out.append(f"  p={p:2d}: count={cnt:2d}  ceil(p/2)={math.ceil(p/2):2d}  ok={cnt >= math.ceil(p/2)}")


def swiss(n_hole_inv, Q, L, M, N1, grid_per_dL):
    """Boolean grid of E_SC; returns (E, cell sizes in grid units). rho = 1/n_hole_inv."""
    DL = grid_per_dL
    D = [DL * Q ** (L - 1 - j) for j in range(L)]  # D[0] = d_1 in grid units, D[L-1] = d_L
    G = D[0] * N1
    x = np.arange(G, dtype=np.int64)
    E = x < M * D[0]
    for Dj in D:
        lo = Dj * (n_hole_inv - 1) // (2 * n_hole_inv)
        hi = Dj * (n_hole_inv + 1) // (2 * n_hole_inv)
        assert lo * 2 * n_hole_inv == Dj * (n_hole_inv - 1) and hi * 2 * n_hole_inv == Dj * (n_hole_inv + 1)
        r = x % Dj
        E &= ~((r >= lo) & (r < hi))
    return E, D, G


def Et_ratio(E, n, t):
    Et = E.copy()
    for k in range(1, n + 1):
        Et &= np.roll(E, -k * t)
    return Et.sum() / E.sum()


def part3(out):
    out.append("Part 3 (Z3): Swiss cheese, ratio mu(E_t)/mu(E)")
    n = 8
    # rho = 1/(n+1) = 1/9, Q = 1152 (rho Q = 128, (1-rho)Q/2 = 512, Q >= 16 n^2), L = 2, M = 8, d_1 = 1/64
    E, D, G = swiss(n + 1, 1152, 2, 8, 64, 2 * (n + 1))
    mu = E.sum() / G
    out.append(f"  rho=1/9, Q=1152, L=2, M=8, d1=1/64: mu={mu:.6f} (formula {8/64*(8/9)**2:.6f}); grid unit u=d_L/18")
    for j in [1, 2, 3, 5, 9, 18]:
        out.append(f"    t = {j:2d} u ({j/18:.3f} d_L): ratio = {Et_ratio(E, n, j):.4f}")
    for m in [1, 4, 8, 12, 16, 18, 24, 36, 72]:
        out.append(f"    lattice t = {m:2d} d_2 (= {m*18/D[0]:.4f} d_1): ratio = {Et_ratio(E, n, 18*m):.4f}")
    # regime n L rho <= 1/(4e): rho = 1/192, Q = 768, L = 2, M = 8, d_1 = 1/16
    E2, D2, G2 = swiss(192, 768, 2, 8, 16, 384)
    mu2 = E2.sum() / G2
    tau_grid = int(mu2 / (4 * n) * G2)
    rng = np.random.default_rng(1)
    ts = sorted(set([1, 2, 3, 191, 192, 384, tau_grid - 1] + list(rng.integers(1, tau_grid, 6))))
    worst = min(Et_ratio(E2, n, int(t)) for t in ts)
    out.append(f"  rho=1/192 (n L rho = {n*2/192:.4f} <= 1/(4e) = {1/(4*math.e):.4f}), mu={mu2:.4f}: "
               f"min ratio over {len(ts)} shifts t < mu/(4n) = {worst:.4f}")


if __name__ == "__main__":
    out = []
    part1(out)
    part2(out)
    part3(out)
    txt = "\n".join(out)
    print(txt)
    with open(os.path.join(os.path.dirname(__file__), "output.txt"), "w") as fh:
        fh.write(txt + "\n")

# Curated by Paata Ivanisvili
# R4: largest eta for which the hypothesis of R3 can hold (L = 1, lambda_j = j, u_j = (-1)^j), by linear programming.
# R1: smallest value of the L^1 norm on I_L over a_j >= 0 with sum a_j/j = 1, for given frequencies.
import numpy as np, math
from scipy.optimize import linprog
import scipy.sparse as sp
rng = np.random.default_rng(4)


def r4(N, B=1.0, ng=32, sign=-1):
    # phi(-t) = conj phi(t) without loss of generality; phi = p + i q piecewise linear, p even, q odd, phi(1/2) = 0
    fine = 20
    x = (np.arange(ng * fine) + .5) / (2 * ng * fine)
    w = 1 / (2 * ng * fine)
    hat = np.maximum(1 - np.abs(x[:, None] * 2 * ng - np.arange(ng)[None, :]), 0)       # nodes 0..ng-1
    y = np.concatenate([np.linspace(.05, 4, 60), np.linspace(4.25, 30, 90), np.linspace(31, 90, 60)])
    Y = np.concatenate([np.cos(2 * np.pi * np.outer(y, x)) @ hat, -(np.sin(2 * np.pi * np.outer(y, x)) @ hat)], 1) * 2 * w
    n = np.arange(-(N - 1), N)
    Z = np.concatenate([np.cos(2 * np.pi * np.outer(n, x)) @ hat, -(np.sin(2 * np.pi * np.outer(n, x)) @ hat)], 1) * 2 * w
    M = int(math.log2(N) + 1e-12)
    nv = 2 * ng
    G = sp.block_diag([sp.csr_matrix(np.vstack([Y, -Y]))] * (M + 1))
    G = sp.hstack([G, sp.csr_matrix((G.shape[0], 1))])
    hb = np.tile(np.concatenate([B * y ** -1.5] * 2), M + 1)
    R = np.zeros((N, nv * (M + 1) + 1))
    for k in range(1, N + 1):
        for j in range(1, N + 1):
            m = int(math.log2(j) + 1e-12)
            R[k - 1, m * nv:(m + 1) * nv] -= float(sign) ** (k - j) / j * Z[k - j + N - 1]
        R[k - 1, -1] = 1 / k
    c = np.zeros(nv * (M + 1) + 1)
    c[-1] = -1
    res = linprog(c, A_ub=sp.vstack([G, sp.csr_matrix(R)]), b_ub=np.concatenate([hb, np.zeros(N)]), bounds=[(None, None)] * len(c), method='highs')
    return -res.fun


for N in (1, 3, 7, 15, 31):
    H = sum(1 / k for k in range(1, N + 1))
    e = r4(N)
    e1 = r4(N, sign=1)
    print("R4: N=%2d  max eta/B for u_j=(-1)^j: %.4f, times H_N: %.3f (proved: <= 237);  for u_j=1: %.4f" % (N, e, e * H, e1), flush=True)


def r1(lam, L, nt=160, Q=12):
    N = len(lam)
    x = (np.arange(nt) + .5) / nt * L / 2
    E = np.exp(2j * np.pi * np.outer(x, lam))
    A = np.vstack([np.hstack([(np.exp(-2j * np.pi * q / Q) * E).real, -np.eye(nt)]) for q in range(Q)])
    c = np.concatenate([np.zeros(N), np.full(nt, L / nt)])
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(A)), A_eq=np.concatenate([1 / np.arange(1, N + 1), np.zeros(nt)])[None, :], b_eq=[1.0], bounds=[(0, None)] * (N + nt), method='highs')
    return res.fun


for L in (1.0, .5, .25):
    row = []
    for N in (4, 16, 48):
        v = r1(np.arange(N, dtype=float), L)
        r = min(r1(np.concatenate([[0], np.cumsum(1 + (rng.random(N - 1) < .3) * rng.exponential(1.5, N - 1))]), L) for _ in range(4))
        row.append("N=%d: %.4f / %.4f" % (N, v, r))
    print("R1: L=%.2f  min of the norm over a>=0, sum a_j/j=1 (integers / worst of 4 random sets): " % L + "; ".join(row), flush=True)

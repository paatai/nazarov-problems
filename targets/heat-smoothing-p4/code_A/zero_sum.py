# Curated by Paata Ivanisvili
# Zero-channel-sum relations between channel kernels, modulo pair functions.
# Pattern: k12, k13, k14, k23, k24, k34 >= 0 (real), n_i = row sums, a_i = 1/n_i. s-channel: I = (1,2), J = (3,4);
# L = k13+k14+k23+k24 = n1+n2-2k12 = n3+n4-2k34. t: (1,3),(2,4). u: (1,4),(2,3).
# j=0 kernels: L^r [phi_a(I) phi_b(J) + phi_b(I) phi_a(J)], phi symmetric functions of (n1, n2) and L.
# j<=1 kernels: E(I) E'(J) X_s, X_s = k13+k24-k14-k23, E antisymmetric (E = (a1-a2) x symmetric).
# A combination sum c_r K_r has zero channel sum modulo pair functions if
#   sum_{channels x} sum_r c_r K_r(x) = sum_{pairs i<j} h(n_i, n_j, k_ij)   for all patterns.
# usage: python3 zero_sum.py  (prints the null space for the chosen basis)
import itertools
import numpy as np

rng = np.random.default_rng(0)
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
CH = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


def data(k):
    M = np.zeros((4, 4))
    for (i, j), v in zip(PAIRS, k):
        M[i, j] = M[j, i] = v
    n = M.sum(1)
    return M, n


# symmetric pair functions of (n1, n2, L), with degree
def sym(n1, n2, L):
    a1, a2 = 1 / n1, 1 / n2
    s, pi, a = n1 + n2, a1 * a2, a1 + a2
    return {"1": (0, 1.0), "a": (-1, a), "s": (1, s), "pi": (-2, pi), "b": (0, (n1 - n2) ** 2 * pi),
            "as": (0, a * s), "a2": (-2, a * a), "ps": (-1, pi * s), "1/s": (-1, 1 / s), "b/s": (-1, (n1 - n2) ** 2 * pi / s),
            "ab": (-1, a * (n1 - n2) ** 2 * pi)}


NAMES0 = ["1", "a", "s", "pi", "b", "as", "ps", "1/s", "ab"]
DEG0 = {"1": 0, "a": -1, "s": 1, "pi": -2, "b": 0, "as": 0, "ps": -1, "1/s": -1, "ab": -1}
TOTAL = -1
kernels = []
for x, y in itertools.combinations_with_replacement(NAMES0, 2):
    r = TOTAL - DEG0[x] - DEG0[y]
    if -2 <= r <= 2:
        kernels.append(("0", x, y, r))
for x, y in itertools.combinations_with_replacement(["1", "a", "s", "b", "as", "ps"], 2):
    r = TOTAL - (-2) - DEG0[x] - DEG0[y] - 1       # E = (a1-a2)*phi, times X (degree 1)
    if -2 <= r <= 2:
        kernels.append(("1", x, y, r))


def channel_values(M, n):
    out = np.zeros(len(kernels))
    for (i, j), (p, q) in CH:
        L = n[i] + n[j] - 2 * M[i, j]
        X = M[i, p] + M[j, q] - M[i, q] - M[j, p]
        f, g = sym(n[i], n[j], L), sym(n[p], n[q], L)
        e1, e2 = 1 / n[i] - 1 / n[j], 1 / n[p] - 1 / n[q]
        for r_, (t, x, y, r) in enumerate(kernels):
            if t == "0":
                out[r_] += L ** r * (f[x][1] * g[y][1] + f[y][1] * g[x][1])
            else:
                out[r_] += L ** r * e1 * e2 * X * (f[x][1] * g[y][1] + f[y][1] * g[x][1])
    return out


# pair functions h(n_i, n_j, k): a rich family of degree -1
def pair_basis(n1, n2, k):
    L = n1 + n2 - 2 * k
    f = sym(n1, n2, L)
    vals = []
    for x in NAMES0:
        for r in range(-3, 4):
            for q in range(0, 3):
                if DEG0[x] + r + q == TOTAL:
                    vals.append(f[x][1] * L ** r * k ** q)
    for x, y in itertools.combinations_with_replacement(NAMES0, 2):
        for r in range(-3, 4):
            if DEG0[x] + DEG0[y] + r == TOTAL:
                vals.append(f[x][1] * f[y][1] * L ** r)
    return vals


samples = 700
A = []
H = []
for _ in range(samples):
    k = rng.exponential(1.0, 6) * (rng.random(6) < 0.9) + 1e-3
    M, n = data(k)
    A.append(channel_values(M, n))
    H.append(np.sum([pair_basis(n[i], n[j], M[i, j]) for (i, j) in PAIRS], axis=0))
A, H = np.array(A), np.array(H)
# scale rows by typical size
scale = np.abs(A).max(1) + 1e-300
A, H = A / scale[:, None], H / scale[:, None]
U, s, Vt = np.linalg.svd(H, full_matrices=False)
Hq = U[:, s > 1e-10 * s[0]]
R = A - Hq @ (Hq.T @ A)
colscale = np.linalg.norm(A, axis=0) + 1e-300
U, s, Vt = np.linalg.svd(R / colscale, full_matrices=False)
print("kernels %d, pair functions %d (rank %d); singular values of the reduced system: %s"
      % (len(kernels), H.shape[1], Hq.shape[1], np.array2string(s, precision=2)))
null = Vt[s < 1e-9 * s[0]]
print("null space dimension %d" % len(null))
np.set_printoptions(precision=4, suppress=True, linewidth=180)
# present a sparse basis of the null space by row reduction
N = null / colscale
N = N / np.abs(N).max(1, keepdims=True)
for c in range(N.shape[1]):
    piv = np.argmax(np.abs(N[:, c])) if len(N) else None
    pass
from scipy.linalg import qr
if len(N):
    Q_, R_, P_ = qr(N, pivoting=True)
    B = np.linalg.solve(R_[:, :len(N)], R_)
    Bfull = np.zeros_like(B)
    Bfull[:, P_] = B
    for row in Bfull:
        print("  " + " + ".join("%.4g*%s[%s,%s]L^%d" % (v, "E" if kernels[i][0] == "1" else "K", kernels[i][1], kernels[i][2], kernels[i][3])
                                for i, v in enumerate(row) if abs(v) > 1e-6))

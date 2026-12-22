# Curated by Paata Ivanisvili
# Is the channel sum of a kernel exactly a sum of functions of vertex pairs (n_i, n_j, k_ij)? Test for kernels built from logs.
# Method: choose patterns on a lattice of "independent" pair data, eliminate the unknown pair function h exactly by linear algebra:
# for random patterns the unknown values h(pair) are free numbers; we test solvability on configurations where the same pair data
# occur in several patterns ("switches"): two patterns k, k' that agree on the pair data except in two complementary pairs.
# Simpler and rigorous: finite-dimensional test in a large basis of pair functions incl. logs and polynomials.
import itertools
import numpy as np
rng = np.random.default_rng(1)
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
CH = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
def pairbasis(n1, n2, k):
    L = n1 + n2 - 2 * k; l1, l2 = np.log(n1), np.log(n2)
    base = [1, L, n1 + n2, n1 * n2 / (n1 + n2), k * k / (n1 + n2), k * (1 / n1 + 1 / n2) * (n1 + n2)]
    logs = [1, l1 + l2, l1 * l2, l1 ** 2 + l2 ** 2, np.log(n1 + n2), np.log(max(L, 1e-9)) if L > 0 else 0, (l1 - l2) ** 2,
            (n1 - n2) ** 2 / (n1 * n2), (n1 - n2) ** 2 / (n1 * n2) * (l1 - l2) / (n1 - n2) if n1 != n2 else 0]
    out = [b * g for b in base for g in logs]
    out += [n1 * l1 + n2 * l2, n1 * l2 + n2 * l1, k * (l1 + l2), k * (l1 - l2) ** 2, n1 * l1 ** 2 + n2 * l2 ** 2, n1 * l1 * l2 + n2 * l1 * l2]
    return out
kernels = {
    "L Lam Lam": lambda n1, n2, n3, n4, L, X, s1, s2: L * np.log(n1 * n2) * np.log(n3 * n4),
    "L (1/n)(1/n)": lambda n1, n2, n3, n4, L, X, s1, s2: L * (1 / n1 + 1 / n2) * (1 / n3 + 1 / n4) * n1,
    "X (l1-l2)(l3-l4)": lambda n1, n2, n3, n4, L, X, s1, s2: X * np.log(n1 / n2) * np.log(n3 / n4),
    "L Lam Lam - X..": lambda n1, n2, n3, n4, L, X, s1, s2: L * np.log(n1 * n2) * np.log(n3 * n4) - X * np.log(n1 / n2) * np.log(n3 / n4),
}
rows, H = {k: [] for k in kernels}, []
for _ in range(3000):
    k = rng.exponential(1.0, 6) * (rng.random(6) < 0.95) + 1e-2
    M = np.zeros((4, 4))
    for (i, j), v in zip(PAIRS, k): M[i, j] = M[j, i] = v
    n = M.sum(1)
    if n.max() > 6 * n.min(): continue
    # no normalization of the total K: with K fixed every kernel is trivially a sum of pair functions
    for name, fn in kernels.items():
        s = 0
        for (i, j), (p, q) in CH:
            L = n[i] + n[j] - 2 * M[i, j]
            s += fn(n[i], n[j], n[p], n[q], L, M[i, p] + M[j, q] - M[i, q] - M[j, p], None, None)
        rows[name].append(s)
    H.append(np.sum([pairbasis(n[i], n[j], M[i, j]) for i, j in PAIRS], axis=0))
H = np.array(H); H = H / np.linalg.norm(H, axis=0)
U, s, _ = np.linalg.svd(H, full_matrices=False); U = U[:, s > 1e-10 * s[0]]
for name, r in rows.items():
    r = np.array(r); res = r - U @ (U.T @ r)
    print("%-18s relative residual %.2e (pair basis rank %d, samples %d)" % (name, np.linalg.norm(res) / np.linalg.norm(r), U.shape[1], len(r)))

# Curated by Paata Ivanisvili
# Test of the "moment representation": for f = sum_n f_n (Gaussian chaoses, dimension m), is the array
# T_{abce} = E f_a f_b f_c f_e / E h_a h_b h_c h_e a moment array of a positive measure on level sequences?
# For up to three levels this is equivalent to positive semidefiniteness of the moment matrix indexed by pairs (n <= n')
# (binary and ternary quartics: nonnegative = sum of squares). Entries with E h_a h_b h_c h_e = 0 are free: we only
# report the largest violation over entries that are fixed (2-level matrices are complete when all kappa > 0).
# usage: python3 moment_test.py m trials "levels"   e.g. 2 200 "1,2"
import sys
import itertools
import numpy as np
from scipy.special import roots_hermitenorm

m, trials = int(sys.argv[1]), int(sys.argv[2])
levels = [int(t) for t in sys.argv[3].split(",")]
rng = np.random.default_rng(5)
D = max(levels)
Q = 2 * D + 1
x, w = roots_hermitenorm(Q)
w = w / w.sum()
V = np.zeros((Q, D + 1))
V[:, 0] = 1
V[:, 1] = x
for a in range(1, D):
    V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
W = w
for _ in range(m - 1):
    W = np.multiply.outer(W, w)
kap = {}
for q in itertools.combinations_with_replacement(levels, 4):
    kap[q] = float((w * V[:, q[0]] * V[:, q[1]] * V[:, q[2]] * V[:, q[3]]).sum())
pairs = list(itertools.combinations_with_replacement(range(len(levels)), 2))
grid_idx = {}
for n in levels:
    grid_idx[n] = [al for al in itertools.product(range(n + 1), repeat=m) if sum(al) == n]


def component(n, kind):
    f = np.zeros((Q,) * m)
    coef = rng.standard_normal(len(grid_idx[n]))
    if kind == "sparse":
        coef *= rng.random(len(coef)) < 0.3
        if not coef.any():
            coef[rng.integers(len(coef))] = 1
    for c, al in zip(coef, grid_idx[n]):
        t = V[:, al[0]]
        for j in range(1, m):
            t = np.multiply.outer(t, V[:, al[j]])
        f += c * t
    return f


worst = 0.0
bad = 0
for t in range(trials):
    comp = [component(n, "sparse" if t % 2 else "full") * np.exp(rng.normal(0, 1)) for n in levels]
    M = np.zeros((len(pairs), len(pairs)))
    ok = np.ones_like(M, dtype=bool)
    for i, (a, b) in enumerate(pairs):
        for j, (c, e) in enumerate(pairs):
            k = kap[tuple(sorted((levels[a], levels[b], levels[c], levels[e])))]
            v = float((W * comp[a] * comp[b] * comp[c] * comp[e]).sum())
            if abs(k) < 1e-13:
                ok[i, j] = False
            else:
                M[i, j] = v / k
    if not ok.all():
        # keep only the principal block of pairs whose mutual entries are all determined
        keep = [i for i in range(len(pairs)) if ok[i, i]]
        keep = [i for i in keep if all(ok[i, j] for j in keep)]
        M = M[np.ix_(keep, keep)]
    if M.size == 0:
        continue
    d = np.sqrt(np.maximum(np.diag(M), 1e-300))
    C = M / np.outer(d, d)
    lam = np.linalg.eigvalsh((C + C.T) / 2)[0]
    if lam < worst:
        worst = lam
    if lam < -1e-9:
        bad += 1
print("m=%d levels=%s kappa=%s" % (m, levels, {k: round(v, 4) for k, v in kap.items()} if len(levels) <= 2 else "..."))
print("   trials %d, violations %d, smallest normalized eigenvalue %.3e" % (trials, bad, worst))

# Curated by Paata Ivanisvili
# Claim B2, sanity check of the size of the constant.  For orthogonal projections P (onto functions living on E) and
# Q (spectrum in Sigma) the best constant in ||f||^2 <= K (||f 1_{E^c}||^2 + ||f^ 1_{Sigma^c}||^2) is K = 1/(1-s),
# s = ||PQ|| = largest singular value.  Discretisation: Z_N, |E||Sigma| = (#E)(#Sigma)/N, sets = unions of long blocks.
# Printed: log K and log K / (|E||Sigma|); the proved growth rate is 8 log 2 = 5.545 (up to an additive constant).
import numpy as np
rng = np.random.default_rng(7)
N = 2048

def blocks(total, k, spread):
    cuts = np.sort(rng.choice(np.arange(8, total - 8), k - 1, replace=False)) if k > 1 else np.array([], dtype=int)
    lens = np.diff(np.concatenate([[0], cuts, [total]]))
    pos, out = 0, []
    for L in lens:
        out.extend(range(pos, pos + int(L)))
        pos += int(L) + (int(rng.integers(1, spread)) if spread > 1 else 0)
    return np.array(out) % N

def logK(E, S):
    F = np.exp(-2j * np.pi * np.outer(S, E) / N) / np.sqrt(N)
    G = F if F.shape[0] <= F.shape[1] else np.conj(F.T)
    s2 = np.linalg.eigvalsh(G @ np.conj(G.T))[-1]
    return -np.log(max(1 - np.sqrt(min(s2, 1 - 1e-15)), 1e-15))

print("one block each:")
for X in [1, 2, 3, 4]:
    a = int(round(np.sqrt(X * N)))
    v = logK(blocks(a, 1, 1), blocks(a, 1, 1))
    print("  |E||Sigma| = %d: log K = %.3f, rate %.3f" % (X, v, v / X))
for X in [1, 2, 3, 4]:
    a = int(round(np.sqrt(X * N)))
    best = (-1, None)
    for trial in range(150):
        k, l = int(rng.integers(1, 5)), int(rng.integers(1, 5))
        sp1, sp2 = int(rng.integers(2, 200)), int(rng.integers(2, 200))
        v = logK(blocks(a, k, sp1), blocks(a, l, sp2))
        if v > best[0]:
            best = (v, (k, l, sp1, sp2))
    print("random unions of blocks, |E||Sigma| = %d: largest log K = %.3f, rate %.3f %s" % (X, best[0], best[0] / X, best[1]))
# comb-like sets: E = p blocks of length 1/(2p') with period 1, Sigma likewise
for p in [2, 3, 4]:
    for X in [2, 4]:
        a = int(round(np.sqrt(X * N)))
        L = a // p
        E = np.concatenate([np.arange(j * 2 * L, j * 2 * L + L) for j in range(p)]) % N
        per = max(2, N // (2 * L))
        w = max(1, a * per // N)
        S = np.concatenate([np.arange(j * per, j * per + w) for j in range(max(1, a // w))]) % N
        S = np.unique(S)
        v = logK(E, S)
        XX = len(E) * len(S) / N
        print("comb: p=%d |E||Sigma| = %.2f log K = %.3f rate %.3f" % (p, XX, v, v / XX))

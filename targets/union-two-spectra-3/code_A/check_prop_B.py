# Curated by Paata Ivanisvili
# Checks for Proposition B (full curves in {0,...,p-1}^3, read in Z^3):
# (1) R <= 1 inside every block and between blocks (all pairs), V_l and U_l disjoint after removing 0 from U_l;
# (2) state statistics: max_k D_k and sum_k D_k^2 (claim: sum >= ((p-1)/2)^2/(8 p^2));
# (3) the Fourier coefficients of the half-cell lift W of w(xi) = e_p(xi1 xi2/xi3) (xi3 != 0) against the closed formula,
#     and positivity / size of the block entries of the cross matrix of (1+Re W)/2.
import sys
from collections import Counter
import numpy as np

def curves(p):
    s = np.arange(p)
    V, U = {}, {}
    for l in range(1, p):
        V[l] = np.stack([s, (l * s) % p, (l * s * s) % p], axis=1)
        u = np.stack([(-s) % p, (l * s) % p, (l * s * s) % p], axis=1)
        U[l] = u[(u != 0).any(axis=1)]
    return V, U

def diffs(A, B):
    d = (A[:, None, :] - B[None, :, :]).reshape(-1, 3)
    return [tuple(int(z) for z in x) for x in d]

def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 31
    V, U = curves(p)
    lam = list(range(1, p))
    # (1)
    worst = 0
    for S in (V, U):
        c = Counter()
        for l in lam:
            for d in diffs(S[l], S[l]):
                if d != (0, 0, 0):
                    c[(l, l, d)] += 1
        worst = max(worst, max(c.values()))
        # the within-block differences of different blocks must be different, too
        c2 = Counter()
        for l in lam:
            for d in diffs(S[l], S[l]):
                if d != (0, 0, 0):
                    c2[d] += 1
        worst = max(worst, max(c2.values()))
        for l in lam:
            for m in lam:
                if l != m:
                    c3 = Counter(diffs(S[l], S[m]))
                    worst = max(worst, max(c3.values()))
    disjoint = all(not (set(map(tuple, V[l].tolist())) & set(map(tuple, U[l].tolist()))) for l in lam)
    print("p =", p, " largest multiplicity (blocks at independent translates):", worst, " V_l, U_l disjoint:", disjoint)
    # (2)
    D = Counter()
    inj = True
    for l in lam:
        w = 0.5 / np.sqrt(len(V[l]) * len(U[l])) / len(lam)
        dd = diffs(V[l], U[l])
        inj = inj and (len(set(dd)) == len(dd))
        for d in dd:
            D[d] += w
    vals = np.array(list(D.values()))
    print(" injective:", inj, " labels:", len(vals), " <= 8p^2 =", 8 * p * p,
          " max D =", round(float(vals.max()), 5), " sum D^2 =", round(float((vals ** 2).sum()), 5),
          " bound", round(((p - 1) / 2) ** 2 / (8 * p * p), 5))
    # (3) half-cell lift: coefficient formula, checked by a direct sum over cells and exact cell integrals
    if p <= 13:
        xi = np.array([(a, b, c) for a in range(p) for b in range(p) for c in range(p)])
        inv = {c: pow(int(c), -1, p) for c in range(1, p)}
        wv = np.array([np.exp(2j * np.pi * ((a * b * inv[c]) % p) / p) if c else 0 for a, b, c in xi])
        def cell_int(kj):
            # integral over [-1/(4p), 1/(4p)] of e(-kj y) dy
            return 1.0 / (2 * p) if kj == 0 else np.sin(np.pi * kj / (2 * p)) / (np.pi * kj)
        def What_direct(k):
            ph = np.exp(-2j * np.pi * (xi @ np.array(k)) / p)
            return (wv * ph).sum() * cell_int(k[0]) * cell_int(k[1]) * cell_int(k[2])
        def What_formula(k):
            kb = [x % p for x in k]
            hat = (1.0 / p if (kb[2] + kb[0] * kb[1]) % p == 0 else 0.0) - 1.0 / p ** 2
            f = 1.0
            for kj in k:
                z = np.pi * kj / (2 * p)
                f *= 0.5 * (1.0 if kj == 0 else np.sin(z) / z)
            return hat * f
        rng = np.random.default_rng(0)
        ks = [tuple(int(z) for z in rng.integers(-p + 1, p, 3)) for _ in range(200)]
        err = max(abs(What_direct(k) - What_formula(k)) for k in ks)
        print(" half-cell formula, max error on 200 random k:", float(err))
        mn = np.inf
        for l in lam:
            for d in diffs(U[l], V[l]):
                a = What_formula(d)
                b = What_formula(tuple(-z for z in d))
                mn = min(mn, (a + b) / 4)
        print(" min over all blocks of the cross entries of (1+Re W)/2 times p:", float(mn * p), " (1/pi^3/4 =", 1 / np.pi ** 3 / 4, ")")

if __name__ == "__main__":
    main()

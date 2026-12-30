# Curated by Paata Ivanisvili
# Numerical check of Section 7 of constructor_A.md: the truncated finite-field grids violate (ARITH).
# V_l = {(s, l s, l s^2) mod p}, U_l = {(-t, l t, l t^2) mod p}, cut to the box [0,(p-1)/2]^3 and read in Z^3.
# Checks: R(V'_l) <= 1, cross multiplicities between blocks <= 1 (same for U'), injectivity of V'_l x U'_l -> K',
# and the statistics max_k D_k, sum_k D_k^2 for the state rho = N^{-1} sum_l psi_l psi_l^*.
import sys
from collections import Counter
import numpy as np

def blocks(p, nblocks):
    h = (p - 1) // 2
    s = np.arange(p)
    out = []
    lams = np.random.default_rng(1).choice(np.arange(2, p - 1), size=nblocks, replace=False)
    for l in lams:
        v = np.stack([s % p, (l * s) % p, (l * s * s) % p], axis=1)
        u = np.stack([(-s) % p, (l * s) % p, (l * s * s) % p], axis=1)
        v = v[(v <= h).all(axis=1)]
        u = u[(u <= h).all(axis=1)]
        u = u[(u != 0).any(axis=1)]  # remove the common point 0
        out.append((int(l), v, u))
    return out

def key(a):
    return [tuple(x) for x in a]

def max_rep(sets_):
    # largest number of representations of a nonzero difference inside the union of the blocks,
    # blocks placed at independent translates: within a block R(V), across blocks cross multiplicities
    worst = 0
    for i, A in enumerate(sets_):
        c = Counter()
        for a in key(A):
            for b in key(A):
                if a != b:
                    c[(a[0]-b[0], a[1]-b[1], a[2]-b[2])] += 1
        if c:
            worst = max(worst, max(c.values()))
    return worst

def max_cross(sets_, pairs):
    worst = 0
    for i, j in pairs:
        c = Counter()
        for a in key(sets_[i]):
            for b in key(sets_[j]):
                c[(a[0]-b[0], a[1]-b[1], a[2]-b[2])] += 1
        if c:
            worst = max(worst, max(c.values()))
    return worst

def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 1009
    nb = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    B = blocks(p, nb)
    sizes = [(len(v), len(u)) for _, v, u in B]
    print("p", p, "blocks", nb, "mean |V'|", np.mean([a for a, _ in sizes]), "mean |U'|", np.mean([b for _, b in sizes]), "p/8", p / 8)
    Vs = [v for _, v, _ in B]
    Us = [u for _, _, u in B]
    print("R within blocks (V, U):", max_rep(Vs[:20]), max_rep(Us[:20]))
    pairs = [(i, j) for i in range(15) for j in range(15) if i != j]
    print("cross multiplicities (V, U):", max_cross(Vs, pairs), max_cross(Us, pairs))
    D = Counter()
    inj_ok = True
    for (_, v, u) in B:
        w = 0.5 / np.sqrt(len(v) * len(u)) / len(B)
        diffs = (v[:, None, :] - u[None, :, :]).reshape(-1, 3)
        kk = key(diffs)
        if len(set(kk)) != len(kk):
            inj_ok = False
        for k in kk:
            D[k] += w
    vals = np.array(list(D.values()))
    print("V'xU' -> K' injective in every block:", inj_ok)
    print("number of labels", len(vals), "(p^2 =", p * p, ")")
    print("max D_k", vals.max(), " sum D_k^2", (vals ** 2).sum(), " sum D_k", vals.sum())

if __name__ == "__main__":
    main()

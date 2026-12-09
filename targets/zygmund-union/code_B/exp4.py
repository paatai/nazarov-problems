"""Experiment 4: rank-2 Bohr sets as test sets, and the block spread of the cross compression (Question 9.1), m = 1/4.

Part B.  For pairs (D1, D2) of frequent differences of S (and random pairs), E is the grid version of the rank-2 Bohr set
{x : (D1 x - t1) mod 1 < c, (D2 x - t2) mod 1 < c}, with c chosen so that E has exactly m*G cells (cells ranked by
max of the two fractional parts).  Such sets are outside the scope of Theorem 1.5 when D1, D2 are not commensurable.
We report lambda_1(T_E) for the pure Bohr sets, then run the monotone alternation (k = 1) from the 5 best ones.
Part C.  At the best set found, for the top singular vectors v of X_E = P_B chi_E P_A, the weights
w_d = ||X^(d) v||^2 / ||X_E v||^2 over the displacement blocks B_d = {a + d : i(a) = d}, and
n_eff = 1 / sum_d w_d^2 (number of blocks that carry v).
Usage: python3 exp4.py p seed families
"""
import sys, time, math
from collections import Counter
import numpy as np
from zyg import *
from families import *
from exp3 import nextprime, distinct_displacements


def bohr_mask(G, m_cells, D1, D2, t1, t2, a=1.0):
    """Cells of {x : (D1 x - t1) mod 1 < c, (D2 x - t2) mod 1 < c / a}, c chosen to give m_cells cells."""
    j = np.arange(G, dtype=np.int64)
    u1 = np.mod(np.mod(D1 * j, G) / G + 0.5 * D1 / G - t1, 1.0)
    u2 = np.mod(np.mod(D2 * j, G) / G + 0.5 * D2 / G - t2, 1.0)
    idx = np.argsort(np.maximum(u1, a * u2), kind="stable")[:m_cells]
    mk = np.zeros(G, dtype=bool)
    mk[idx] = True
    return mk


def block_spread(X, disp, nv=4):
    U, s, Vh = np.linalg.svd(X)
    out = []
    blocks = sorted(set(disp.tolist()))
    for l in range(min(nv, len(s))):
        y = X @ Vh[l].conj()
        tot = float(np.sum(np.abs(y) ** 2))
        w = np.array([np.sum(np.abs(y[disp == d]) ** 2) for d in blocks]) / tot
        out.append((s[l], 1.0 / float(np.sum(w ** 2)), float(w.max())))
    sblk = max(np.linalg.norm(X[disp == d], 2) for d in blocks)
    return out, sblk


def main():
    p = int(sys.argv[1])
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 21
    only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else {"rand", "distinct", "adv"}
    rng = np.random.default_rng(seed)
    m = 0.25
    A = erdos_turan(p)
    fams = [("rand", A, random_displacements(A, 2 * p, rng)),
            ("distinct", A, distinct_displacements(A, 4 * p, rng))]
    H = heavy_targets(A, 2 * p, 64)
    fams.append(("adv", A, adversarial_displacements(A, 2 * p, H, rng)))
    fams.append(("shift", A, A + 1))
    diam = max(int(max(X.max(), Y.max()) - min(X.min(), Y.min())) for _, X, Y in fams)
    G = 1 << int(math.ceil(math.log2(2 * diam + 2)) + 1)
    grid = Grid(G)
    mc = G // 4
    print("p = %d, G = %d, m = 1/4, beta = %.5e, sin(pi m)/pi = %.5e" % (p, G, beta(m), math.sin(math.pi * m) / math.pi))
    for name, X1, X2 in fams:
        if name not in only:
            continue
        assert R_of(X1) <= 1 and R_of(X2) <= 2 and not set(X1.tolist()) & set(X2.tolist())
        S = np.concatenate([X1, X2])
        n1 = len(X1)
        disp = (X2 - X1).astype(np.int64)
        t0 = time.time()
        D = (S[:, None] - S[None, :]).ravel()
        D = D[D > 0]
        top = [d for d, _ in Counter(D.tolist()).most_common(8)]
        pairs = [(top[a], top[b]) for a in range(len(top)) for b in range(a + 1, len(top))]
        pairs += [tuple(int(x) for x in rng.integers(1, diam, 2)) for _ in range(10)]
        res = []
        for D1, D2 in pairs:
            kappa = (D1 + D2) // math.gcd(D1, D2)
            if kappa < 12:
                continue
            for t1 in (0.0, 0.25, 0.5, 0.75):
                for t2 in (0.0, 0.25, 0.5, 0.75):
                    for a in (0.5, 1.0, 2.0):
                        mk = bohr_mask(G, mc, D1, D2, t1, t2, a)
                        w = np.linalg.eigvalsh(grid.gram(S, grid.fhat(mk)))
                        res.append((w[0], D1, D2, kappa, t1, t2, a, mk, w[:8]))
        res.sort(key=lambda z: z[0])
        z = res[0]
        print("%-8s #S=%d R(S)=%d #I=%d | rank-2 Bohr class (kappa >= 12): %d sets, %d pairs, %.1fs" % (
            name, len(S), R_of(S), len(set(disp.tolist())), len(res), len(set((y[1], y[2]) for y in res)), time.time() - t0))
        print("    best lam_1 = %.4e at (D1,D2) = (%d,%d), kappa = %d, t = (%.2f,%.2f), a = %.1f, arcs %d; lam_1..8 = %s" % (
            z[0], z[1], z[2], z[3], z[4], z[5], z[6], n_arcs(z[7]), " ".join("%.3e" % x for x in z[8])))
        lam1 = np.array([y[0] for y in res])
        print("    lam_1 over the class: min %.3e, 5%% quantile %.3e, median %.3e; max over class of n(<beta/2) = %d, n(<0.9beta) = %d" % (
            lam1.min(), np.quantile(lam1, 0.05), np.median(lam1),
            max(int(np.sum(y[8] < 0.5 * beta(m))) for y in res), max(int(np.sum(y[8] < 0.9 * beta(m))) for y in res)))
        best = None
        for z in res[:3]:
            val, mask, w, V = alternate(grid, S, z[7], mc, k=1, iters=40)
            print("    alternation from Bohr (%d,%d): %.3e -> %.4e, arcs %d" % (z[1], z[2], z[0], val, n_arcs(mask)))
            if best is None or val < best[0]:
                best = (val, mask)
        for d in top[:2]:
            mk = periodized_arc(grid, d, mc)
            val, mask, w, V = alternate(grid, S, mk, mc, k=1, iters=40)
            print("    baseline periodized arc d=%d: %.4e, arcs %d" % (d, val, n_arcs(mask)))
            if val < best[0]:
                best = (val, mask)
        M = grid.gram(S, grid.fhat(best[1]))
        wv = np.linalg.eigvalsh(M)
        sp, sblk = block_spread(M[n1:, :n1], disp)
        print("    best lam_1..4 = %s ; n(<beta/2) = %d ; max_d sigma_1(X^(d)) = %.4f" % (
            " ".join("%.4e" % x for x in wv[:4]), int(np.sum(wv < 0.5 * beta(m))), sblk))
        for l, (s, neff, wmax) in enumerate(sp):
            print("    sigma_%d(X_E) = %.4f  n_eff = %.2f  max block weight = %.3f" % (l + 1, s, neff, wmax))
        sys.stdout.flush()


if __name__ == "__main__":
    main()

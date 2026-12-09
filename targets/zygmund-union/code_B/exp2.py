"""Experiment 2 (counting form, Theorem 1.7(b) / Lemma S): Theta_k = inf_E (1/k) sum_{j<=k} lambda_j(T_E), m = 1/4.

If the test case had a growing bad subspace, Theta_k would go to 0 for k growing with the size.
Families as in exp1: single Sidon set (first 2p elements of A_{p'}), shift A u (A+1), random displacements
in [1, q] (q = p and 2p), adversarial displacements (T = 8, 64).  Alternation on sum_{j<=k} |f_j|^2.
"""
import sys, time, math
from collections import Counter
import numpy as np
from zyg import *
from families import *

m = float(sys.argv[1]) if len(sys.argv) > 1 else 0.25
plist = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [17, 31, 53]
klist = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [1, 4, 16]
seed = 7


def nextprime(n):
    def isp(x):
        return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))
    while not isp(n):
        n += 1
    return n


def best_k(grid, S, k, rng, extra_masks=()):
    mc = int(round(m * grid.G))
    st = starts(grid, S, mc, rng, n_random_poly=3)
    for mk in extra_masks:
        st.append(("x", mk))
    D = (S[:, None] - S[None, :]).ravel()
    D = D[D > 0]
    for d, _ in Counter(D.tolist()).most_common(4):
        st.append(("per%d" % d, periodized_arc(grid, d, mc)))
    best = None
    for name, mk in st:
        val, mask, w, V = alternate(grid, S, mk, mc, k=k, iters=40)
        if best is None or val < best[0]:
            best = (val, name, mask, w)
    return best


rng = np.random.default_rng(seed)
print("m = %.3f, beta(m) = %.4e" % (m, beta(m)))
print("%4s %10s %4s %4s %11s %11s %6s %8s" % ("p", "family", "k", "RS", "Theta_k", "lam_k", "arcs", "start"))
for p in plist:
    A = erdos_turan(p)
    fams = []
    pp = nextprime(2 * p)
    Ssid = erdos_turan(pp)[:2 * p]
    fams.append(("sidon", Ssid))
    fams.append(("shift", np.concatenate([A, A + 1])))
    for q in (p, 2 * p):
        B = random_displacements(A, q, rng)
        fams.append(("rand_q%d" % q, np.concatenate([A, B])))
    for T in (8, 64):
        H = heavy_targets(A, 2 * p, T)
        B = adversarial_displacements(A, 2 * p, H, rng)
        fams.append(("adv_T%d" % T, np.concatenate([A, B])))
    diam = max(int(S.max() - S.min()) for _, S in fams)
    G = 1 << int(math.ceil(math.log2(2 * diam + 2)) + 1)
    grid = Grid(G)
    for name, S in fams:
        RS = R_of(S)
        for k in klist:
            if k > len(S) // 2:
                continue
            t0 = time.time()
            val, st, mask, w = best_k(grid, S, k, rng)
            print("%4d %10s %4d %4d %11.4e %11.4e %6d %8s  (%.1fs)" % (
                p, name, k, RS, val / k, w[-1], n_arcs(mask), st, time.time() - t0), flush=True)

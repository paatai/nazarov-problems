"""Experiment 1: inf_E lambda_min(T_E) at m = 1/4 for test-case families of increasing size.

Families: A = A_p (Erdos-Turan), B = {a + i(a)} with
  'shift'  : i = 1 (Theorem 1.2 case),
  'rand'   : i(a) uniform in [1, q],
  'adv'    : i chosen greedily so that unanchored pairs (a', b_a) have differences in a target set H
             (the T differences r with the largest number of potential hits #{d <= q : r - d in A - A}).
For each configuration: alternating minimization from 6 standard starts, from sublevel sets of
anchored-antisymmetric functions sum c_a (e_a - e_{b_a}), from sublevel sets of sum_{r in H} cos(2 pi r x),
and from periodized arcs for the 6 most frequent differences of A u B.
Output: min value found, arcs of the best set, Kun (max unanchored multiplicity), R(A u B), #i(A).
"""
import sys, time, math
from collections import Counter
import numpy as np
from zyg import *
from families import *

m = float(sys.argv[1]) if len(sys.argv) > 1 else 0.25
plist = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [11, 17, 23, 31, 41, 53]
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1


def run(S, A, B, H, grid, m, rng, label):
    G = grid.G
    mc = int(round(m * G))
    extra = []
    for t in range(2):
        c = rng.standard_normal(len(A)) + 1j * rng.standard_normal(len(A))
        C = np.concatenate([c, -c])[:, None]
        extra.append(("antisym%d" % t, C))
    st = starts(grid, S, mc, rng, extra=extra)
    if H:
        xs = (np.arange(G) + 0.5) / G
        u = np.zeros(G)
        for r in H:
            u += np.cos(2 * np.pi * r * xs)
        idx = np.argpartition(u, mc - 1)[:mc]
        mk = np.zeros(G, bool)
        mk[idx] = True
        st.append(("Hsub", mk))
    D = (S[:, None] - S[None, :]).ravel()
    D = D[D > 0]
    for d, _ in Counter(D.tolist()).most_common(6):
        st.append(("per%d" % d, periodized_arc(grid, d, mc)))
    best = None
    for name, mk in st:
        val, mask, w, V = alternate(grid, S, mk, mc)
        if best is None or val < best[0]:
            best = (val, name, mask, V)
    return best


rng = np.random.default_rng(seed)
print("m = %.3f, beta(m) = %.6e, seed = %d" % (m, beta(m), seed))
print("%4s %5s %6s %10s %5s %4s %4s %4s %4s %8s %6s %s" % ("p", "q", "mode", "inf_lam", "arcs", "Kun", "RS", "nI", "|S|", "start", "time", "T"))
for p in plist:
    A = erdos_turan(p)
    diam = int(A.max() - A.min()) + 4 * p
    G = 1 << int(math.ceil(math.log2(2 * diam + 2)) + 1)
    grid = Grid(G)
    for q in sorted(set([2, 8, p, 2 * p])):
        configs = [("rand", None, 0)]
        for T in (1, 8, 64):
            configs.append(("adv", T, T))
        if q == 2:
            configs.insert(0, ("shift", None, 0))
        for mode, T, _ in configs:
            t0 = time.time()
            if mode == "shift":
                B = A + 1
                H = []
            elif mode == "rand":
                B = random_displacements(A, q, rng)
                H = []
            else:
                H = heavy_targets(A, q, T)
                B = adversarial_displacements(A, q, H, rng)
            S = np.concatenate([A, B])
            info = describe(A, B)
            val, name, mask, V = run(S, A, B, H, grid, m, rng, mode)
            print("%4d %5d %6s %10.3e %5d %4d %4d %4d %4d %8s %6.1f %s" % (
                p, q, mode, val, n_arcs(mask), info["Kun"], info["RS"], info["nI"], len(S), name,
                time.time() - t0, T if T else "-"), flush=True)

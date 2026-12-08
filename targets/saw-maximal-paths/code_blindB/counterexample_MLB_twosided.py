"""U-turn counterexample to (L1) even under a two-sided deficit condition (d = 2, R = 2, n = 10, Theta = {0,1}).

pi    = (0,0),(1,0),(1,-1),(2,-1),(3,-1),(3,0),(3,1),(2,1),(1,1),(0,1),(-1,1); y = pi_6 = (3,1), y* = (2,0).
sigma = (0,0),(0,1),(1,1),(1,0),(1,-1),(2,-1),(3,-1),(3,-2),(4,-2),(5,-2),(6,-2): enters the strand at pi_8 = (1,1),
hops to pi_1 = (1,0), follows the first half and leaves the box below, never touching y.
Search over omega = 1 on subsets of (pi u sigma) minus the two deficit sites (1,0), (1,1); keep the smallest.
"""
import itertools
import numpy as np
from saw_tools import SAWSet, ystar, free_turns, box
from recount_B5 import saws as saws_pure

n, R = 10, 2
pi = ((0, 0), (1, 0), (1, -1), (2, -1), (3, -1), (3, 0), (3, 1), (2, 1), (1, 1), (0, 1), (-1, 1))
sigma = ((0, 0), (0, 1), (1, 1), (1, 0), (1, -1), (2, -1), (3, -1), (3, -2), (4, -2), (5, -2), (6, -2))
k = 6
y, ys = pi[k], ystar(pi, k)
B = box(y, R)
Bset = set(B)
piset = set(pi)
strand = [j for j, v in enumerate(pi) if v in Bset]
assert strand == list(range(strand[0], strand[-1] + 1)) and strand[0] > 0 and strand[-1] < n and R < k < n - R
assert k in free_turns(pi) and ys not in set(sigma)
S = SAWSet(n, 2, pad=R + 2)
g = S.grid
deficit = {(1, 0), (1, 1)}
must_one = {y}
cand = sorted((set(pi) | set(sigma)) - deficit - must_one - {ys})
best = None
for r in range(len(cand) + 1):
    for sub in itertools.combinations(cand, r):
        ones = set(sub) | must_one
        om = np.zeros(g.size)
        for v in ones:
            om[g.idx(v)] = 1.0
        W = S.weights(om)
        if W[S.pos[pi]] < W.max():
            continue
        h1 = sum(1 - om[g.idx(pi[j])] for j in strand if j < k)
        h2 = sum(1 - om[g.idx(pi[j])] for j in strand if j > k)
        if h1 < 1 or h2 < 1:
            continue
        ones2 = (ones - Bset) | {z for z in B if z in piset and z != y}
        om2 = np.zeros(g.size)
        for v in ones2:
            om2[g.idx(v)] = 1.0
        W2 = S.weights(om2)
        if W2[S.pos[pi]] < W2.max():
            best = (ones, ones2, W.max(), W2.max(), W2[S.pos[pi]], W2[S.pos[sigma]], h1, h2)
            break
    if best:
        break
if best is None:
    print("no instance among the", 2 ** len(cand), "configurations: omega supported on (pi u sigma), omega_y = 1, deficits at (1,0),(1,1)")
    print("the U-turn counterexample uses omega off (pi u sigma) -> see uturn_example.json / verify_dump.py")
    raise SystemExit(0)
ones, ones2, M, M2, Wpi2, Wsig2, h1, h2 = best
print("y =", y, " y* =", ys, " box =", (min(B), max(B)), " strand indices", strand)
print("omega = 1 exactly on", sorted(ones))
print("deficit before y:", h1, " deficit after y:", h2, " g_y =", h1 + h2)
print("[vectorised] M_10(omega) =", M, " M_10(omega') =", M2, " W'_pi =", Wpi2, " W'_sigma =", Wsig2)
L = list(saws_pure(n))
wt = lambda w, o: sum(1 for v in w if v in o)
print("[pure]       M_10(omega) =", max(wt(w, ones) for w in L), " W_pi =", wt(pi, ones), " W_sigma =", wt(sigma, ones),
      " M_10(omega') =", max(wt(w, ones2) for w in L), " W'_pi =", wt(pi, ones2), " W'_sigma =", wt(sigma, ones2))

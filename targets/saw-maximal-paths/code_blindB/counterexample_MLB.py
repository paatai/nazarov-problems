"""Explicit counterexample to (L1) of (ML-B) with S = {y}, d = 2, R = 2, n = 10, Theta = {0,1}.

pi    = (0,0),(1,0),(2,0),(3,0),(4,0),(4,1),...,(4,6);  y = pi_4 = (4,0), y* = (3,1); B_2(y) = [2,6] x [-2,2].
omega = 1 exactly on (0,0),(1,0),(3,0),(4,0),(4,1),(4,2),(2,-5),(2,-6),(2,-7),(2,-8).
Competitor sigma = (0,0),(1,0),(2,0),(2,-1),...,(2,-8) shares the corridor vertex (2,0) (omega = 0) and avoids y.
Two independent evaluations: vectorised (saw_tools) and pure Python (recount_B5.saws).
"""
import numpy as np
from saw_tools import SAWSet, ystar, free_turns, box
from recount_B5 import saws as saws_pure

n, R = 10, 2
pi = ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0)) + tuple((4, j) for j in range(1, 7))
sigma = ((0, 0), (1, 0), (2, 0)) + tuple((2, -j) for j in range(1, 9))
ones = {(0, 0), (1, 0), (3, 0), (4, 0), (4, 1), (4, 2), (2, -5), (2, -6), (2, -7), (2, -8)}
k = 4
y, ys = pi[k], ystar(pi, k)
B = box(y, R)
Bset = set(B)
piset = set(pi)
strand = [j for j, v in enumerate(pi) if v in Bset]
print("y =", y, " y* =", ys, " free turn:", k in free_turns(pi))
print("pi ∩ B_R(y) indices:", strand, " single strand:", strand == list(range(strand[0], strand[-1] + 1)),
      " R < k < n-R:", R < k < n - R)
omega = {v: 1.0 for v in ones}
gy = sum(1 - omega.get(z, 0.0) for z in B if z in piset and z != y)
print("g_y =", gy, " omega_y =", omega.get(y, 0.0), " omega_y* =", omega.get(ys, 0.0))
ones2 = (ones - Bset) | {z for z in B if z in piset and z != y}

# vectorised
S = SAWSet(n, 2, pad=R + 2)
g = S.grid
om = np.zeros(g.size)
for v in ones:
    om[g.idx(v)] = 1.0
om2 = np.zeros(g.size)
for v in ones2:
    om2[g.idx(v)] = 1.0
W, W2 = S.weights(om), S.weights(om2)
print("[vectorised] M_10(omega) =", W.max(), " W_pi =", W[S.pos[pi]], " W_sigma =", W[S.pos[sigma]],
      " |Pi_max(omega)| =", int((W == W.max()).sum()))
print("[vectorised] M_10(omega') =", W2.max(), " W'_pi =", W2[S.pos[pi]], " W'_sigma =", W2[S.pos[sigma]],
      " pi in Pi_max(omega'):", W2[S.pos[pi]] == W2.max())

# pure python
L = list(saws_pure(n))
wt = lambda w, o: sum(1 for v in w if v in o)
M1 = max(wt(w, ones) for w in L)
M2 = max(wt(w, ones2) for w in L)
print("[pure]       M_10(omega) =", M1, " M_10(omega') =", M2, " W'_pi =", wt(pi, ones2), " W'_sigma =", wt(sigma, ones2))

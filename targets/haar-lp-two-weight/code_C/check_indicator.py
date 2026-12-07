"""Evidence for the correction in Prop. 3.3 of constructor_C.md: completed crossings of [a, sqrt2 a] by the
martingale 1/<w> along random dyadic paths; counts violations of D_a <= U_a + 1[M0 >= sqrt2 a] (constructor B, Prop. 7.1)
and of the corrected D_a <= U_a + 1[a < M0]. Usage: python3 check_indicator.py
"""
import math, sys, numpy as np
sys.path.insert(0, "/workspace/targets/haar-lp-two-weight/code_C")
sys.path.insert(0, "/workspace/targets/haar-lp-two-weight/code_B")
from check_chain import crossings
from conds import averages
from search import build
rng = np.random.default_rng(5)
bad_B = bad_C = tot = 0
example = None
for trial in range(30):
    n = 9
    th = 2.0 * rng.standard_normal((2, 2 ** n - 1))
    v, w = build(th, n); s = 2.0 ** rng.uniform(-3, 3)
    Y = averages(w)
    for x in range(2 ** n):
        M = s * np.array([1.0 / Y[k][x >> (n - k)] for k in range(n + 1)])
        avals = 2.0 ** (np.arange(-40, 41) / 2)
        U, D = crossings(M, avals)
        tot += len(avals)
        vb = D > U + (M[0] >= math.sqrt(2) * avals)
        vc = D > U + (avals < M[0])
        bad_B += int(vb.sum()); bad_C += int(vc.sum())
        if vb.any() and example is None:
            j = int(np.argmax(vb)); example = (avals[j], M[0], M[:6])
print("pairs (a,path) tested", tot, "violations of B's D_a<=U_a+1[M0>=sqrt2 a]:", bad_B, "; of corrected D_a<=U_a+1[a<M0]:", bad_C)
print("example a, M0, path start:", example)

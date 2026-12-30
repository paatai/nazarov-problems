# Curated by Paata Ivanisvili
# Theorem 4(a): two patterns with the lengths of test_thm4_layout.py, seed 5. The first version of tree_solver.py (60-node quadrature, not
# accurate for vertices that are close together) had found no solution for them; the corrected version finds them also from the starts.
# Continuation in the lengths from a symmetric tree (all lengths 1) to these lengths; the pattern is checked on the way.
import numpy as np
from tree_solver import Tree

rng = np.random.default_rng(5)
L = lambda: float(rng.uniform(0.5, 1.6))


def foot(l):
    return Tree([[0, 2, 1, 3], [0], [1], [2, 4], [3, 5], [4, 6], [6], [5, 7], [7]],
                [('h', 0, 1, l[0]), ('h', 0, 2, l[1]), ('v', 0, 3, l[2]), ('v', 0, 4, l[3]), ('v', 5, 3, l[4]), ('v', 7, 4, l[5]),
                 ('h', 5, 6, l[6]), ('h', 7, 8, l[7])])


def hdhd(l):
    return Tree([[0, 2, 1, 3], [0], [1], [2, 4], [3, 5], [4], [5]],
                [('h', 0, 1, l[0]), ('h', 0, 2, l[1]), ('v', 3, 0, l[2]), ('v', 4, 0, l[3]), ('h', 3, 5, l[4]), ('h', 4, 6, l[5])])


l_foot = [L() for _ in range(8)]
_ = [L() for _ in range(7)]          # line from saddle to saddle
_ = [L() for _ in range(6)]          # monkey saddle
l_hdhd = [L() for _ in range(6)]

for name, mk, lt, lay, fix in (
        ('foot with (h,up,h,up)', foot, l_foot, np.array([0, 1, -1, 1j, -1j, 2j, 3j, -2j, -3j]), (2, 1)),
        ('(h,down,h,down)', hdhd, l_hdhd, np.array([0, 1, -1, 1j, -1j, 2j, -2j]), (2, 1))):
    lt = np.array(lt)
    # symmetric start: all lengths 1
    T = mk(np.ones(len(lt)))
    z0 = (lay - lay[fix[0]]) / (lay[fix[1]] - lay[fix[0]])
    z, res = T.solve(z0, fix)
    print(name, 'target lengths', np.round(lt, 3))
    print('   start: residual %.1e' % res, T.check(z))
    n = 40
    for i in range(1, n + 1):
        T = mk(1 + (lt - 1) * i / n)
        z, res = T.solve(z, fix)
        if i % 10 == 0 or res > 1e-9:
            print(f'   step {i}/{n}: residual {res:.1e}', T.check(z))
    print('   vertices', np.round(z, 5))

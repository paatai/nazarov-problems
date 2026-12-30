# Curated by Paata Ivanisvili
# test_thm4.py, seed 3: the random starts gave no solution with the pattern for "path h v v h" and "two arcs, generic".
# Continuation in the lengths from the tree with all lengths 1 to exactly these lengths.
import numpy as np
import sys
sys.argv = ['x', '3', '0']
import test_thm4 as t4            # patterns() draws the lengths; with ntry = 0 nothing is solved on import
from tree_solver import Tree

t4.rng = np.random.default_rng(3)
P = t4.patterns()
r2 = np.random.default_rng(1)
lay = {'path h v v h': np.array([0, 1, 0.3, 0.7, 0.5]),
       'two arcs, generic (6 edges)': np.array([-1, 1, 0, 1 + 2j, -1 + 2j, 2j, 1j])}
for name, l0 in lay.items():
    T, fix = P[name]
    lt = np.array([e[3] for e in T.edges])
    mk = lambda l: Tree(T.cyc, [(e[0], e[1], e[2], float(x)) for e, x in zip(T.edges, l)])
    T1 = mk(np.ones(len(lt)))
    start = None
    for a in range(400):
        z0 = l0 + 0.002 * a * (r2.normal(size=T.V) + 1j * r2.normal(size=T.V))
        z0 = (z0 - z0[fix[0]]) / (z0[fix[1]] - z0[fix[0]])
        with np.errstate(all='ignore'):
            z, res = T1.solve(z0, fix)
            if res < 1e-9 and T1.check(z)[0]:
                start = z
                break
    print(name, 'target lengths', np.round(lt, 4), '; symmetric start:', None if start is None else np.round(start, 4))
    if start is None:
        continue
    z, bad = start, 0
    for i in range(1, 41):
        Ti = mk(1 + (lt - 1) * i / 40)
        z, res = Ti.solve(z, fix)
        ok = Ti.check(z)
        bad += (not ok[0]) or res > 1e-9
    print(f'   steps with a wrong pattern or a residual > 1e-9: {bad} of 40; at the target: residual {res:.1e}', ok)
    print('   vertices', np.round(z, 5))

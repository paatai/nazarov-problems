# Curated by Paata Ivanisvili
# The pattern "right-angled corner (h,h,down) + arc" for the lengths of test_loop_4_to_2.py: continuation from the tree with all lengths 1.
import numpy as np
from tree_solver import Tree
rng = np.random.default_rng(11)
L = lambda: float(rng.uniform(0.5, 1.5))
_ = [L() for _ in range(3)]
lt = np.array([L() for _ in range(4)])
mk = lambda l: Tree([[0], [1], [0, 1, 2], [2, 3], [3]], [('h', 2, 0, l[0]), ('h', 2, 1, l[1]), ('v', 3, 2, l[2]), ('h', 3, 4, l[3])])
T = mk(np.ones(4)); fix = (0, 1)
r2 = np.random.default_rng(3)
start = None
for a in range(600):
    z0 = r2.normal(size=5) + 1j * r2.normal(size=5); z0[0], z0[1] = 0, 1
    with np.errstate(all='ignore'):
        z, res = T.solve(z0, fix)
        if res < 1e-9 and T.check(z)[0]:
            start = z; break
print('target lengths', np.round(lt, 4), '; start (all lengths 1) found after', a + 1, 'random starts:', np.round(start, 5))
z = start
for i in range(1, 41):
    T = mk(1 + (lt - 1) * i / 40)
    z, res = T.solve(z, fix)
    ok = T.check(z)
    if i % 8 == 0 or not ok[0] or res > 1e-9:
        print(f'step {i}: residual {res:.1e}', ok)
print('vertices', np.round(z, 6))
np.save('/tmp/corner.npy', z)

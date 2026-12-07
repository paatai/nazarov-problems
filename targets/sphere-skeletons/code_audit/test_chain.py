"""Nested chains (Sec. 5.4) and the icosahedron edge-midpoint Hessian (Sec. 5.2 step (3))."""
import numpy as np
from crit import istereo, shess, sgrad
from skel import classify
from test_families import chart, platonic, show
rng = np.random.default_rng(12)
for N in [3, 4, 5, 6]:
    b = np.sort(rng.uniform(-1, 1.5, N))
    if abs(b.sum()) < 0.1:
        b[-1] += 0.3
    for eps in (0.1, 0.03):
        show('nested chain N=%d eps=%.2f' % (N, eps), classify(chart(eps * b)),
             dict(M=1, S=N - 1, maxdeg=[2 * (N - 1)], facedeg=sorted([1, 1] + [2] * (N - 2))))
a = platonic('icosa')
x0 = np.array([0, 0, 1.0])
print('icosa edge midpoint e3: |grad|=%.1e' % np.linalg.norm(sgrad(x0, a)), 'eig', np.linalg.eigvalsh(shess(x0, a)[0]))

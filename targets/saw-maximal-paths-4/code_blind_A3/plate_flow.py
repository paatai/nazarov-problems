"""Evidence for step 5 (level 2): the largest number F of disjoint open crossings of a flat plate (bottom to top)
in site percolation is of the order of the area and has small fluctuations; so for a plate and its translate
the values are close, and 2F is far larger than the value of the translate.
Usage: python3 plate_flow.py"""
import numpy as np, sys
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow


def flow(open_):
    shape = open_.shape
    n = open_.size
    idx = np.arange(n).reshape(shape)
    S, T = 2 * n, 2 * n + 1
    r, c = [], []
    o = open_.ravel()
    k = np.nonzero(o)[0]
    r.append(k); c.append(n + k)                      # vertex capacity 1: in-node k -> out-node n+k
    for ax in range(len(shape)):
        a = np.take(idx, range(shape[ax] - 1), ax).ravel()
        b = np.take(idx, range(1, shape[ax]), ax).ravel()
        m = o[a] & o[b]
        a, b = a[m], b[m]
        r += [n + a, n + b]; c += [b, a]
    bot = np.take(idx, 0, len(shape) - 1).ravel()
    top = np.take(idx, shape[-1] - 1, len(shape) - 1).ravel()
    bot, top = bot[o[bot]], top[o[top]]
    r += [np.full(len(bot), S), n + top]; c += [bot, np.full(len(top), T)]
    r, c = np.concatenate(r), np.concatenate(c)
    A = csr_matrix((np.ones(len(r), dtype=np.int32), (r, c)), shape=(2 * n + 2, 2 * n + 2))
    return maximum_flow(A, S, T).flow_value


rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
for d, p, shape, reps in ((2, 0.62, (200, 16), 60), (2, 0.65, (400, 20), 40), (2, 0.8, (400, 20), 40),
                          (3, 0.36, (40, 40, 10), 30), (3, 0.40, (40, 40, 10), 30), (3, 0.6, (40, 40, 10), 30)):
    v = np.array([flow(rng.random(shape) < p) for _ in range(reps)], dtype=float)
    area = np.prod(shape[:-1])
    print(f"d={d} p={p} plate {'x'.join(map(str, shape))}: mean F/area = {v.mean()/area:.4f}, "
          f"sd/mean = {v.std(ddof=1)/v.mean():.3f}, max/min over {reps} samples = {v.max()/v.min():.2f}", flush=True)

"""Sanity check of Proposition 5.1 for n = 3 and K = cube (floating point; evidence only).

E is a random subset, a small sub-cube, or a thin plate, of density delta in the cube Q (half side 12
cells) in a box of 65^3 cells.  Functions are extended by 0 outside the box, so the computed iterates
are lower bounds for the iterates of the (lattice) operator.  Printed: min over Q of M^N 1_E divided by
delta^{1/3}; it must stay bounded from below, while for N = 1 it is of the order delta^{2/3}.
Run: nice -n 10 python3 local_cube3.py
"""
import numpy as np

rng = np.random.default_rng(5)
n, c, h = 65, 32, 12


def box(cs, r):
    """averages over cubes of half side r, from the padded cumulative sum cs (pad = P on each side)"""
    P = (cs.shape[0] - 1 - n) // 2
    lo, hi = P - r, P + r + 1
    s = lambda a, b, d: cs[a:a + n, b:b + n, d:d + n]
    v = (s(hi, hi, hi) - s(lo, hi, hi) - s(hi, lo, hi) - s(hi, hi, lo)
         + s(lo, lo, hi) + s(lo, hi, lo) + s(hi, lo, lo) - s(lo, lo, lo))
    return v / (2 * r + 1)**3


def M(u, radii):
    P = max(radii) + 1
    f = np.pad(u, P)
    cs = np.zeros(tuple(m + 1 for m in f.shape)); cs[1:, 1:, 1:] = f.cumsum(0).cumsum(1).cumsum(2)
    out = u.copy()
    for r in radii:
        np.maximum(out, box(cs, r), out=out)
    return out


radii = list(range(1, 13)) + [14, 16, 19, 22, 26, 31]
Q = (slice(c - h, c + h + 1),) * 3
for name in ('random', 'cube', 'plate'):
    for delta in (1 / 8, 1 / 64, 1 / 512):
        m = 2 * h + 1
        q = np.zeros((m, m, m))
        if name == 'random':
            q[:] = rng.random((m, m, m)) < delta
        elif name == 'cube':                      # in a corner of Q: the farthest position
            a = max(1, round(m * delta**(1 / 3))); q[:a, :a, :a] = 1
        else:
            a = max(1, round(m * delta)); w = max(1, round(m * (delta * m / a)**0.5)); q[:a, :w, :w] = 1
        E = np.zeros((n, n, n)); E[Q] = q
        d = q.mean()
        u, row = E, []
        for N in range(1, 25):
            u = M(u, radii)
            if N in (1, 4, 12, 24):
                row.append('N=%d: %.3f' % (N, u[Q].min() / d**(1 / 3)))
        print('%-6s density %.5f  min_Q M^N 1_E / density^(1/3):  %s' % (name, d, '  '.join(row)))

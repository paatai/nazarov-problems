"""Independent brute-force tools for the hostile audit (d = 2).

SAWs of n steps from the origin are enumerated once by an explicit-stack DFS and stored as an integer
array of flat grid indices, so that path weights for many configurations are cheap: W = w[P].sum(1).
"""
import numpy as np

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


class Grid:
    def __init__(self, half):
        self.h = half
        self.L = 2 * half + 1

    def idx(self, x, y):
        return (x + self.h) * self.L + (y + self.h)

    def xy(self, i):
        return (i // self.L - self.h, i % self.L - self.h)


def enumerate_saws(n, grid):
    """All SAWs of n steps from (0,0), as an int array of shape (c_n, n+1) of flat indices."""
    out = []
    path = [(0, 0)]
    on = {(0, 0)}
    stack = [iter(DIRS)]
    while stack:
        if len(path) == n + 1:
            out.append([grid.idx(*p) for p in path])
            stack.pop()
            on.discard(path.pop())
            continue
        it = stack[-1]
        nxt = None
        for d in it:
            q = (path[-1][0] + d[0], path[-1][1] + d[1])
            if q not in on:
                nxt = q
                break
        if nxt is None:
            stack.pop()
            on.discard(path.pop())
            if not path:
                break
            continue
        path.append(nxt)
        on.add(nxt)
        stack.append(iter(DIRS))
    return np.array(out, dtype=np.int64)


def turns(path_xy):
    """List of (k, y, ystar, free) for the turns of a path given as a list of (x,y)."""
    s = set(path_xy)
    res = []
    for k in range(1, len(path_xy) - 1):
        a, b, c = path_xy[k - 1], path_xy[k], path_xy[k + 1]
        if (b[0] - a[0], b[1] - a[1]) != (c[0] - b[0], c[1] - b[1]):
            ys = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
            res.append((k, b, ys, ys not in s))
    return res


def box(c, R):
    return {(c[0] + i, c[1] + j) for i in range(-R, R + 1) for j in range(-R, R + 1)}


def is_saw(p):
    if len(set(p)) != len(p):
        return False
    return all(abs(p[i][0] - p[i + 1][0]) + abs(p[i][1] - p[i + 1][1]) == 1 for i in range(len(p) - 1))

"""Finite-difference test of Theorem 1 on unions of squares.

Problem:  Lap V = -2 in D,  dV/dn = 0 on the boundary,  one point sink on the
boundary that absorbs the whole flux 2|D|.  Cell-centred five-point scheme with
mirror (Neumann) boundary; the sink sits in one boundary cell.

Critical points are found with the piecewise-linear index: for an interior cell
the values on the 6-ring of the standard triangulation are compared with the
centre; 0 sign changes = extremum (index +1), 2 = regular, 4 = saddle (index -1).

The code also prints  min |grad V| / dist(z, boundary)  over interior cells.
Positive controls (where interior critical points must be seen): an annular
domain, two sinks, and a source term that is not constant.
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.ndimage import distance_transform_edt, label

RING = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]


def rects(rs, h):
    """mask of the union of rectangles (x0,x1,y0,y1); all corners multiples of h"""
    X = max(r[1] for r in rs)
    Y = max(r[3] for r in rs)
    nx, ny = int(round(X / h)), int(round(Y / h))
    M = np.zeros((nx, ny), bool)
    for x0, x1, y0, y1 in rs:
        M[int(round(x0 / h)):int(round(x1 / h)), int(round(y0 / h)):int(round(y1 / h))] = True
    return M


def simply_connected(M):
    P = np.pad(M, 1)
    _, a = label(P)
    _, b = label(~P, structure=np.ones((3, 3)))
    return a == 1 and b == 1


def solve(M, sinks, h, src=None):
    """sinks: list of (i,j,weight), the weights sum to 1; src: source density (default 2)"""
    idx = -np.ones(M.shape, int)
    idx[M] = np.arange(M.sum())
    n = M.sum()
    I, J = np.nonzero(M)
    f = np.full(n, 2.0) if src is None else src[M].astype(float)
    b = f * h * h
    total = b.sum()
    for (i, j, w) in sinks:
        assert M[i, j]
        b[idx[i, j]] -= w * total
    rows, cols, vals = [], [], []
    diag = np.zeros(n)
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        A, B = I + di, J + dj
        ok = (A >= 0) & (A < M.shape[0]) & (B >= 0) & (B < M.shape[1])
        ok[ok] = M[A[ok], B[ok]]
        k = np.nonzero(ok)[0]
        rows.append(k)
        cols.append(idx[A[k], B[k]])
        vals.append(-np.ones(len(k)))
        diag[k] += 1
    rows.append(np.arange(n)); cols.append(np.arange(n)); vals.append(diag)
    L = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    # -Lap V = src :  L V = b ; fix V at one cell
    keep = np.arange(1, n)
    lu = spla.splu(L[keep][:, keep].tocsc())
    v = np.zeros(n)
    v[1:] = lu.solve(b[1:])
    r = np.abs(L @ v - b).max()
    V = np.full(M.shape, np.nan)
    V[M] = v
    return V, r


def interior_critical(M, V, margin=2):
    """PL critical cells whose distance to the complement is at least `margin` cells"""
    P = np.pad(M, 1)
    dist = distance_transform_edt(P)[1:-1, 1:-1]
    ok = dist >= margin
    ok[0, :] = ok[-1, :] = ok[:, 0] = ok[:, -1] = False
    I, J = np.nonzero(ok)
    s = np.stack([V[I + a, J + b] > V[I, J] for a, b in RING])
    ch = (s != np.roll(s, 1, axis=0)).sum(0)
    ext = [(int(i), int(j), 'ext') for i, j in zip(I[ch == 0], J[ch == 0])]
    sad = [(int(i), int(j), 'sad') for i, j in zip(I[ch >= 4], J[ch >= 4])]
    gx = (V[I + 1, J] - V[I - 1, J]) / 2
    gy = (V[I, J + 1] - V[I, J - 1]) / 2
    g = np.hypot(gx, gy)
    return ext + sad, g, (dist[I, J] - 0.5)


def report(name, M, sinks, h, src=None, margin=2):
    V, r = solve(M, sinks, h, src)
    crit, g, d = interior_critical(M, V, margin)
    # g is |grad V| * h , d is distance in cells => ratio |grad V|/dist = g/(h*h*d)
    ratio = (g / (h * h * d)).min()
    print(f"{name:46s} cells={M.sum():7d} sc={str(simply_connected(M)):5s} "
          f"int.crit={len(crit):3d} min|gradV|/dist={ratio:9.4f} res={r:.1e} {crit[:4]}")
    sys.stdout.flush()
    return V, crit


def main():
    h = 1 / 32
    c = lambda x: int(round(x / h))
    print("--- simply connected domains, one boundary sink (expected: int.crit = 0) ---")
    M = rects([(0, 10, 0, 1)], h)
    for nm, s in (("end", (c(10) - 1, c(.5))), ("middle of long side", (c(5), 0)), ("corner", (0, 0)), ("long side x=1.3", (c(1.3), c(1) - 1))):
        report("corridor 10x1, sink " + nm, M, [(s[0], s[1], 1.)], h)
    M = rects([(0, 4, 0, 1), (3, 4, 0, 4), (0, 4, 3, 4), (0, 1, 1.5, 4), (0, 2.5, 1.5, 2.5)], h)
    for nm, s in (("outer end", (0, c(.5))), ("inner end", (c(2.5) - 1, c(2))), ("half way", (c(4) - 1, c(2.2))), ("re-entrant corner", (c(3) , c(1)))):
        report("spiral corridor, sink " + nm, M, [(s[0], s[1], 1.)], h)
    M = rects([(0, 3, 0, 3), (3, 5, 1.375, 1.625), (5, 8, 0, 3)], h)
    for nm, s in (("far wall", (0, c(1.5))), ("next to neck", (c(3) - 1, c(1.25))), ("in the neck", (c(4), c(1.375))), ("corner", (0, 0)), ("neck mouth", (c(3), c(1.375)))):
        report("two rooms + neck, sink " + nm, M, [(s[0], s[1], 1.)], h)
    M = rects([(0, 3, 0, 3), (3, 5, 0, .125), (5, 8, 0, 3), (6, 6.125, 3, 5), (5, 8, 5, 8), (1, 1.125, 3, 5), (0, 3, 5, 8)], h)
    for nm, s in (("room 1", (0, c(1.5))), ("room 4 top", (c(6.5), c(8) - 1)), ("room 3", (c(1.5), c(8) - 1)), ("neck", (c(4), 0))):
        report("four rooms, sink " + nm, M, [(s[0], s[1], 1.)], h)
    M = rects([(0, 8, 0, .5)] + [(k, k + .5, 0, 3) for k in range(8)], h)
    for nm, s in (("tooth end", (c(3.25), c(3) - 1)), ("spine", (c(4.75), 0)), ("spine end", (c(8) - 1 - c(.5) , 0))):
        report("comb with 8 teeth, sink " + nm, M, [(s[0], s[1], 1.)], h)
    M = rects([(0, 6, 2, 2.5), (2.5, 3, 0, 5)], h)
    for nm, s in (("arm end", (0, c(2.25))), ("crossing corner", (c(2.5) - 1, c(2)))):
        report("cross, sink " + nm, M, [(s[0], s[1], 1.)], h)

    print("--- random simply connected polyominoes (blocks of 8x8 cells) ---")
    rng = np.random.default_rng(1)
    worst = np.inf
    ncrit = 0
    trials = 60
    for t in range(trials):
        B = np.zeros((14, 14), bool)
        B[7, 7] = True
        target = rng.integers(20, 90)
        for _ in range(6000):
            if B.sum() >= target:
                break
            i, j = rng.integers(1, 13, 2)
            if B[i, j] or not (B[i - 1, j] | B[i + 1, j] | B[i, j - 1] | B[i, j + 1]):
                continue
            C = B.copy(); C[i, j] = True
            if simply_connected(C):
                B = C
        M = np.kron(B, np.ones((8, 8), bool)).astype(bool)
        P = np.pad(M, 1)
        bd = M & ~(P[:-2, 1:-1] & P[2:, 1:-1] & P[1:-1, :-2] & P[1:-1, 2:])
        I, J = np.nonzero(bd)
        k = rng.integers(len(I))
        V, r = solve(M, [(I[k], J[k], 1.)], 1 / 8)
        crit, g, d = interior_critical(M, V)
        ncrit += len(crit)
        worst = min(worst, (g / d).min() * 64)
    print(f"{trials} random polyominoes: interior critical cells in total = {ncrit}, min |gradV|/dist = {worst:.4f}")

    print("--- positive controls (interior critical points must be detected) ---")
    M = rects([(0, 5, 0, 1), (4, 5, 0, 5), (0, 5, 4, 5), (0, 1, 0, 5)], h)
    M[c(4):c(4.25), c(2.25):c(2.75)] = False      # two-sided neck in the corridor
    M[c(4.75):, c(2.25):c(2.75)] = False          # opposite to the sink
    # the extremum found here, near (4.71, 2.42), is stable for h = 1/32, 1/64, 1/128
    report("annulus with a neck (not simply connected)", M, [(0, c(2.53), 1.)], h)
    M = rects([(0, 3, 0, 3)], h)
    report("square, two sinks", M, [(0, c(1.5), .5), (c(3) - 1, c(1.5), .5)], h)
    M = rects([(0, 3, 0, 3), (3, 5, 1.375, 1.625), (5, 8, 0, 3)], h)
    x = (np.arange(M.shape[0]) + .5) * h
    y = (np.arange(M.shape[1]) + .5) * h
    X, Y = np.meshgrid(x, y, indexing='ij')
    src = np.exp(-20 * ((X - 1.5) ** 2 + (Y - 1.0) ** 2)) + np.exp(-20 * ((X - 6.5) ** 2 + (Y - 2.0) ** 2))
    report("two rooms + neck, two bumps as source", M, [(0, c(1.5), 1.)], h, src)


if __name__ == "__main__":
    main()

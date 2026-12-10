#!/usr/bin/env python3
"""Computer cross-check of R5 (the hand proof in blind_reconstruction_A.md is the proof; this is a sanity check).

1. Builds the strips from the cell geometry (cells sharing an edge, between two adjacent parallel grid lines) and checks
   the index formulas used in the proof: shifting by K positions maps U(i,j) -> D(i+m,j), D(i+m... etc.
2. On the patch of cells with |i|,|j| <= R, imposes "sum over every straight K-iamond inside the patch = 0" over GF(p)
   and checks that every kernel vector is constant on the central cells (|i|,|j| <= R0), for several K and p.
"""
import sys
from itertools import product


def cell_vertices(c):
    t, i, j = c
    if t == 'U':
        return frozenset([(i, j), (i + 1, j), (i, j + 1)])
    return frozenset([(i + 1, j), (i, j + 1), (i + 1, j + 1)])


def strips(R):
    cells = [(t, i, j) for t in 'UD' for i in range(-R, R + 1) for j in range(-R, R + 1)]
    V = {c: cell_vertices(c) for c in cells}
    # direction functionals: a cell lies in strip h of direction f iff f takes values in [h, h+1] on its vertices
    fs = [lambda p: p[1], lambda p: p[0], lambda p: p[0] + p[1]]
    out = []
    for f in fs:
        groups = {}
        for c in cells:
            vals = [f(p) for p in V[c]]
            h = min(vals)
            assert max(vals) == h + 1
            groups.setdefault(h, []).append(c)
        for h, cs in groups.items():
            # order the strip by adjacency (shared edge = 2 common vertices); the strip graph is a path
            adj = {c: [d for d in cs if d != c and len(V[c] & V[d]) == 2] for c in cs}
            if len(cs) == 1:
                out.append(cs)
                continue
            ends = [c for c in cs if len(adj[c]) == 1]
            assert len(ends) == 2 and all(len(adj[c]) <= 2 for c in cs)
            seq = [ends[0]]
            prev = None
            while len(seq) < len(cs):
                nxt = [d for d in adj[seq[-1]] if d != prev]
                prev = seq[-1]
                seq.append(nxt[0])
            out.append(seq)
    return out


def check_relations(K, R=12):
    m = (K - 1) // 2
    ok = 0
    for seq in strips(R):
        for r in range(len(seq) - K):
            a, b = seq[r], seq[r + K]
            # predicted images (either orientation of traversal)
            t, i, j = a
            if t == 'U':
                pred = {('D', i + m, j), ('D', i, j + m), ('D', i - m - 1, j + m),
                        ('D', i - m - 1, j), ('D', i, j - m - 1), ('D', i + m, j - m - 1)}
            else:
                pred = {('U', i + m + 1, j), ('U', i, j + m + 1), ('U', i - m, j + m + 1),
                        ('U', i - m, j), ('U', i, j - m), ('U', i + m + 1, j - m)}
            assert b in pred, (K, a, b)
            ok += 1
    return ok


def rank_kernel_check(K, p, R, R0):
    cells = [(t, i, j) for t in 'UD' for i in range(-R, R + 1) for j in range(-R, R + 1)]
    idx = {c: n for n, c in enumerate(cells)}
    rows = []
    for seq in strips(R):
        for r in range(len(seq) - K + 1):
            rows.append([idx[c] for c in seq[r:r + K]])
    import numpy as np
    ncol = len(cells)
    M = np.zeros((len(rows), ncol), dtype=np.int64)
    for k, r in enumerate(rows):
        for c in r:
            M[k, c] += 1
    M %= p
    piv_cols = []
    rr = 0
    for col in range(ncol):
        nz = np.nonzero(M[rr:, col])[0]
        if len(nz) == 0:
            continue
        pr = rr + nz[0]
        M[[rr, pr]] = M[[pr, rr]]
        M[rr] = (M[rr] * pow(int(M[rr, col]), p - 2, p)) % p
        f = M[:, col].copy()
        f[rr] = 0
        M = (M - np.outer(f, M[rr])) % p
        piv_cols.append(col)
        rr += 1
        if rr == M.shape[0]:
            break
    pset = set(piv_cols)
    free = [c for c in range(ncol) if c not in pset]
    central = [idx[c] for c in cells if abs(c[1]) <= R0 and abs(c[2]) <= R0]
    for fcol in free:
        x = np.zeros(ncol, dtype=np.int64)
        x[fcol] = 1
        for k, pc in enumerate(piv_cols):
            x[pc] = (-M[k, fcol]) % p
        vals = {int(x[c]) for c in central}
        assert len(vals) == 1, ("non-constant kernel vector", K, p)
    return len(free)


if __name__ == "__main__":
    for K in (1, 3, 5, 7, 9, 11):
        print("K=%d: %d strip shifts match the formulas" % (K, check_relations(K)))
    for K, p, R, R0 in ((3, 3, 6, 1), (3, 5, 6, 1), (3, 2, 6, 1), (5, 5, 9, 1), (5, 7, 9, 1)):
        print("K=%d p=%d patch R=%d: kernel dim %d, every kernel vector constant on |i|,|j|<=%d" % (
            K, p, R, rank_kernel_check(K, p, R, R0), R0))

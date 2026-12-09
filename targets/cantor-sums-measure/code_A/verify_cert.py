"""Exact-rational verification of a uniform-cell certificate (criterion of constructor_A.md, Sec. 2).

Certificate (JSON): a, b (exact rationals as strings), cell edges r_0 < ... < r_N (floats, read as exact
binary rationals), a move list, and for each cell i a list of closed intervals F_i (float endpoints,
read exactly).  The script checks, in exact arithmetic (fractions.Fraction):

 (V) for every cell i and every component J of F_i there is one move (n, m) with kappa = b^m / a^n,
     kappa*[r_i, r_{i+1}] inside [r_0, r_N], such that J is contained in a single component of the
     union over all words (u, v) of the child images
         [a^n p + t_u + r_{i+1} s_v ,  a^n q + t_u + r_i s_v],   [p, q] a component of G,
     G = intersection of F_j over all cells j meeting kappa*[r_i, r_{i+1}]
     (in fact the union is taken over all admissible moves together, as in the search).

If (V) holds for every cell, the family {(rho, x): rho in [r_i, r_{i+1}], x in F_i} satisfies the
hypothesis of the criterion, hence F_i is contained in C_a + rho C_b for every rho in [r_i, r_{i+1}].

usage: python verify_cert.py cert.json
"""
import sys
import json
import time
from fractions import Fraction as Fr
from bisect import bisect_right


def words(r, n):
    t = [Fr(0)]
    for j in range(n):
        step = (1 - r) * r ** j
        t = t + [x + step for x in t]
    return t


def merge(iv):
    iv = sorted(iv)
    out = []
    for s, e in iv:
        if out and s <= out[-1][1]:
            if e > out[-1][1]:
                out[-1][1] = e
        else:
            out.append([s, e])
    return out


def intersect(A, B):
    out = []
    i = j = 0
    while i < len(A) and j < len(B):
        s = max(A[i][0], B[j][0]); e = min(A[i][1], B[j][1])
        if s <= e:
            out.append([s, e])
        if A[i][1] < B[j][1]:
            i += 1
        else:
            j += 1
    return out


def main(path):
    t0 = time.time()
    C = json.load(open(path))
    a = Fr(C["a"]); b = Fr(C["b"])
    edges = [Fr(x) for x in C["edges"]]
    N = len(edges) - 1
    lo, hi = edges[0], edges[-1]
    moves = [tuple(m) for m in C["moves"]]
    F = [[[Fr(s), Fr(e)] for s, e in cell] for cell in C["cells"]]
    W = {}
    for (n, m) in moves:
        W[(n, m)] = (words(a, n), words(b, m), a ** n, b ** m / a ** n)
    bad = []
    nchild = 0
    for i in range(N):
        if not F[i]:
            continue
        rl, rh = edges[i], edges[i + 1]
        imgs = []
        for (n, m) in moves:
            tu, sv, an, kap = W[(n, m)]
            c0, c1 = kap * rl, kap * rh
            if c0 < lo or c1 > hi:
                continue
            j0 = bisect_right(edges, c0) - 1
            j1 = bisect_right(edges, c1) - 1
            if edges[j1] == c1 and j1 > j0:
                j1 -= 1
            j0 = max(0, min(j0, N - 1)); j1 = max(j0, min(j1, N - 1))
            G = F[j0]
            for j in range(j0 + 1, j1 + 1):
                G = intersect(G, F[j])
            if not G:
                continue
            for t in tu:
                for s in sv:
                    sh_l = t + rh * s
                    sh_r = t + rl * s
                    for p, q in G:
                        L = an * p + sh_l; R = an * q + sh_r
                        if L <= R:
                            imgs.append((L, R))
        nchild += len(imgs)
        U = merge(imgs)
        starts = [u[0] for u in U]
        for s, e in F[i]:
            k = bisect_right(starts, s) - 1
            if k < 0 or U[k][1] < e:
                bad.append(i)
                break
    res = {"certificate": path, "a": C["a"], "b": C["b"], "cells": N,
           "nonempty_cells": sum(1 for c in F if c), "child_images_checked": nchild,
           "cells_failing_V": len(bad), "first_failures": bad[:10], "secs": round(time.time() - t0, 1)}
    i1 = bisect_right(edges, Fr(1)) - 1
    if 0 <= i1 < N:
        res["cell_with_rho_1"] = {"index": i1, "rho_range": [float(edges[i1]), float(edges[i1 + 1])],
                                  "F": [[float(s), float(e)] for s, e in F[i1]]}
    print(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    main(sys.argv[1])

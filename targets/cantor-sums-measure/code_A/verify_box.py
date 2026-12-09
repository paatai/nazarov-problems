"""Exact-rational verification of a certificate simultaneously for all (a, b) in a box [a0, a1] x [b0, b1].

Same family F_i on the same rho-cells Q_i = [r_i, r_{i+1}] for every (a, b) in the box.  For a move (n, m), word pair
(u, v) and a component [p, q] (p >= 0) of G, the child image for parameters (a, b) contains
    [a^n p + t_u(a) + r_{i+1} s_v(b),  a^n q + t_u(a) + r_i s_v(b)],
so for every (a, b) in the box it contains the common interval [Lmax, Rmin] with
    Lmax = a1^n p + max t_u + r_{i+1} max s_v,   Rmin = a0^n q + min t_u + r_i min s_v.
t_u(a) = sum_j u_j (a^j - a^{j+1}): the j = 0 term is decreasing in a and every j >= 1 term is increasing on (0, 1/2), so the
max / min of t_u over [a0, a1] is bounded termwise by endpoint values (likewise s_v).  kappa = b^m / a^n ranges over
[b0^m / a1^n, b1^m / a0^n], and G is the intersection of F_j over all cells meeting [kappa_min r_i, kappa_max r_{i+1}],
which must lie in [r_0, r_N].  If every component of F_i lies in one component of the union of the [Lmax, Rmin], then
(V) holds for every (a, b) in the box, so by Lemma 2.1 F_i is contained in C_a + rho C_b for all rho in Q_i and all (a, b).

usage: python verify_box.py cert.json d      (box = [a - d, a + d] x [b - d, b + d], d a rational string such as 3/10000000)
"""
import sys
import json
import time
from fractions import Fraction as Fr
from bisect import bisect_right
from verify_cert import merge, intersect


def term_bounds(r0, r1, n):
    """per-digit (min, max) of the digit weight w_j(r) = r^j - r^(j+1) over [r0, r1] (0 < r0 < r1 < 1/2)"""
    out = []
    for j in range(n):
        w0 = r0 ** j - r0 ** (j + 1)
        w1 = r1 ** j - r1 ** (j + 1)
        out.append((min(w0, w1), max(w0, w1)))
    return out


def word_bounds(r0, r1, n):
    tb = term_bounds(r0, r1, n)
    lo = [Fr(0)]; hi = [Fr(0)]
    for j in range(n):
        lo = lo + [x + tb[j][0] for x in lo]
        hi = hi + [x + tb[j][1] for x in hi]
    return lo, hi


def main(path, d):
    t0 = time.time()
    C = json.load(open(path))
    ac = Fr(C["a"]); bc = Fr(C["b"]); d = Fr(d)
    a0, a1, b0, b1 = ac - d, ac + d, bc - d, bc + d
    assert 0 < a0 < a1 < Fr(1, 2) and 0 < b0 < b1 < Fr(1, 2)
    edges = [Fr(x) for x in C["edges"]]
    N = len(edges) - 1
    lo, hi = edges[0], edges[-1]
    moves = [tuple(m) for m in C["moves"]]
    F = [[[Fr(s), Fr(e)] for s, e in cell] for cell in C["cells"]]
    assert all(s >= 0 for cell in F for s, e in cell)
    W = {}
    for (n, m) in moves:
        tl, th = word_bounds(a0, a1, n)
        sl, sh = word_bounds(b0, b1, m)
        W[(n, m)] = (tl, th, sl, sh, a0 ** n, a1 ** n, b0 ** m / a1 ** n, b1 ** m / a0 ** n)
    bad = []
    nchild = 0
    for i in range(N):
        if not F[i]:
            continue
        rl, rh = edges[i], edges[i + 1]
        imgs = []
        for (n, m) in moves:
            tl, th, sl, sh, an0, an1, kmin, kmax = W[(n, m)]
            c0, c1 = kmin * rl, kmax * rh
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
            for k in range(len(tl)):
                for l in range(len(sl)):
                    Lsh = th[k] + rh * sh[l]
                    Rsh = tl[k] + rl * sl[l]
                    for p, q in G:
                        L = an1 * p + Lsh; R = an0 * q + Rsh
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
    res = {"certificate": path, "a_center": C["a"], "b_center": C["b"], "half_width": str(d),
           "box": [[str(a0), str(a1)], [str(b0), str(b1)]], "cells": N,
           "nonempty_cells": sum(1 for c in F if c), "child_images_checked": nchild,
           "cells_failing_V": len(bad), "first_failures": bad[:10], "secs": round(time.time() - t0, 1)}
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

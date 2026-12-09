"""Independent exact re-implementation of the check of condition (V) (hostile audit of constructor A).

Differences from code_A/verify_cert.py (on purpose):
  * sanity assertions: moves are integer pairs (n, m) with n, m >= 0 and (n, m) != (0, 0); edges strictly increasing;
    every cell non-empty; every component has s < e; components sorted and disjoint;
  * the cells used for G are ALL closed cells meeting kappa*Q_i, including cells that only touch it at an endpoint
    (more conservative than verify_cert.py, which drops the cell starting exactly at c1);
  * G is computed by an O(|A||B|) pairwise intersection of normalised lists (no two-pointer merge);
  * coverage of each component [s, e] of F_i is checked by a greedy sweep over the child images sorted by left end
    (no merge + bisect);
  * optional --point a b: re-check the same family at another exact rational (a, b) (used to test the box claim
    pointwise); optional --box d: box version with termwise digit bounds written from scratch.
  * reports the robustness radius r* = max r such that every component of F_i is covered by the child images shrunk
    by r on both sides (floating point, diagnostic only).

usage: python indep_verify.py cert.json [--point a b] [--box d]
"""
import sys
import json
import time
from fractions import Fraction as Fr
from bisect import bisect_left, bisect_right


def digit_offsets(r, n):
    return [(1 - r) * r ** j for j in range(n)]


def all_words(offs):
    out = [Fr(0)]
    for d in offs:
        out = out + [x + d for x in out]
    return out


def normalise(iv):
    iv = sorted((s, e) for s, e in iv if s <= e)
    out = []
    for s, e in iv:
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def inter(A, B):
    out = []
    for s1, e1 in A:
        for s2, e2 in B:
            s = max(s1, s2); e = min(e1, e2)
            if s <= e:
                out.append((s, e))
    return normalise(out)


def covered(s, e, imgs_sorted):
    """greedy sweep: is [s, e] inside the union of the closed intervals imgs_sorted (sorted by left end)?"""
    cur = None
    for L, R in imgs_sorted:
        if cur is None:
            if L <= s:
                if R >= s:
                    cur = R if R > s else s
                continue
            return False
        if L > cur:
            break
        if R > cur:
            cur = R
    return cur is not None and cur >= e


def radius(s, e, imgs):
    """float diagnostic: largest r with [s,e] inside union of [L+r, R-r] (bisection)."""
    fl = sorted((float(L), float(R)) for L, R in imgs)
    s = float(s); e = float(e)

    def ok(r):
        cur = None
        for L, R in fl:
            L2, R2 = L + r, R - r
            if L2 > R2:
                continue
            if cur is None:
                if L2 <= s and R2 >= s:
                    cur = R2
                elif L2 > s:
                    return False
                continue
            if L2 > cur:
                break
            cur = max(cur, R2)
        return cur is not None and cur >= e
    lo, hi = 0.0, 1.0
    if not ok(0.0):
        return -1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    return lo


def term_bounds(r0, r1, n):
    # digit weight w_j(r) = (1-r) r^j ; monotone on (0,1/2) (w_0 decreasing, w_j increasing for j>=1)
    out = []
    for j in range(n):
        w0 = (1 - r0) * r0 ** j
        w1 = (1 - r1) * r1 ** j
        out.append((min(w0, w1), max(w0, w1)))
    return out


def main():
    args = sys.argv[1:]
    path = args[0]
    C = json.load(open(path))
    a = Fr(C["a"]); b = Fr(C["b"])
    box = None
    if "--point" in args:
        k = args.index("--point")
        a = Fr(args[k + 1]); b = Fr(args[k + 2])
    if "--box" in args:
        k = args.index("--box")
        d = Fr(args[k + 1])
        box = (a - d, a + d, b - d, b + d)
        assert 0 < box[0] and box[1] < Fr(1, 2) and 0 < box[2] and box[3] < Fr(1, 2)
    do_rad = "--radius" in args
    t0 = time.time()
    edges = [Fr(x) for x in C["edges"]]
    N = len(edges) - 1
    assert all(edges[i] < edges[i + 1] for i in range(N)), "edges not strictly increasing"
    moves = [tuple(m) for m in C["moves"]]
    for (n, m) in moves:
        assert isinstance(n, int) and isinstance(m, int) and n >= 0 and m >= 0 and (n, m) != (0, 0), (n, m)
    F = []
    for cell in C["cells"]:
        comps = [(Fr(s), Fr(e)) for s, e in cell]
        assert comps, "empty cell"
        for (s, e) in comps:
            assert s < e
        for k in range(len(comps) - 1):
            assert comps[k][1] < comps[k + 1][0], "components not sorted/disjoint"
        F.append(comps)
    assert len(F) == N
    if box:
        assert all(s >= 0 for c in F for s, e in c)
    pre = {}
    for (n, m) in moves:
        if box is None:
            tu = all_words(digit_offsets(a, n)); sv = all_words(digit_offsets(b, m))
            pre[(n, m)] = (tu, tu, sv, sv, a ** n, a ** n, b ** m / a ** n, b ** m / a ** n)
        else:
            a0, a1, b0, b1 = box
            ta = term_bounds(a0, a1, n); tb = term_bounds(b0, b1, m)
            tl = all_words([x[0] for x in ta]); th = all_words([x[1] for x in ta])
            sl = all_words([x[0] for x in tb]); sh = all_words([x[1] for x in tb])
            pre[(n, m)] = (tl, th, sl, sh, a0 ** n, a1 ** n, b0 ** m / a1 ** n, b1 ** m / a0 ** n)
    lo, hi = edges[0], edges[-1]
    bad = []
    nimg = 0
    min_rad = (9.0, None)
    for i in range(N):
        rl, rh = edges[i], edges[i + 1]
        imgs = []
        for (n, m) in moves:
            tl, th, sl, sh, an_lo, an_hi, kmin, kmax = pre[(n, m)]
            c0, c1 = kmin * rl, kmax * rh
            if c0 < lo or c1 > hi:
                continue
            jlo = max(0, bisect_left(edges, c0) - 1)
            jhi = min(N - 1, bisect_right(edges, c1) - 1)
            G = F[jlo]
            for j in range(jlo + 1, jhi + 1):
                G = inter(G, F[j])
                if not G:
                    break
            if not G:
                continue
            for k in range(len(tl)):
                for l in range(len(sl)):
                    Lsh = th[k] + rh * sh[l]
                    Rsh = tl[k] + rl * sl[l]
                    for p, q in G:
                        L = an_hi * p + Lsh
                        R = an_lo * q + Rsh
                        if L <= R:
                            imgs.append((L, R))
        nimg += len(imgs)
        imgs.sort()
        ok = all(covered(s, e, imgs) for s, e in F[i])
        if not ok:
            bad.append(i)
        elif do_rad:
            r = min(radius(s, e, imgs) for s, e in F[i])
            if r < min_rad[0]:
                min_rad = (r, i)
    res = {"certificate": path, "a": str(a), "b": str(b), "box": [str(x) for x in box] if box else None,
           "cells": N, "child_images": nimg, "cells_failing": len(bad), "first_failures": bad[:10],
           "secs": round(time.time() - t0, 1)}
    if do_rad:
        res["min_robustness_radius"] = min_rad[0]
        res["cell_of_min_radius"] = min_rad[1]
    print(json.dumps(res))


if __name__ == "__main__":
    main()

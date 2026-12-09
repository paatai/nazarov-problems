"""Falsification test independent of the recurrent-family criterion (hostile audit of constructor A).

S(rho) = C_a + rho C_b is contained in the outer approximation
    X_{n,m}(rho) = union over words (u, v) of [t_u + rho s_v, t_u + rho s_v + a^n + rho b^m],
built here by progressive merging (digit sets added one at a time, smallest offsets first; floating point).
A certificate claiming F_i subset S(rho) for rho in Q_i must therefore satisfy F_i subset X_{n,m}(rho) for every rho in Q_i.
We test this at rho = r_i, midpoint, r_{i+1} for every cell (moderate depth) and at deeper depth for selected cells.
Also reports the gaps of X_{n,m}(1) near 0 and 2 (these are genuine gaps of C_a + C_b, cf. K3).

usage: python outer_check.py cert.json n_all m_all n_deep m_deep
"""
import sys
import json
import time
from fractions import Fraction
import numpy as np


def merge(st, en):
    o = np.argsort(st, kind="mergesort")
    st, en = st[o], en[o]
    run = np.maximum.accumulate(en)
    brk = st[1:] > run[:-1]
    return np.concatenate([[st[0]], st[1:][brk]]), np.concatenate([run[:-1][brk], [run[-1]]])


def outer(a, b, rho, n, m):
    L = a ** n + rho * b ** m
    st = np.array([0.0]); en = np.array([L])
    digits = sorted([(1 - a) * a ** j for j in range(n)] + [rho * (1 - b) * b ** j for j in range(m)])
    for d in digits:
        st, en = merge(np.concatenate([st, st + d]), np.concatenate([en, en + d]))
    return st, en


def uncovered(F, st, en):
    """total length of F (list of [s,e]) not inside the union of [st,en] (disjoint, sorted)."""
    tot = 0.0
    worst = 0.0
    for s, e in F:
        # pieces of [s,e] covered
        i0 = np.searchsorted(en, s, side="left")
        i1 = np.searchsorted(st, e, side="right")
        cov = 0.0
        for k in range(i0, i1):
            lo = max(s, st[k]); hi = min(e, en[k])
            if hi > lo:
                cov += hi - lo
        u = (e - s) - cov
        tot += u
    return tot


def gaps_in(st, en, lo, hi):
    g = []
    for k in range(len(st) - 1):
        if en[k] >= lo and st[k + 1] <= hi:
            g.append((en[k], st[k + 1]))
    return g


def main():
    path = sys.argv[1]
    n_all, m_all, n_deep, m_deep = map(int, sys.argv[2:6])
    C = json.load(open(path))
    a = float(Fraction(C["a"])); b = float(Fraction(C["b"]))
    edges = C["edges"]; cells = C["cells"]; N = len(cells)
    t0 = time.time()
    worst = (0.0, None)
    nbad = 0
    for i in range(N):
        for rho in (edges[i], 0.5 * (edges[i] + edges[i + 1]), edges[i + 1]):
            st, en = outer(a, b, rho, n_all, m_all)
            u = uncovered(cells[i], st, en)
            if u > worst[0]:
                worst = (u, (i, rho))
            if u > 1e-12:
                nbad += 1
    print(json.dumps({"certificate": path, "test": "F_i inside X_{n,m}(rho), all cells, 3 rho per cell",
                      "n": n_all, "m": m_all, "violations(>1e-12)": nbad, "max_uncovered": worst[0],
                      "where": worst[1], "secs": round(time.time() - t0, 1)}), flush=True)
    # deeper test on selected cells: rho=1 cell, all multi-component cells, plus every 50th cell
    sel = sorted(set([i for i in range(N) if len(cells[i]) > 1] + list(range(0, N, 50)) +
                     [int(np.searchsorted(edges, 1.0, side="right") - 1)]))
    t0 = time.time()
    worst = (0.0, None); nbad = 0; maxcomp = 0
    for i in sel:
        for rho in (edges[i], edges[i + 1]):
            st, en = outer(a, b, rho, n_deep, m_deep)
            maxcomp = max(maxcomp, len(st))
            u = uncovered(cells[i], st, en)
            if u > worst[0]:
                worst = (u, (i, rho))
            if u > 1e-12:
                nbad += 1
    print(json.dumps({"test": "deep check on selected cells", "cells_tested": len(sel), "n": n_deep, "m": m_deep,
                      "violations(>1e-12)": nbad, "max_uncovered": worst[0], "where": worst[1],
                      "max_components_of_X": maxcomp, "secs": round(time.time() - t0, 1)}), flush=True)
    # gaps of X(1) near the ends
    st, en = outer(a, b, 1.0, n_deep, m_deep)
    g0 = gaps_in(st, en, 0.0, 0.0101)
    g1 = gaps_in(st, en, 0.0101, 1.9899)
    g2 = gaps_in(st, en, 1.9899, 2.0)
    out = {"rho": 1.0, "n": n_deep, "m": m_deep, "components_of_X": len(st), "measure_of_X": float((en - st).sum()),
           "gaps_in_[0,0.0101]": len(g0), "gaps_in_[0.0101,1.9899]": len(g1), "gaps_in_[1.9899,2]": len(g2),
           "largest_gap_near_0": max(g0, key=lambda z: z[1] - z[0]) if g0 else None,
           "highest_gap_below_0.0101": max(g0, key=lambda z: z[1]) if g0 else None,
           "largest_gap_middle": max(g1, key=lambda z: z[1] - z[0]) if g1 else None}
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()

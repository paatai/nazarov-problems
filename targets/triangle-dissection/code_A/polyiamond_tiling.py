"""Exact-cover SAT search: tile a region of the unit triangular grid by congruent copies (rotations and reflections)
of a fixed polyiamond, e.g. the straight (2m+1)-iamond (isosceles trapezoid with bases m, m+1 and legs 1).

usage: python3 polyiamond_tiling.py K region L
   K      : number of cells of the straight polyiamond (odd)
   region : tri (triangle of side L) | trap (trapezoid L-L-L-2L, i.e. 3 triangles of side L)
"""
import sys
import json
import time
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
import kgrid as K


def straight(Kc):
    m = (Kc - 1) // 2
    cells = [("U", a, 0) for a in range(m + 1)] + [("D", a, 0) for a in range(m)]
    return cells


def cell_verts(c):
    kind, a, b = c
    return K.up_cell(a, b) if kind == "U" else K.down_cell(a, b)


def region_tri(L):
    return [("U", a, b) for a in range(L) for b in range(L - a)] + \
           [("D", a, b) for a in range(L - 1) for b in range(L - 1 - a)]


def region_trap(L):
    # trapezoid with vertices 0, 2L e1, L e1 + L e2, L e2: the triangle of side 2L minus its top triangle of side L
    big = region_tri(2 * L)
    out = []
    for (kind, a, b) in big:
        if b < L:   # row index b (distance from the bottom side, in cells)
            out.append((kind, a, b))
    return out


def solve(Kc, cells, label, time_limit=None):
    return solve_tile([cell_verts(c) for c in straight(Kc)], cells, label, time_limit)


def solve_tile(tile, cells, label, time_limit=None, quiet=False):
    """tile: list of cells given by vertex triples (scaled coordinates); cells: region as ('U'|'D', a, b)."""
    idx = {frozenset(cell_verts(c)): i for i, c in enumerate(cells)}
    xs = [p[0] for c in cells for p in cell_verts(c)]
    ys = [p[1] for c in cells for p in cell_verts(c)]
    places = set()
    for mi in range(12):
        timg = [[K.gapply((mi, 0, 0), p) for p in cv] for cv in tile]
        tx = [p[0] for cv in timg for p in cv]
        ty = [p[1] for cv in timg for p in cv]
        for lx in range((min(xs) - min(tx)) // 6 - 1, (max(xs) - max(tx)) // 6 + 2):
            for ly in range((min(ys) - min(ty)) // 6 - 1, (max(ys) - max(ty)) // 6 + 2):
                pl = []
                ok = True
                for cv in timg:
                    j = idx.get(frozenset((p[0] + 6 * lx, p[1] + 6 * ly) for p in cv))
                    if j is None:
                        ok = False
                        break
                    pl.append(j)
                if ok:
                    places.add(frozenset(pl))
    places = [sorted(p) for p in places]
    N = len(cells)
    pool = IDPool()
    y = [pool.id(("p", i)) for i in range(len(places))]
    cov = [[] for _ in range(N)]
    for i, p in enumerate(places):
        for c in p:
            cov[c].append(y[i])
    cl = []
    for c in range(N):
        if not cov[c]:
            print(f"[{label}] cell {cells[c]} cannot be covered -> UNSAT", flush=True)
            return False, None
        cl.append(cov[c][:])
        cl += CardEnc.atmost(lits=cov[c], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses
    if not quiet:
        print(f"[{label}] cells={N} tiles needed={N/len(tile)} placements={len(places)} vars={pool.top} "
              f"clauses={len(cl)}", flush=True)
    t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=cl) as S:
        if time_limit:
            import threading
            tm = threading.Timer(time_limit, lambda: S.interrupt())
            tm.start()
            ok = S.solve_limited(expect_interrupt=True)
            tm.cancel()
        else:
            ok = S.solve()
        print(f"[{label}] result={ok} time={time.time()-t0:.1f}s", flush=True)
        if ok:
            mdl = set(l for l in S.get_model() if l > 0)
            chosen = [places[i] for i in range(len(places)) if y[i] in mdl]
            return True, chosen
    return ok, None


if __name__ == "__main__":
    Kc, region, L = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else None
    cells = region_tri(L) if region == "tri" else region_trap(L)
    label = f"{Kc}-iamond {region} L={L}"
    if len(cells) % Kc:
        raise SystemExit("area not divisible")
    ok, chosen = solve(Kc, cells, label, tl)
    with open("polyiamond_log.txt", "a") as f:
        f.write(f"{label}: {ok}\n")
    if ok:
        fn = f"polyiamond_{Kc}_{region}_{L}.json"
        json.dump({"K": Kc, "region": region, "L": L, "cells": cells, "tiles": chosen}, open(fn, "w"))
        print("saved", fn)

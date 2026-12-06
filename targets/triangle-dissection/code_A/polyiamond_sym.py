"""Tilings of the triangle of side L by a polyiamond that are invariant under the rotation r by 120 degrees about
the centre of the triangle (requires 3 | L when the tile has no 3-fold symmetry, since otherwise the central cell
would be fixed). Exact cover over r-orbits of placements; orbits whose members overlap are discarded.

usage: python3 polyiamond_sym.py K L [time_limit]      (K = size of the straight polyiamond)
"""
import sys
import json
import time
import threading
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
import kgrid as K
from polyiamond_tiling import cell_verts, region_tri, straight


def placements(tile, cells):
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
                for cv in timg:
                    j = idx.get(frozenset((p[0] + 6 * lx, p[1] + 6 * ly) for p in cv))
                    if j is None:
                        break
                    pl.append(j)
                else:
                    places.add(frozenset(pl))
    return idx, sorted(sorted(p) for p in places)


def solve_c3(tile, L, label, time_limit=None, d3=False):
    """d3=True: invariance under the full symmetry group of the triangle (r and the reflection p -> (p2, p1))."""
    cells = region_tri(L)
    idx, places = placements(tile, cells)
    gens = [(2, 6 * L, 0)] + ([(7, 0, 0)] if d3 else [])
    perms = [[idx[frozenset(K.gapply(g, p) for p in cell_verts(c))] for c in cells] for g in gens]
    seen = set()
    orbits = []
    for p in places:
        t = tuple(p)
        if t in seen:
            continue
        orb = {t}
        frontier = [t]
        while frontier:
            q = frontier.pop()
            for pm in perms:
                q2 = tuple(sorted(pm[c] for c in q))
                if q2 not in orb:
                    orb.add(q2)
                    frontier.append(q2)
        seen |= orb
        u = set()
        for q in orb:
            u |= set(q)
        if len(u) == len(orb) * len(t):
            orbits.append(tuple(sorted(orb)))
    pool = IDPool()
    y = [pool.id(("o", i)) for i in range(len(orbits))]
    cov = [[] for _ in cells]
    for i, o in enumerate(orbits):
        for p in o:
            for c in p:
                cov[c].append(y[i])
    cl = []
    for c in range(len(cells)):
        if not cov[c]:
            print(f"[{label}] uncoverable cell -> UNSAT", flush=True)
            return False, None
        cl.append(cov[c])
        cl += CardEnc.atmost(lits=cov[c], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses
    print(f"[{label}] cells={len(cells)} placements={len(places)} orbits={len(orbits)} vars={pool.top} "
          f"clauses={len(cl)}", flush=True)
    t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=cl) as S:
        if time_limit:
            tm = threading.Timer(time_limit, lambda: S.interrupt())
            tm.start()
            ok = S.solve_limited(expect_interrupt=True)
            tm.cancel()
        else:
            ok = S.solve()
        print(f"[{label}] result={ok} time={time.time()-t0:.1f}s", flush=True)
        if ok:
            mdl = set(l for l in S.get_model() if l > 0)
            chosen = [list(p) for i, o in enumerate(orbits) if y[i] in mdl for p in o]
            return True, (cells, chosen)
    return ok, None


if __name__ == "__main__":
    args = sys.argv[1:]
    d3 = "--d3" in args
    args = [a for a in args if a != "--d3"]
    Kc, L = int(args[0]), int(args[1])
    tl = float(args[2]) if len(args) > 2 else None
    tile = [cell_verts(c) for c in straight(Kc)]
    sym = "D3" if d3 else "C3"
    label = f"{Kc}-iamond tri L={L} {sym}"
    ok, res = solve_c3(tile, L, label, tl, d3=d3)
    with open("polyiamond_log.txt", "a") as f:
        f.write(f"{label}: {ok}\n")
    if ok:
        cells, chosen = res
        fn = f"polyiamond_{Kc}_tri_{L}_{sym.lower()}.json"
        json.dump({"K": Kc, "region": "tri", "L": L, "cells": cells, "tiles": chosen}, open(fn, "w"))
        print("saved", fn)

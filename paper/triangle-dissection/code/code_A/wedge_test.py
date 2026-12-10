"""Corner test for polyiamond tilings of triangles.

Strip index of a cell: U(a,b) -> a+b, D(a,b) -> a+b+1 (the cell lies between the lines x+y = index and index+1).
Delta_L consists of the cells of index <= L-1.  Adjacent cells differ in index by at most 1, so a k-cell polyiamond
meeting a cell of index < r lies in Delta_{r+k-1}.

Wedge problem W(P, r): choose placements of P inside Delta_{r+k-1}, pairwise disjoint, covering every cell of index
< r exactly once.  If a triangle Delta_L with L >= r+k-1 is tiled by P, the tiles meeting the cells of index < r solve
W(P, r).  Hence W(P, r) UNSAT implies: P tiles no triangle of side >= r+k-1.

usage: python3 wedge_test.py k r1 [r2 ...]
"""
import sys
import time
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from polyiamond_tiling import cell_verts, region_tri
from polyiamond_sym import placements
from polyiamond_all import free_polyiamonds


def index(c):
    kind, a, b = c
    return a + b if kind == "U" else a + b + 1


def wedge(cells_P, r):
    k = len(cells_P)
    region = region_tri(r + k - 1)
    tile = [cell_verts(c) for c in cells_P]
    _, places = placements(tile, region)
    must = [i for i, c in enumerate(region) if index(c) < r]
    mset = set(must)
    places = [p for p in places if any(c in mset for c in p)]
    pool = IDPool()
    y = [pool.id(i) for i in range(len(places))]
    cov = {}
    for i, p in enumerate(places):
        for c in p:
            cov.setdefault(c, []).append(y[i])
    cl = []
    for c in must:
        if c not in cov:
            return False, len(places)
        cl.append(cov[c])
    for c, lits in cov.items():
        if len(lits) > 1:
            cl += CardEnc.atmost(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses
    with Solver(name="cadical195", bootstrap_with=cl) as S:
        return S.solve(), len(places)


if __name__ == "__main__":
    k = int(sys.argv[1])
    rs = [int(a) for a in sys.argv[2:]]
    polys = free_polyiamonds(k)
    for pi, P in enumerate(polys):
        res = []
        for r in rs:
            t0 = time.time()
            ok, npl = wedge(P, r)
            res.append(f"r={r}:{'SAT' if ok else 'UNSAT'}({time.time()-t0:.1f}s)")
            if not ok:
                break
        line = f"poly{k}#{pi}: " + " ".join(res)
        print(line, flush=True)
        with open(f"wedge{k}_log.txt", "a") as f:
            f.write(line + f"  cells={P}\n")

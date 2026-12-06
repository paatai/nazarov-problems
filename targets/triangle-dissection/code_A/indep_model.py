"""Independent re-implementation (for cross-checking UNSAT results of sat_model.py).

Different from sat_model.py / kgrid.py in: coordinates (Cartesian-type integer coordinates X = 2x + y, Y = y, i.e.
(X, Y) <-> (X/2, Y*sqrt3/2) in units of 1/6 of the cell side), tile generation (from cell centres and the 6 directions),
isometry enumeration (all 12 orthogonal maps written in (X, Y) coordinates, fixed by matching one tile onto another),
cardinality encodings (ladder AMO, totalizer for the sums) and the SAT solver (Glucose 4).

usage: python3 indep_model.py s n [unit]
"""
import sys
import time
from fractions import Fraction as Fr
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


# orthogonal maps of the triangular lattice in (X, Y) coordinates, where a true vector is (X/2, Y*sqrt3/2).
# rotation by 60 deg: (u, v) -> (u/2 - v*sqrt3/2, u*sqrt3/2 + v/2); with u = X/2, v = Y*sqrt3/2:
#   X' = 2u' = (X - 3Y)/2,  Y' = 2v'/sqrt3 = (X + Y)/2.   Reflection (u, v) -> (u, -v): X' = X, Y' = -Y.
def rot(p):
    X, Y = p
    return (Fr(X - 3 * Y, 2), Fr(X + Y, 2))


def refl(p):
    return (p[0], -p[1])


def linear_maps():
    maps = []
    for k in range(6):
        for f in range(2):
            def m(p, k=k, f=f):
                q = refl(p) if f else p
                for _ in range(k):
                    q = rot(q)
                return q
            maps.append(m)
    return maps


LIN = linear_maps()


def tiles_of_triangle(s):
    """tiles as frozensets of 3 points (X, Y) (scaled so that the cell side is 12 in X): vertex, midpoint, centre."""
    S = 12  # cell side in X-units: a lattice point (a, b) (a e1 + b e2) has X = 12a + 6b, Y = 6b
    tiles = []
    for a in range(s):
        for b in range(s - a):
            # up cell: vertices (a,b), (a+1,b), (a,b+1)
            V = [(S * a + 6 * b, 6 * b), (S * (a + 1) + 6 * b, 6 * b), (S * a + 6 * (b + 1), 6 * (b + 1))]
            tiles += cell_tiles(V)
    for a in range(s - 1):
        for b in range(s - 1 - a):
            V = [(S * (a + 1) + 6 * b, 6 * b), (S * a + 6 * (b + 1), 6 * (b + 1)),
                 (S * (a + 1) + 6 * (b + 1), 6 * (b + 1))]
            tiles += cell_tiles(V)
    return tiles


def cell_tiles(V):
    C = (Fr(sum(p[0] for p in V), 3), Fr(sum(p[1] for p in V), 3))
    out = []
    for i in range(3):
        for j in range(3):
            if i != j:
                Mi = (Fr(V[i][0] + V[j][0], 2), Fr(V[i][1] + V[j][1], 2))
                out.append((tuple(map(Fr, V[i])), Mi, C))
    return out


def run(s, n, unit=False):
    t0 = time.time()
    tiles = tiles_of_triangle(s)
    N = len(tiles)
    key = {frozenset(t): i for i, t in enumerate(tiles)}
    assert len(key) == N == 6 * s * s
    # isometries: x -> L(x) + w, determined by mapping tile 0's ordered triple (V, M, C) to another tile's triple
    isos = {}
    # for every ordered pair (tile i, tile j): the isometry with (V, M, C) of i -> (V, M, C) of j, if any
    for i, ti in enumerate(tiles):
        for li, L in enumerate(LIN):
            img = [L(p) for p in ti]
            for j, tj in enumerate(tiles):
                w = (tj[0][0] - img[0][0], tj[0][1] - img[0][1])
                if (img[1][0] + w[0], img[1][1] + w[1]) == tj[1] and (img[2][0] + w[0], img[2][1] + w[1]) == tj[2]:
                    isos[(li, w)] = True
    isos = list(isos)
    # images of tiles under each isometry
    imgs = []
    for (li, w) in isos:
        L = LIN[li]
        row = []
        for t in tiles:
            q = frozenset((L(p)[0] + w[0], L(p)[1] + w[1]) for p in t)
            row.append(key.get(q))
        imgs.append(row)
    print(f"[indep] s={s} n={n} tiles={N} isometries={len(isos)} ({time.time()-t0:.1f}s)", flush=True)
    pool = IDPool()
    cl = []
    x = [pool.id(("x", a)) for a in range(N)]
    u = [pool.id(("u", g)) for g in range(len(isos))]
    ident = next(g for g, (li, w) in enumerate(isos) if li == 0 and w == (0, 0))
    by_target = [[] for _ in range(N)]
    for g, row in enumerate(imgs):
        for a, b in enumerate(row):
            if b is None:
                cl.append([-u[g], -x[a]])
            else:
                z = pool.id(("z", g, a))
                cl.append([-z, u[g]])
                cl.append([-z, x[a]])
                cl.append([z, -u[g], -x[a]])
                by_target[b].append(z)
    for b in range(N):
        cl.append(list(by_target[b]))
        cl += CardEnc.atmost(lits=by_target[b], bound=1, vpool=pool, encoding=EncType.ladder).clauses
    cl += CardEnc.equals(lits=u, bound=n, vpool=pool, encoding=EncType.totalizer).clauses
    cl += CardEnc.equals(lits=x, bound=N // n, vpool=pool, encoding=EncType.totalizer).clauses
    cl.append([u[ident]])
    if unit:
        # pieces are unions of whole cells: the 6 tiles of a cell are all in or all out
        for c in range(N // 6):
            for k in range(1, 6):
                cl.append([-x[6 * c], x[6 * c + k]])
                cl.append([x[6 * c], -x[6 * c + k]])
    # WLOG: P_1 contains the tile with vertex at the corner (0,0) and midpoint on the bottom side
    a0 = next(i for i, t in enumerate(tiles) if t[0] == (0, 0) and t[1][1] == 0)
    cl.append([x[a0]])
    print(f"[indep] vars={pool.top} clauses={len(cl)}", flush=True)
    t1 = time.time()
    with Solver(name="glucose4", bootstrap_with=cl) as S:
        ok = S.solve()
    print(f"[indep] result={'SAT' if ok else 'UNSAT'} time={time.time()-t1:.1f}s", flush=True)
    return ok


if __name__ == "__main__":
    s, n = int(sys.argv[1]), int(sys.argv[2])
    unit = len(sys.argv) > 3 and sys.argv[3] == "unit"
    run(s, n, unit)

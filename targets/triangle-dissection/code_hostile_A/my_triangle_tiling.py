"""Direct tilings of Delta_L by grid-aligned copies of one polyiamond, with my own placements and encoding
(my_corner_test.Region / amo; wedge with r = L is exact cover of all cells of Delta_L).  Shapes are given in the
constructor's (U|D, a, b) notation and converted to my coordinates."""
import sys
import time

from pysat.solvers import Solver

import my_corner_test as T
import my_model as MM


def cell(kind, a, b):
    vs = [(a, b), (a + 1, b), (a, b + 1)] if kind == "U" else [(a + 1, b), (a, b + 1), (a + 1, b + 1)]
    return tuple(sorted(MM.lat(*v) for v in vs))


SHAPES = {
    "straight3": [("U", 0, 0), ("D", 0, 0), ("U", 1, 0)],
    "straight5": [("U", 0, 0), ("D", 0, 0), ("U", 1, 0), ("D", 1, 0), ("U", 2, 0)],
    "zigzag7": [("U", 0, 0), ("D", 0, 0), ("D", -1, 0), ("U", 1, 0), ("U", -1, 1), ("D", 1, -1), ("D", -2, 1)],
    "straight7": [("U", 0, 0), ("D", 0, 0), ("U", 1, 0), ("D", 1, 0), ("U", 2, 0), ("D", 2, 0), ("U", 3, 0)],
    "straight11": [("U", 0, 0), ("D", 0, 0), ("D", -1, 0), ("U", 1, 0), ("U", -1, 0), ("D", 1, 0), ("D", -2, 0),
                   ("U", 2, 0), ("U", -2, 0), ("D", 2, 0), ("D", -3, 0)],
    "zigzag11": [("U", 0, 0), ("D", 0, 0), ("D", -1, 0), ("U", 1, 0), ("U", -1, 1), ("D", 1, -1), ("D", -2, 1),
                 ("U", 2, -1), ("U", -2, 1), ("D", 2, -1), ("D", -3, 1)],
}


def tiles(L, P, solver):
    region = T.Region(L)
    pl = region.placements(P)
    cov = {}
    for i, p in enumerate(pl):
        for c in p:
            cov.setdefault(c, []).append(i + 1)
    if len(cov) < len(region.cells):
        return False, len(pl)
    cl = [list(lits) for lits in cov.values()]
    top = len(pl)
    for lits in cov.values():
        top = T.amo(cl, lits, top)
    with Solver(name=solver, bootstrap_with=cl) as S:
        return S.solve(), len(pl)


if __name__ == "__main__":
    solver = sys.argv[1]
    for arg in sys.argv[2:]:
        name, L = arg.split(":")
        L = int(L)
        P = [cell(*c) for c in SHAPES[name]]
        t0 = time.time()
        res, npl = tiles(L, P, solver)
        print(f"{name} tiles Delta_{L}: {'SAT' if res else 'UNSAT'} ({npl} placements, {solver}, "
              f"{time.time() - t0:.1f}s)", flush=True)

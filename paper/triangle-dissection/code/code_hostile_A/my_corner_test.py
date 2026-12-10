"""Independent re-check of the polyiamond corner test (constructor_A.md Lemma 8.2, Cor. 8.3, 11-iamond sweep).

Own enumeration of free k-iamonds (in the (u,v) coordinates of my_model.py, canonical form under the 12 linear maps of
the grid, which are extracted from the exact isometry set of my_model.py), own placement generator (images of one
reference placement under the exact isometries of Delta_R that keep it inside), own CNF (clause for each must-cell,
2-product at-most-one for every cell), solved with minisat22 (code_A uses CaDiCaL).

W(P, r): disjoint placements of P inside Delta_{r+k-1}, each meeting Delta_r, covering every cell of Delta_r exactly once
(Delta_r = the corner triangle of side r at the origin = the cells of strip index < r).
usage: python3 my_corner_test.py k r [r2 ...]
"""
import sys
import time
from pysat.solvers import Solver
import my_model as MM


def linear_parts():
    I = MM.Inst(3, 1, "unit")
    Ls = sorted(set(g[:4] for g in I.G))
    assert len(Ls) == 12
    return Ls


LIN = linear_parts()


def lapply(L, p):
    a = L[0] * p[0] + L[1] * p[1]
    b = L[2] * p[0] + L[3] * p[1]
    assert a % 2 == 0 and b % 2 == 0
    return (a // 2, b // 2)


def nbrs(c):
    """the three edge-neighbours of a cell (vertex triple): reflect the opposite vertex in each edge."""
    out = []
    for i in range(3):
        P = c[i]
        Q, R = c[(i + 1) % 3], c[(i + 2) % 3]
        P2 = (Q[0] + R[0] - P[0], Q[1] + R[1] - P[1])
        out.append(tuple(sorted((Q, R, P2))))
    return out


def canon(cells):
    best = None
    for L in LIN:
        im = [tuple(sorted(lapply(L, p) for p in c)) for c in cells]
        pts = [p for c in im for p in c]
        # translate so that the lexicographically smallest vertex is at the origin (a lattice translation)
        m = min(pts)
        key = tuple(sorted(tuple(sorted((p[0] - m[0], p[1] - m[1]) for p in c)) for c in im))
        if best is None or key < best:
            best = key
    return best


def free_polyiamonds(k):
    c0 = tuple(sorted((MM.lat(0, 0), MM.lat(1, 0), MM.lat(0, 1))))
    cur = {canon([c0]): [c0]}
    for _ in range(k - 1):
        nxt = {}
        for cells in cur.values():
            cs = set(cells)
            for c in cells:
                for nb in nbrs(c):
                    if nb not in cs:
                        new = cells + [nb]
                        key = canon(new)
                        if key not in nxt:
                            nxt[key] = new
        cur = nxt
    return list(cur.values())


PERMS = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2)]


class Region:
    """cells of Delta_R; placements of P = images g(P) inside Delta_R over all grid isometries g.  Every grid isometry
    is the affine map sending the first cell of P onto some cell of Delta_R under one of the 6 vertex bijections, so
    scanning these 6 |Delta_R| maps is complete for placements inside Delta_R."""
    def __init__(self, R):
        self.cells = [tuple(sorted(c)) for c in MM.cells(R)]
        self.idx = {frozenset(c): i for i, c in enumerate(self.cells)}

    def placements(self, P):
        fr = MM.inv_frame(P[0])
        out = set()
        for cj in self.cells:
            for pm in PERMS:
                g = MM.affine_from(fr, tuple(cj[k] for k in pm))
                im = []
                for c in P:
                    j = self.idx.get(frozenset(MM.app(g, p) for p in c))
                    if j is None:
                        break
                    im.append(j)
                else:
                    out.add(frozenset(im))
        return [sorted(p) for p in out]


def amo(cl, lits, top):
    m = len(lits)
    if m <= 1:
        return top
    if m <= 5:
        for i in range(m):
            for j in range(i + 1, m):
                cl.append([-lits[i], -lits[j]])
        return top
    p = 1
    while p * p < m:
        p += 1
    q = (m + p - 1) // p
    r = list(range(top + 1, top + 1 + (m + q - 1) // q))
    top = r[-1]
    c = list(range(top + 1, top + 1 + q))
    top = c[-1]
    for k, l in enumerate(lits):
        cl.append([-l, r[k // q]])
        cl.append([-l, c[k % q]])
    top = amo(cl, r, top)
    return amo(cl, c, top)


def wedge(region, P, r):
    must = set(i for i, c in enumerate(region.cells) if all(MM.inside(p, r) for p in c))
    pl = [p for p in region.placements(P) if any(c in must for c in p)]
    cov = {}
    for i, p in enumerate(pl):
        for c in p:
            cov.setdefault(c, []).append(i + 1)
    cl = []
    for c in must:
        if c not in cov:
            return False
        cl.append(list(cov[c]))
    top = len(pl)
    for c, lits in cov.items():
        top = amo(cl, lits, top)
    with Solver(name="minisat22", bootstrap_with=cl) as S:
        return S.solve()


if __name__ == "__main__":
    k = int(sys.argv[1])
    rs = [int(a) for a in sys.argv[2:]]
    t0 = time.time()
    polys = free_polyiamonds(k)
    print(f"{len(polys)} free {k}-iamonds ({time.time()-t0:.1f}s)", flush=True)
    regions = {}
    surv = list(range(len(polys)))
    for r in rs:
        R = r + k - 1
        if R not in regions:
            regions[R] = Region(R)
        new = [i for i in surv if wedge(regions[R], polys[i], r)]
        print(f"corner test W(P,{r}) (region side {R}): {len(new)} of {len(surv)} survive ({time.time()-t0:.1f}s)",
              flush=True)
        surv = new
    for i in surv:
        print("survivor:", sorted(polys[i]))

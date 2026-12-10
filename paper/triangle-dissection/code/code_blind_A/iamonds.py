#!/usr/bin/env python3
"""R6: heptiamonds and equilateral triangles.

Cells: ('U',i,j), ('D',i,j) as in enc.py.  Cell centroid * 3 in lattice coords: U -> (3i+1, 3j+1), D -> (3i+2, 3j+2).
G acts by p -> M p + 3 t.

1. enumerate free K-iamonds (connected unions of K cells up to G);
2. corner test (Lemma 6.1 in blind_reconstruction_A.md): is there a family of pairwise disjoint copies inside the
   wedge W = {a >= 0, b >= 0} covering every cell of Delta_r ?  If not, no Delta_L with L >= r is tiled;
3. CNF for "Delta_L is tiled by copies of P" (exactly one placement per cell).
"""
import sys, json, hashlib, argparse
from enc import point_group


def cen3(c):
    t, i, j = c
    return (3 * i + 1, 3 * j + 1) if t == 'U' else (3 * i + 2, 3 * j + 2)


def from_cen3(p):
    x, y = p
    if x % 3 == 1 and y % 3 == 1:
        return ('U', (x - 1) // 3, (y - 1) // 3)
    if x % 3 == 2 and y % 3 == 2:
        return ('D', (x - 2) // 3, (y - 2) // 3)
    raise ValueError(p)


def neighbours(c):
    t, i, j = c
    if t == 'U':
        return [('D', i, j), ('D', i - 1, j), ('D', i, j - 1)]
    return [('U', i, j), ('U', i + 1, j), ('U', i, j + 1)]


GRP = point_group()


def act3(M, t, p):
    return (M[0][0] * p[0] + M[0][1] * p[1] + 3 * t[0], M[1][0] * p[0] + M[1][1] * p[1] + 3 * t[1])


def normalise(pts):
    mx = min(p[0] for p in pts) // 3
    my = min(p[1] for p in pts) // 3
    return tuple(sorted((p[0] - 3 * mx, p[1] - 3 * my) for p in pts))


def images(shape):
    """All distinct images (up to translation) of a shape (tuple of centroids*3) under the 12 point-group elements."""
    return sorted({normalise([act3(M, (0, 0), p) for p in shape]) for M in GRP})


def canon(shape):
    return images(shape)[0]


def free_iamonds(K):
    cur = {canon((cen3(('U', 0, 0)),))}
    for _ in range(K - 1):
        nxt = set()
        for sh in cur:
            cs = [from_cen3(p) for p in sh]
            S = set(cs)
            for c in cs:
                for d in neighbours(c):
                    if d not in S:
                        nxt.add(canon(tuple(cen3(x) for x in cs + [d])))
        cur = nxt
    return sorted(cur)


def placements_covering_region(shape, region, allowed):
    """All placements (frozensets of cells) of shape, contained in `allowed` (predicate), meeting `region`."""
    out = set()
    for im in images(shape):
        cells = [from_cen3(p) for p in im]
        for target in region:
            for c in cells:
                if c[0] != target[0]:
                    continue
                di, dj = target[1] - c[1], target[2] - c[2]
                pl = frozenset((x[0], x[1] + di, x[2] + dj) for x in cells)
                if all(allowed(x) for x in pl):
                    out.add(pl)
    return out


def tri_cells(L):
    return [('U', i, j) for i in range(L) for j in range(L - i)] + \
           [('D', i, j) for i in range(L - 1) for j in range(L - 1 - i)]


def corner_test(shape, r):
    """True iff some family of disjoint copies inside the wedge covers all cells of Delta_r (exhaustive DFS)."""
    region = tri_cells(r)
    order = sorted(region, key=lambda c: (c[1] + c[2], c[0] == 'D', c[1]))  # nearest the corner first
    in_wedge = lambda x: x[1] >= 0 and x[2] >= 0
    pls = placements_covering_region(shape, region, in_wedge)
    by_cell = {}
    for pl in pls:
        for c in pl:
            by_cell.setdefault(c, []).append(pl)
    covered = set()

    def dfs():
        tgt = next((c for c in order if c not in covered), None)
        if tgt is None:
            return True
        for pl in by_cell.get(tgt, []):
            if covered.isdisjoint(pl):
                covered.update(pl)
                if dfs():
                    return True
                covered.difference_update(pl)
        return False

    return dfs()


def tiling_cnf(shape, L, path):
    cells = tri_cells(L)
    S = set(cells)
    pls = sorted(placements_covering_region(shape, cells, lambda x: x in S), key=sorted)
    var = {pl: k + 1 for k, pl in enumerate(pls)}
    nv = len(pls)
    by_cell = {c: [] for c in cells}
    for pl in pls:
        for c in pl:
            by_cell[c].append(var[pl])
    clauses = []
    for c in cells:
        lits = by_cell[c]
        clauses.append(lits)
        # sequential-counter AMO
        if len(lits) > 1:
            s = list(range(nv + 1, nv + len(lits)))
            nv += len(lits) - 1
            clauses.append([-lits[0], s[0]])
            for k in range(1, len(lits) - 1):
                clauses += [[-lits[k], s[k]], [-s[k - 1], s[k]], [-lits[k], -s[k - 1]]]
            clauses.append([-lits[-1], -s[-1]])
    data = ("p cnf %d %d\n" % (nv, len(clauses)) + "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)).encode()
    open(path, "wb").write(data)
    json.dump([sorted(pl) for pl in pls], open(path + ".pl.json", "w"))
    return len(pls), nv, len(clauses), hashlib.md5(data).hexdigest()


def check_tiling(shape, L, chosen):
    """Exact combinatorial check: chosen placements are G-images of shape, pairwise disjoint, and cover Delta_L."""
    ims = set(images(shape))
    cells = set(tri_cells(L))
    seen = set()
    for pl in chosen:
        assert normalise([cen3(c) for c in pl]) in ims, "not a copy"
        for c in pl:
            assert c in cells and c not in seen
            seen.add(c)
    assert seen == cells
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--K", type=int, default=7)
    ap.add_argument("--rmax", type=int, default=7)
    ap.add_argument("--only", type=str, default=None, help="comma-separated shape indices")
    a = ap.parse_args()
    shapes = free_iamonds(a.K)
    print("free %d-iamonds: %d" % (a.K, len(shapes)))
    res = []
    for n, sh in enumerate(shapes):
        if a.only is not None and n not in {int(x) for x in a.only.split(",")}:
            continue
        cells = [from_cen3(p) for p in sh]
        first_fail = None
        for r in range(1, a.rmax + 1):
            if not corner_test(sh, r):
                first_fail = r
                break
        res.append(dict(index=n, cells=cells, corner_fails_at_r=first_fail))
        print(n, cells, "corner test fails at r =", first_fail)
    json.dump(res, open("/tmp/blindA/corner_K%d.json" % a.K, "w"))

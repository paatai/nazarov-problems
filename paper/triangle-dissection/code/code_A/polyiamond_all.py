"""Enumerate the free polyiamonds with k cells and test, for each, whether it tiles the triangle of side L
(congruent copies: rotations, reflections, lattice translations).

usage: python3 polyiamond_all.py k L1 [L2 ...] [--tl SECONDS]
"""
import sys
import json
import time
import kgrid as K
from polyiamond_tiling import cell_verts, region_tri, solve_tile


def neighbours(c):
    kind, a, b = c
    if kind == "U":
        return [("D", a, b), ("D", a - 1, b), ("D", a, b - 1)]
    return [("U", a, b), ("U", a + 1, b), ("U", a, b + 1)]


def canon(cells):
    best = None
    for mi in range(12):
        tri = [tuple(sorted(K.gapply((mi, 0, 0), p) for p in cell_verts(c))) for c in cells]
        mx = min(p[0] for t in tri for p in t)
        my = min(p[1] for t in tri for p in t)
        key = tuple(sorted(tuple((p[0] - mx, p[1] - my) for p in t) for t in tri))
        if best is None or key < best:
            best = key
    return best


def free_polyiamonds(k):
    cur = {canon([("U", 0, 0)]): [("U", 0, 0)]}
    for size in range(2, k + 1):
        nxt = {}
        for cells in cur.values():
            cs = set(cells)
            for c in cells:
                for nb in neighbours(c):
                    if nb not in cs:
                        new = cells + [nb]
                        key = canon(new)
                        if key not in nxt:
                            nxt[key] = new
        cur = nxt
    return list(cur.values())


if __name__ == "__main__":
    args = sys.argv[1:]
    tl = None
    if "--tl" in args:
        i = args.index("--tl")
        tl = float(args[i + 1])
        args = args[:i] + args[i + 2:]
    k = int(args[0])
    Ls = [int(a) for a in args[1:]]
    polys = free_polyiamonds(k)
    print(f"{len(polys)} free polyiamonds with {k} cells", flush=True)
    for L in Ls:
        region = region_tri(L)
        for pi, cells in enumerate(polys):
            tile = [cell_verts(c) for c in cells]
            nU = sum(1 for c in cells if c[0] == "U")
            label = f"poly{k}#{pi} (U={nU},D={k-nU}) tri L={L}"
            ok, chosen = solve_tile(tile, region, label, tl, quiet=True)
            with open(f"polyiamond{k}_log.txt", "a") as f:
                f.write(f"{label}: {ok}  cells={cells}\n")
            if ok:
                fn = f"polyiamond{k}_{pi}_tri_{L}.json"
                json.dump({"k": k, "poly": cells, "L": L, "tiles": chosen}, open(fn, "w"))
                print("FOUND, saved", fn, flush=True)

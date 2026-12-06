"""Convert a polyiamond tiling (JSON from polyiamond_tiling.py / polyiamond_sym.py) into the record format read by
check_exact.py and draw.py: pieces as lists of triangles (scaled coordinates) and explicit isometries phi_i with
phi_i(P_1) = P_i.

usage: python3 poly_record.py in.json out.json
"""
import sys
import json
import kgrid as K
from polyiamond_tiling import cell_verts


def find_isometry(P1, Pi):
    target = set(frozenset(tuple(p) for p in t) for t in Pi)
    tmx = min(p[0] for t in Pi for p in t)
    tmy = min(p[1] for t in Pi for p in t)
    for mi in range(12):
        img = [[K.gapply((mi, 0, 0), p) for p in t] for t in P1]
        lx = tmx - min(p[0] for t in img for p in t)
        ly = tmy - min(p[1] for t in img for p in t)
        if lx % 6 or ly % 6:
            continue
        if set(frozenset((p[0] + lx, p[1] + ly) for p in t) for t in img) == target:
            return [mi, lx, ly]
    raise ValueError("pieces not related by a grid isometry")


def convert(d):
    cells = [tuple(c) for c in d["cells"]]
    pieces = [[[list(p) for p in cell_verts(cells[c])] for c in tile] for tile in d["tiles"]]
    isos = [find_isometry(pieces[0], P) for P in pieces]
    L = d["L"]
    return {"s": L, "n": len(pieces), "mode": "polyiamond", "pieces": pieces, "isometries": isos,
            "coords": "lattice coords scaled by 6: point (x,y) = (x*e1 + y*e2)/6, e1=(1,0), e2=(1/2,sqrt3/2)",
            "isometry_format": "(m, lx, ly): p -> D6[m] p + (lx, ly); D6[m] = R^(m%6) F^(m//6), "
                               "R=[[0,-1],[1,1]], F=[[1,1],[0,-1]]"}


if __name__ == "__main__":
    rec = convert(json.load(open(sys.argv[1])))
    json.dump(rec, open(sys.argv[2], "w"))
    print(f"wrote {sys.argv[2]}: s={rec['s']} n={rec['n']}")

"""Exact G-invariant line arrangements and SAT search for dissections of a lattice triangle into n congruent unions of
faces, with isometries in G (p6m of the unit triangular tiling).

Lattice coordinates (x, y) <-> x e1 + y e2 (NOT scaled by 6 here).  All lines are {p : f(p) = c} with f an integer
linear functional and c an integer, so all faces have rational vertices; isometries of G are integer affine maps.

Line families (functional f; lines f = c for all integers c):
  grid lines            : y, x, x+y
  altitude lines        : x-y, 2x+y, x+2y
  tilted (direction d)  : the primitive functional vanishing on d, for d in the D6-orbit of a lattice vector v.
The union of the families for v and its D6-orbit is G-invariant.
"""
import sys
import time
import json
from fractions import Fraction as Fr
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

D6M = []
_R = ((0, -1), (1, 1))
_F = ((1, 1), (0, -1))


def _mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


_M = ((1, 0), (0, 1))
for _k in range(6):
    D6M.append(_M)
    _M = _mm(_R, _M)
_M = _F
for _k in range(6):
    D6M.append(_M)
    _M = _mm(_R, _M)


def mapply(M, p):
    return (M[0][0] * p[0] + M[0][1] * p[1], M[1][0] * p[0] + M[1][1] * p[1])


def functional_for_direction(d):
    from math import gcd
    a, b = d[1], -d[0]   # f(x,y) = a x + b y vanishes on d
    g = gcd(abs(a), abs(b))
    a, b = a // g, b // g
    if a < 0 or (a == 0 and b < 0):
        a, b = -a, -b
    return (a, b)


def families(tilt_vectors, mirror=True):
    fams = set()
    for d in ((1, 0), (0, 1), (-1, 1), (1, 1), (-1, 2), (-2, 1)):
        fams.add(functional_for_direction(d))
    for v in tilt_vectors:
        Ms = D6M if mirror else D6M[:6]
        for M in Ms:
            fams.add(functional_for_direction(mapply(M, v)))
    return sorted(fams)


def clip(poly, f, c):
    """split convex polygon (list of Fr points, ccw) by line f(p)=c; return (neg part, pos part) (possibly empty)."""
    a, b = f
    vals = [a * p[0] + b * p[1] - c for p in poly]
    if all(v >= 0 for v in vals):
        return None, poly
    if all(v <= 0 for v in vals):
        return poly, None
    neg, pos = [], []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        vp, vq = vals[i], vals[(i + 1) % n]
        if vp <= 0:
            neg.append(p)
        if vp >= 0:
            pos.append(p)
        if (vp < 0 < vq) or (vq < 0 < vp):
            t = vp / (vp - vq)
            r = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            neg.append(r)
            pos.append(r)
    return neg, pos


def area2(poly):
    s = 0
    n = len(poly)
    for i in range(n):
        s += poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1]
    return s


def arrangement_faces(tri, fams):
    """faces of the arrangement inside the (ccw) triangle tri (integer vertices)."""
    faces = [[(Fr(p[0]), Fr(p[1])) for p in tri]]
    for f in fams:
        vals = [f[0] * p[0] + f[1] * p[1] for p in tri]
        lo, hi = min(vals), max(vals)
        for c in range(lo + 1, hi):
            new = []
            for P in faces:
                neg, pos = clip(P, f, c)
                for Q in (neg, pos):
                    if Q is not None and area2(Q) != 0:
                        new.append(Q)
            faces = new
        # lines through vertices only touch: values lo, hi never cut the interior
    return faces


def centroid_key(P):
    n = len(P)
    return (sum(p[0] for p in P) / n, sum(p[1] for p in P) / n)


class ArrModel:
    def __init__(self, tri, n, tilt_vectors, mirror=True, proper_only=False, verbose=True):
        self.tri, self.n = tri, n
        fams = families(tilt_vectors, mirror=mirror)
        t0 = time.time()
        faces = arrangement_faces(tri, fams)
        # dedupe collinear vertices are harmless; keys by vertex average
        self.faces = faces
        self.keys = [centroid_key(P) for P in faces]
        self.kidx = {k: i for i, k in enumerate(self.keys)}
        assert len(self.kidx) == len(faces)
        self.areas = [area2(P) for P in faces]
        tot = area2([(Fr(p[0]), Fr(p[1])) for p in tri])
        assert sum(self.areas) == tot
        self.total_area2 = tot
        if verbose:
            print(f"[arr] families={len(fams)} faces={len(faces)} ({time.time()-t0:.1f}s)", flush=True)
        # group elements: (mi, lx, ly); candidates with M T + l meeting T
        xs = [p[0] for p in tri]
        ys = [p[1] for p in tri]
        G = []
        imgs = []
        mrange = range(6) if proper_only else range(12)
        for mi in mrange:
            M = D6M[mi]
            mt = [mapply(M, p) for p in tri]
            mx = [p[0] for p in mt]
            my = [p[1] for p in mt]
            for lx in range(min(xs) - max(mx) - 1, max(xs) - min(mx) + 2):
                for ly in range(min(ys) - max(my) - 1, max(ys) - min(my) + 2):
                    im = []
                    hit = 0
                    for k in self.keys:
                        q = mapply(M, k)
                        q = (q[0] + lx, q[1] + ly)
                        j = self.kidx.get(q)
                        im.append(j)
                        if j is not None:
                            hit += 1
                    if hit:
                        G.append((mi, lx, ly))
                        imgs.append(im)
        self.G, self.imgs = G, imgs
        if verbose:
            print(f"[arr] |G'|={len(G)} ({time.time()-t0:.1f}s)", flush=True)

    def build(self, corner_face=None):
        pool = IDPool()
        cnf = CNF()
        Nf = len(self.faces)
        x = [pool.id(("x", a)) for a in range(Nf)]
        u = [pool.id(("u", gi)) for gi in range(len(self.G))]
        cover = [[] for _ in range(Nf)]
        idg = self.G.index((0, 0, 0))
        for gi, im in enumerate(self.imgs):
            for a in range(Nf):
                b = im[a]
                if b is None:
                    cnf.append([-u[gi], -x[a]])
                else:
                    if gi == idg:
                        z = x[a]
                    else:
                        z = pool.id(("z", gi, a))
                        cnf.append([-z, u[gi]])
                        cnf.append([-z, x[a]])
                        cnf.append([z, -u[gi], -x[a]])
                    cover[b].append(z)
        for b in range(Nf):
            if not cover[b]:
                cnf.append([])
                continue
            cnf.append(cover[b][:])
            enc = CardEnc.atmost(lits=cover[b], bound=1, vpool=pool, encoding=EncType.seqcounter)
            cnf.extend(enc.clauses)
        enc = CardEnc.equals(lits=u, bound=self.n, vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(enc.clauses)
        cnf.append([u[idg]])
        if corner_face is None:
            # a face having the first triangle vertex as a vertex
            v0 = (Fr(self.tri[0][0]), Fr(self.tri[0][1]))
            corner_face = next(i for i, P in enumerate(self.faces) if v0 in P)
        cnf.append([x[corner_face]])
        self.pool, self.cnf, self.x, self.u = pool, cnf, x, u
        return cnf

    def solve(self, solver="cadical195", verbose=True):
        t0 = time.time()
        with Solver(name=solver, bootstrap_with=self.cnf.clauses) as S:
            if verbose:
                print(f"[solve] vars={self.pool.top} clauses={len(self.cnf.clauses)}", flush=True)
            ok = S.solve()
            dt = time.time() - t0
            if verbose:
                print(f"[solve] result={ok} time={dt:.1f}s", flush=True)
            if not ok:
                return ok, None
            mdl = set(l for l in S.get_model() if l > 0)
            Sset = [a for a in range(len(self.faces)) if self.x[a] in mdl]
            Fset = [gi for gi in range(len(self.G)) if self.u[gi] in mdl]
            return ok, (Sset, Fset)

    def record(self, sol):
        Sset, Fset = sol
        pieces = []
        for gi in Fset:
            im = self.imgs[gi]
            pieces.append([im[a] for a in Sset])
        return {
            "tri": self.tri, "n": self.n,
            "isometries": [list(self.G[gi]) for gi in Fset],
            "pieces": [[[[str(c) for c in p] for p in self.faces[f]] for f in pc] for pc in pieces],
            "coords": "lattice coords: (x,y) = x e1 + y e2, e1=(1,0), e2=(1/2,sqrt3/2)",
            "isometry_format": "(m, lx, ly): p -> D6[m] p + (lx, ly); D6[m] = R^(m%6) F^(m//6), R=[[0,-1],[1,1]], F=[[1,1],[0,-1]]",
        }


if __name__ == "__main__":
    # example: python3 arrangement.py 7   -> tilted triangle of side sqrt7
    which = sys.argv[1]
    mirror = (len(sys.argv) < 3 or sys.argv[2] != "nomirror")
    if which == "7":
        tri = [(0, 0), (2, 1), (-1, 3)]
        tilt = [(2, 1)]
        n = 7
    else:
        raise SystemExit("unknown")
    M = ArrModel(tri, n, tilt, mirror=mirror)
    M.build()
    ok, sol = M.solve()
    if ok:
        rec = M.record(sol)
        fn = f"arr_sol_{which}.json"
        json.dump(rec, open(fn, "w"))
        print("saved", fn)

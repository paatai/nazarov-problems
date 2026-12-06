"""Driver: tilted lattice triangles T_v = (0, v, R v), area N(v) = a^2+ab+b^2 unit cells, n congruent pieces made of
faces of a G-invariant arrangement (kisrhombille lines + tilted lines in the D6-orbit of v, offsets in (1/den)Z).

usage: python3 run_tilted.py a b n [den] [scale]
  scale k: use the triangle k*T_v (area k^2 N(v)).
"""
import sys
import json
import time
from fractions import Fraction as Fr
from collections import Counter
import arrangement as A


def families_den(tilt, den):
    fams = A.families(tilt, mirror=True)
    return fams, den


def faces_with_den(tri, fams, den, tilt):
    base = set(A.functional_for_direction(d) for d in ((1, 0), (0, 1), (-1, 1), (1, 1), (-1, 2), (-2, 1)))
    faces = [[(Fr(p[0]), Fr(p[1])) for p in tri]]
    for f in fams:
        d = 1 if f in base else den
        vals = [f[0] * p[0] + f[1] * p[1] for p in tri]
        lo, hi = min(vals), max(vals)
        c = Fr(lo) + Fr(1, d)
        while c < hi:
            new = []
            for P in faces:
                neg, pos = A.clip(P, f, c)
                for Q in (neg, pos):
                    if Q is not None and A.area2(Q) != 0:
                        new.append(Q)
            faces = new
            c += Fr(1, d)
    return faces


class TiltModel(A.ArrModel):
    def __init__(self, tri, n, tilt, den=1, verbose=True):
        self.tri, self.n = tri, n
        fams = A.families(tilt, mirror=True)
        t0 = time.time()
        faces = faces_with_den(tri, fams, den, tilt)
        self.faces = faces
        self.keys = [A.centroid_key(P) for P in faces]
        self.kidx = {k: i for i, k in enumerate(self.keys)}
        assert len(self.kidx) == len(faces)
        self.areas = [A.area2(P) for P in faces]
        tot = A.area2([(Fr(p[0]), Fr(p[1])) for p in tri])
        assert sum(self.areas) == tot
        if verbose:
            print(f"[tilt] tri={tri} n={n} den={den} faces={len(faces)} ({time.time()-t0:.1f}s)", flush=True)
        xs = [p[0] for p in tri]
        ys = [p[1] for p in tri]
        G, imgs = [], []
        for mi in range(12):
            M = A.D6M[mi]
            mt = [A.mapply(M, p) for p in tri]
            mx = [p[0] for p in mt]
            my = [p[1] for p in mt]
            for lx in range(min(xs) - max(mx) - 1, max(xs) - min(mx) + 2):
                for ly in range(min(ys) - max(my) - 1, max(ys) - min(my) + 2):
                    im = []
                    hit = 0
                    for k in self.keys:
                        q = A.mapply(M, k)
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
            print(f"[tilt] |G'|={len(G)} ({time.time()-t0:.1f}s)", flush=True)

    def orbit_check(self):
        Nf = len(self.faces)
        par = list(range(Nf))

        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            return a
        for im in self.imgs:
            for a, b in enumerate(im):
                if b is not None:
                    ra, rb = find(a), find(b)
                    if ra != rb:
                        par[ra] = rb
        cls = Counter(find(a) for a in range(Nf))
        bad = [c for c in cls.values() if c % self.n]
        return len(cls), bad


if __name__ == "__main__":
    a, b, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    den = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    k = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    v = (a, b)
    Rv = (-b, a + b)
    tri = [(0, 0), (k * v[0], k * v[1]), (k * Rv[0], k * Rv[1])]
    M = TiltModel(tri, n, [v], den=den)
    norb, bad = M.orbit_check()
    print(f"[orbits] {norb} orbits; counts not divisible by n: {bad[:10]}", flush=True)
    if bad:
        print("[result] EMPTY by orbit counting", flush=True)
        sys.exit(0)
    M.build()
    ok, sol = M.solve()
    if ok:
        rec = M.record(sol)
        fn = f"tilt_sol_{a}_{b}_n{n}_d{den}_k{k}.json"
        json.dump(rec, open(fn, "w"))
        print("saved", fn)

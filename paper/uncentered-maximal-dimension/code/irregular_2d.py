"""Hostile audit of constructor F: Lemma F1a(iii), Lemma F1c, Theorem F1 and
Corollary F1(a) on irregular planar open sets U (non-convex polygons, holes),
for several symmetric norms K.  Everything geometric is exact (K-distance to
segments, ray exits); only the integrals are Monte Carlo.  Evidence only.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 irregular_2d.py
"""
import numpy as np

rng = np.random.default_rng(20261210)


# ---------------------------------------------------------------- norms K
class PolyNorm:
    """Symmetric convex polygon K given by its vertices (counter-clockwise)."""

    def __init__(self, verts, name):
        self.V = np.asarray(verts, float)
        self.name = name
        m = len(self.V)
        A = []
        for i in range(m):
            p, q = self.V[i], self.V[(i + 1) % m]
            nrm = np.array([q[1] - p[1], p[0] - q[0]])
            nrm = nrm / (nrm @ p)            # facet {<nrm,x> = 1}
            A.append(nrm)
        self.A = np.array(A)
        self.R = np.abs(self.V).max()

    def norm(self, X):
        return (X @ self.A.T).max(axis=-1)

    def h(self, v):
        return (v @ self.V.T).max(axis=-1)

    def sample(self, N):
        out = []
        while sum(len(o) for o in out) < N:
            X = rng.uniform(-self.R, self.R, (2 * N, 2))
            out.append(X[self.norm(X) <= 1])
        return np.concatenate(out)[:N]

    def dist_seg(self, C, a, b):
        """exact K-distance from points C to the segment [a,b]"""
        d = np.minimum(self.norm(C - a), self.norm(C - b))
        e = b - a
        for w in self.V:                 # vertex c + r w hits a + t e
            det = -w[0] * e[1] + w[1] * e[0]
            if abs(det) < 1e-14:
                continue
            rhs = a - C
            r = (rhs[:, 0] * (-e[1]) - rhs[:, 1] * (-e[0])) / det
            t = (w[0] * rhs[:, 1] - w[1] * rhs[:, 0]) / det
            ok = (r > 0) & (t >= 0) & (t <= 1)
            d = np.where(ok, np.minimum(d, r), d)
        return d


class Disc:
    name = "disc"
    R = 1.0

    def norm(self, X):
        return np.linalg.norm(X, axis=-1)

    def h(self, v):
        return np.linalg.norm(v, axis=-1)

    def sample(self, N):
        r = np.sqrt(rng.uniform(0, 1, N))
        a = rng.uniform(0, 2 * np.pi, N)
        return np.c_[r * np.cos(a), r * np.sin(a)]

    def dist_seg(self, C, a, b):
        e = b - a
        t = np.clip(((C - a) @ e) / (e @ e), 0, 1)
        P = a + t[:, None] * e
        return np.linalg.norm(C - P, axis=1)


def hexagon():
    ang = np.pi / 3 * np.arange(6) + 0.2
    return PolyNorm(np.c_[np.cos(ang), 0.6 * np.sin(ang)], "hexagon")


def random_sym_polygon(k):
    ang = np.sort(rng.uniform(0, np.pi, k))
    rad = rng.uniform(0.4, 1.0, k)
    P = np.c_[rad * np.cos(ang), rad * np.sin(ang)]
    P = np.r_[P, -P]
    from_hull = convex_hull(P)
    return PolyNorm(from_hull, "random%d" % len(from_hull))


def convex_hull(P):
    P = sorted(map(tuple, P))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return np.array(lo[:-1] + up[:-1])


NORMS = [PolyNorm([[1, 1], [-1, 1], [-1, -1], [1, -1]], "square"),
         PolyNorm([[1, 0], [0, 1], [-1, 0], [0, -1]], "diamond"),
         hexagon(), Disc(), random_sym_polygon(5)]


# ---------------------------------------------------------------- open sets U
class PolySet:
    """open set bounded by closed polygonal rings (even-odd rule)."""

    def __init__(self, rings, name):
        self.rings = [np.asarray(r, float) for r in rings]
        self.name = name
        segs = []
        for r in self.rings:
            for i in range(len(r)):
                segs.append((r[i], r[(i + 1) % len(r)]))
        self.segs = segs
        allp = np.concatenate(self.rings)
        self.lo, self.hi = allp.min(0), allp.max(0)

    def inside(self, X):
        c = np.zeros(len(X), bool)
        x, y = X[:, 0], X[:, 1]
        for a, b in self.segs:
            cond = (a[1] > y) != (b[1] > y)
            with np.errstate(divide="ignore", invalid="ignore"):
                xc = a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            c ^= cond & (x < xc)
        return c

    def sample(self, N):
        out = []
        while sum(len(o) for o in out) < N:
            X = rng.uniform(self.lo, self.hi, (4 * N, 2))
            out.append(X[self.inside(X)])
        return np.concatenate(out)[:N]

    def delta(self, K, C):
        d = np.full(len(C), np.inf)
        for a, b in self.segs:
            d = np.minimum(d, K.dist_seg(C, a, b))
        return d

    def exit(self, C, TH):
        """b_theta(c) for paired rows of C and TH"""
        best = np.full(len(C), np.inf)
        for a, b in self.segs:
            e = b - a
            det = -TH[:, 0] * e[1] + TH[:, 1] * e[0]
            rhs = a - C
            with np.errstate(divide="ignore", invalid="ignore"):
                r = (rhs[:, 0] * (-e[1]) - rhs[:, 1] * (-e[0])) / det
                t = (TH[:, 0] * rhs[:, 1] - TH[:, 1] * rhs[:, 0]) / det
            ok = (np.abs(det) > 1e-14) & (r > 1e-13) & (t >= 0) & (t <= 1)
            best = np.where(ok, np.minimum(best, r), best)
        return best


def star(k, r1, r2, phase=0.0, c=(0, 0)):
    ang = phase + np.pi * np.arange(2 * k) / k
    rad = np.where(np.arange(2 * k) % 2 == 0, r1, r2)
    return np.c_[c[0] + rad * np.cos(ang), c[1] + rad * np.sin(ang)]


def box(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def comb(teeth, w, hgt, base=0.15):
    L = 2 * teeth * w - w
    P = [[0, 0], [L, 0]]
    for i in range(teeth - 1, -1, -1):
        xl, xr = 2 * i * w, 2 * i * w + w
        P += [[xr, hgt], [xl, hgt]]
        if i > 0:
            P += [[xl, base], [xl - w, base]]
    return P


def random_polygon(k):
    ang = np.sort(rng.uniform(0, 2 * np.pi, k))
    rad = rng.uniform(0.2, 1.0, k)
    return np.c_[rad * np.cos(ang), rad * np.sin(ang)]


SETS = [PolySet([box(-1, -1, 1, 1)], "square"),
        PolySet([[[0, 0], [2, 0], [2, 1], [1, 1], [1, 2], [0, 2]]], "L-shape"),
        PolySet([star(5, 1.0, 0.35)], "5-star"),
        PolySet([star(12, 1.0, 0.8)], "12-star"),
        PolySet([comb(6, 0.1, 1.0)], "comb"),
        PolySet([box(-1, -1, 1, 1), star(3, 0.3, 0.1, c=(0.4, 0.4)),
                 box(-0.7, -0.7, -0.2, -0.5), star(6, 0.2, 0.12, c=(0.5, -0.5)),
                 box(-0.8, 0.2, -0.6, 0.8)], "square-with-holes"),
        PolySet([box(-1, -1, 1, 1), box(-0.9, -0.9, 0.9, 0.9)], "thin-frame"),
        PolySet([random_polygon(25)], "random-polygon"),
        PolySet([box(0, 0, 1, 0.05)], "needle")]

LAMS = [0.25, 0.5, 0.75, 0.9, 0.97]


def cap_sigma(V, TH, mu):
    """sigma_K{theta: <v,theta> > mu} for each row v of V (MC over TH)"""
    return ((V @ TH.T) > mu).mean(axis=1)


def tau(K, TH, mu, ndir=720):
    ang = np.linspace(0, 2 * np.pi, ndir, endpoint=False)
    V = np.c_[np.cos(ang), np.sin(ang)]
    V = V / K.h(V)[:, None]
    return cap_sigma(V, TH, mu).max()


def run(N=40000, Nth=4000):
    worst = {}
    print("ratios are Out/|U|; chain: Out <= (1-l^2)E[1_E] <= F1-line <= F1-grad"
          " <= (1-l^2)*2*tau <= (1-l)(1+2l)")
    for K in NORMS:
        TH_pool = K.sample(Nth)
        TH_pool = TH_pool / K.norm(TH_pool)[:, None]        # cone measure
        for U in SETS:
            C = U.sample(N)
            d = U.delta(K, C)
            TH = K.sample(N)
            TH = TH / K.norm(TH)[:, None]
            bt = U.exit(C, TH)
            hstep = 1e-7
            at = (U.delta(K, C - hstep * TH) - U.delta(K, C + hstep * TH)) / (2 * hstep)
            gx = (U.delta(K, C + [hstep, 0]) - U.delta(K, C - [hstep, 0])) / (2 * hstep)
            gy = (U.delta(K, C + [0, hstep]) - U.delta(K, C - [0, hstep])) / (2 * hstep)
            G = -np.c_[gx, gy]
            hk = K.h(G)
            badh = (hk > 1 + 1e-4).mean()
            sub = rng.choice(N, 3000, replace=False)
            for lam in LAMS:
                # Out by Monte Carlo
                Y = C + (d / lam)[:, None] * K.sample(N)
                out = 1 - U.inside(Y).mean()
                # Lemma F1a(iii): (1-lam^n) * (sigma x Lebesgue)(E) / |U|
                chain1 = (1 - lam ** 2) * (bt <= d / lam).mean()
                # Theorem F1, mu = max(2 lam - 1, 0): line form (a_theta by
                # finite differences) and gradient form
                mu = max(2 * lam - 1, 0.0)
                fac = (1 - mu) / (lam - mu)
                chain2 = (1 - lam ** 2) * fac * (at > mu).mean()
                chain3 = (1 - lam ** 2) * fac * cap_sigma(G[sub], TH_pool, mu).mean()
                t = tau(K, TH_pool, mu)
                chain4 = (1 - lam ** 2) * fac * t
                bnd = (1 - lam) * (1 + 2 * lam) if lam >= 0.5 else 1.0
                flag = ""
                if not (out <= chain1 + 0.01 and chain1 <= chain2 + 0.01
                        and abs(chain2 - chain3) <= 0.05 and chain3 <= chain4 + 0.01
                        and (lam < 0.5 or chain4 <= bnd + 0.01) and out <= bnd + 0.01):
                    flag = "  <-- CHECK"
                if badh > 1e-3:
                    flag += "  frac h_K(-grad)>1: %.4f" % badh
                print("%-9s %-18s lam=%.2f  Out=%.4f  F1a=%.4f  F1c=%.4f  "
                      "grad=%.4f  tau=%.4f  CorF1=%.4f  Out/(1-l)=%.3f%s"
                      % (K.name, U.name, lam, out, chain1, chain2, chain3,
                         chain4, bnd, out / (1 - lam), flag))
                key = (K.name, lam)
                worst[key] = max(worst.get(key, 0), out / (1 - lam))
    print("\nmax over U of Out/((1-lam)|U|) (Cor F1(a) allows 1+2lam for lam>=1/2):")
    for k, v in sorted(worst.items()):
        print("  K=%-10s lam=%.2f  %.3f" % (k[0], k[1], v))


if __name__ == "__main__":
    run()

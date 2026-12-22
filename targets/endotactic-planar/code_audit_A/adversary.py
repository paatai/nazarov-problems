# Curated by Paata Ivanisvili
"""Test C: dynamics with adversarial switching of the rates in [1/5,5].

For random endotactic networks with dim S = 2 a verified polygon Q (level K, see polygon_test.py) and a larger polygon Q' (level 3K)
are built.  Trajectories start on or just inside the boundary of Q' and are driven by five adversaries:
  side   : smallest possible velocity along the conormal of the side of Q' (or of Q) that is relatively closest,
  cw/ccw : the most clockwise / counterclockwise velocity (extremal trajectories of the planar control system),
  random : random vertices of the box of rates, switched at random times,
  grow   : largest growth of sum (log x_i)^2 (towards the boundary or towards infinity).
Explicit Euler steps in all coordinates x_i with relative changes of at most `rel` per step: linear conservation laws are preserved
and every small coordinate keeps its relative accuracy.
Reported: exits from Q' (relative overshoot > 5 rel), number of trajectories that are absorbed by Q, exits from Q after absorption.
usage: adversary.py seed number_of_networks steps
"""
import sys, random, time, collections
import numpy as np
from geometry import *
import polygon_test as PT

ETA = 0.2
STRAT = ["side", "cw", "ccw", "random", "grow"]


class Num:
    """double-precision evaluation of the slacks of the half-planes, accurate relative to the size of the small coordinates"""

    def __init__(self, poly, corners, K, M):
        ts = mp.mpf(10) ** (-K)
        self.forms = []      # (fun index data) slack = A*xi + B*zeta - BD, scale
        self.poly = poly
        d = poly.d
        for ci, (kind, hs) in enumerate(corners):
            for s, h in enumerate(hs):
                o = hs[1 - s]
                iE = max(poly.edges[h.edge][1], key=lambda i: h.p[i])
                if kind == "strip":
                    k = max(range(d), key=lambda i: h.q[i])
                    ze = (k, float(h.q[k]), float(h.c[k]), float(h.p[k]))
                else:
                    jE = max(poly.edges[o.edge][1], key=lambda i: h.q[i])
                    ze = (jE, float(h.q[jE]), 0.0, 0.0)
                Lam = ts if h.iota == 1 else 1 / ts
                BD = h.iota * Lam
                if kind == "strip" and s == 1:
                    BD = BD - PT.tomp(hs[0].A(hs[0].rho_min))
                As = [h.A(u) for u in h.mu]
                for i in range(h.N + 1):
                    if i:
                        BD = BD + PT.tomp(As[i] - As[i - 1]) * ts ** PT.tomp(h.sig[i])
                    if i == 0 and s == 1:
                        continue
                    lin = np.array([float(As[i] * v[0] + h.B * v[1]) for v in h.vv])
                    self.forms.append((iE, float(h.p[iE]), ze, float(As[i]), float(h.B), float(BD), float(Lam), lin))
        for e, (key, ZE) in enumerate(poly.edges):
            i = ZE[0]
            c = poly.a[i], poly.b[i]
            tot = sum(poly.a[k] for k in ZE), sum(poly.b[k] for k in ZE)
            ratio = tot[0] / c[0] if c[0] != 0 else tot[1] / c[1]
            self.forms.append((i, float(1 / ratio), None, 1.0, 0.0, float(mp.mpf(10) ** (-M)), float(mp.mpf(10) ** (-M)), None))
        self.edge_lin = None

    def set_edge_lin(self, net):
        new = []
        for (iE, p, ze, A, B, BD, sc, lin) in self.forms:
            if lin is None:
                a, b = self.poly.a[iE], self.poly.b[iE]
                lin = np.array([float((al * a + be * b)) / p for P, (al, be) in net])
            new.append((iE, p, ze, A, B, BD, sc, lin))
        self.forms = new
        self.LIN = np.array([f[7] for f in new])

    def slack(self, x):
        """array (sides, trajectories) of (l_j - c_j)/scale_j"""
        out = []
        for (iE, p, ze, A, B, BD, sc, lin) in self.forms:
            xi = x[:, iE] / p
            if ze is None:
                out.append((xi - BD) / sc)
            else:
                k, q, c, pk = ze
                zeta = (x[:, k] - c - pk * xi) / q
                out.append((A * xi + B * zeta - BD) / sc)
        return np.array(out)


def start_points(poly, corners, K, M, rng, n):
    """points on the boundary of Q(K,M), slightly pushed towards x0"""
    mp.mp.dps = 40 + 3 * M
    hp = PT.half_planes(poly, corners, K, [mp.mpf(10) ** (-M)] * len(poly.edges))
    sd = [s for s in PT.sides(hp) if s is not None]
    pts = []
    for _ in range(n):
        p, d, lo, hi = rng.choice(sd)
        L = hi - lo
        g = L * mp.mpf(10) ** (-rng.random() * 0.5 * mp.mp.dps * rng.random())
        t = lo + g if rng.random() < 0.5 else hi - g
        y = ((p[0] + t * d[0]), (p[1] + t * d[1]))
        x = [PT.tomp(poly.x0[i]) + PT.tomp(poly.a[i]) * y[0] + PT.tomp(poly.b[i]) * y[1] for i in range(poly.d)]
        pts.append([float(u) for u in x])
    return np.array(pts)


def run(net, poly, big, small, x, strat, steps, rel, nprng):
    d = poly.d
    Pm = np.array([[float(p) for p in P] for P, v in net])
    V = np.array([[float(v[0] * poly.a[i] + v[1] * poly.b[i]) for i in range(d)] for P, v in net])
    v2 = np.array([[float(v[0]), float(v[1])] for P, v in net])
    m, T = len(net), len(x)
    strat = np.array(strat)
    rnd = np.where(nprng.random((T, m)) < 0.5, ETA, 1 / ETA)
    absorbed = np.zeros(T, bool)
    exits_big = exits_small = 0
    worst_big, worst_small = np.inf, np.inf
    alive = np.ones(T, bool)
    first_abs = np.full(T, -1)
    for it in range(steps):
        lx = np.log(x)
        e = lx @ Pm.T
        e -= e.max(axis=1, keepdims=True)          # time change: does not alter the trajectories as curves
        g = np.exp(e)
        kap = np.empty((T, m))
        sb = big.slack(x)
        ss = small.slack(x)
        for s in range(5):
            J = strat == s
            if not J.any():
                continue
            if s == 0:
                use_small = absorbed[J]
                jb = big.LIN[np.argmin(sb[:, J], axis=0)]
                js = small.LIN[np.argmin(ss[:, J], axis=0)]
                L = np.where(use_small[:, None], js, jb)
                kap[J] = np.where(L > 0, ETA, 1 / ETA)
            elif s in (1, 2):
                sg = 1.0 if s == 1 else -1.0
                k = np.ones((J.sum(), m))
                for _ in range(6):
                    u = (k * g[J]) @ v2
                    cr = u[:, :1] * v2[None, :, 1] - u[:, 1:2] * v2[None, :, 0]
                    k = np.where(sg * cr < 0, 1 / ETA, ETA)
                kap[J] = k
            elif s == 3:
                ch = nprng.random((T, m)) < 0.01
                rnd = np.where(ch, np.where(rnd > 1, ETA, 1 / ETA), rnd)
                kap[J] = rnd[J]
            else:
                c = (lx[J] / x[J]) @ V.T
                kap[J] = np.where(c > 0, 1 / ETA, ETA)
        F_ = (kap * g) @ V
        r = np.max(np.abs(F_) / x, axis=1)
        dt = rel / np.maximum(r, 1e-300)
        x = x + dt[:, None] * F_
        mb = big.slack(x).min(axis=0)
        ms = small.slack(x).min(axis=0)
        worst_big = min(worst_big, mb.min())
        new = (ms > 0) & ~absorbed
        first_abs[new] = it
        if absorbed.any():
            worst_small = min(worst_small, ms[absorbed].min())
        absorbed |= new
    return worst_big, worst_small, absorbed, first_abs


def main():
    seed, num, steps = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rel = 0.01
    rng = random.Random(seed)
    nprng = np.random.default_rng(seed)
    stats = collections.Counter()
    wb, ws = np.inf, np.inf
    t0 = time.time()
    while stats["networks"] < num:
        case = PT.random_case(rng)
        if case is None:
            continue
        net, a, b, x0, typ = case
        poly = Polygon(x0, a, b)
        corners = build_corners(poly, net)
        for kind, hs in corners:
            for h in hs:
                h.choose(rng)
        r = PT.search(poly, net, corners, 8)
        if r is None:
            stats["skipped (needs K > 8)"] += 1
            continue
        K, M, cnt, w = r
        K2, M2 = 3 * K, 3 * M
        mp.mp.dps = 40 + 3 * M2
        ok, msg, _, _ = PT.check(poly, net, corners, K2, [mp.mpf(10) ** (-M2)] * len(poly.edges), 8)
        if not ok or M2 > 250:
            stats["skipped (level 3K out of double range or not verified)"] += 1
            continue
        small, big = Num(poly, corners, K, M), Num(poly, corners, K2, M2)
        small.set_edge_lin(net); big.set_edge_lin(net)
        T = 40
        x = start_points(poly, corners, K2, M2, rng, T)
        strat = [i % 5 for i in range(T)]
        w1, w2, ab, fa = run(net, poly, big, small, x, strat, steps, rel, nprng)
        stats["networks"] += 1
        stats["type " + typ] += 1
        stats["shape " + poly.shape()] += 1
        stats["trajectories"] += T
        for s in range(5):
            stats["absorbed by Q, adversary " + STRAT[s]] += int(ab[np.array(strat) == s].sum())
        wb, ws = min(wb, w1), min(ws, w2)
        if w1 < -5 * rel:
            stats["EXIT FROM Q'"] += 1
            print("EXIT FROM Q'", seed, stats["networks"], w1, net, a, b, x0, flush=True)
        if w2 < -5 * rel:
            stats["EXIT FROM Q"] += 1
            print("EXIT FROM Q", seed, stats["networks"], w2, net, a, b, x0, flush=True)
        if not ab.all():
            print("not yet absorbed:", stats["networks"], typ, poly.shape(), "K", K, "M", M, [STRAT[strat[i]] for i in range(T) if not ab[i]], flush=True)
    print(f"seed {seed}: most negative relative slack: Q' {wb:.3g}, Q (after absorption) {ws:.3g}; time {time.time()-t0:.0f}s")
    for k in sorted(stats):
        print("  ", k, stats[k])


if __name__ == "__main__":
    main()

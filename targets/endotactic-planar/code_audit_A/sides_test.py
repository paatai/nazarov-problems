# Curated by Paata Ivanisvili
"""Test A: the statement (4.2) + Lemma 3(i) on every side of every corner chain, worst-case rates.

For random endotactic networks with dim S = 2 (weakly reversible and not weakly reversible, 3 to 5 species, exponents of
both signs) and random classes: build the chain of Section 5 at level 10^-K, find the first K in a doubling sequence for
which all sampled velocities are positive, then re-test at 2K, 5K and 20K (the lemma claims positivity for ALL small levels).
usage: sides_test.py seed number_of_networks
"""
import sys, random, time, collections
from geometry import *

ETA = mp.mpf(1) / 5
mp.mp.dps = 40


def tomp(f):
    return mp.mpf(f.numerator) / f.denominator


def chain(h, other, K):
    """D_i, xi_i of the chain in the half-corner h at the level theta_* = 10^-K."""
    ts = mp.mpf(10) ** (-K)
    Lam = ts if h.iota == 1 else 1 / ts
    As = [h.A(m) for m in h.mu]
    BD0 = h.iota * Lam
    if h.kind == "strip" and h.second:
        BD0 = BD0 - tomp(other.A(other.rho_min))       # the line L_0 is defined in the coordinates of the first half-corner
    xi = [None] + [ts ** tomp(s) for s in h.sig[1:]]
    D = [BD0 / tomp(h.B)]
    for i in range(1, h.N + 1):
        D.append(D[-1] + tomp((As[i] - As[i - 1]) / h.B) * xi[i])
    return As, D, xi, Lam


def point(h, xi, ze):
    return [tomp(h.c[i]) + tomp(h.p[i]) * xi + tomp(h.q[i]) * ze for i in range(h.poly.d)]


def test_half(net, h, other, K, npts=7):
    """smallest normalized worst-case velocity over the sides of the half-corner; also checks xi_{i+1}<=xi<=xi_i is the active part."""
    As, D, xi, Lam = chain(h, other, K)
    worst = mp.inf
    info = None
    for i in range(0, h.N + 1):
        lin = [As[i] * v[0] + h.B * v[1] for v in h.vv]
        if i == 0:
            hi = mp.mpf(1) / 2 if h.kind == "strip" else abs(D[0] * tomp(h.B)) / (abs(tomp(As[0])) + abs(tomp(h.B)))
            lo = xi[1]
        else:
            hi = xi[i]
            lo = xi[i + 1] if i < h.N else xi[i] * mp.mpf(10) ** (-10 * K)
        for t in range(npts):
            s = mp.mpf(t) / (npts - 1)
            X = hi ** (1 - s) * lo ** s
            Z = D[i] - tomp(As[i] / h.B) * X
            # order of the graphs, (5.3)
            for j in range(h.N + 1):
                zj = D[j] - tomp(As[j] / h.B) * X
                assert (Z - zj) * h.iota >= -mp.mpf(10) ** (-30) * abs(Z), "order of the graphs violated"
            x = point(h, X, Z)
            assert all(u > 0 for u in x), "point of the chain outside the open class"
            w = worst_velocity(net, x, lin, ETA)
            if w < worst:
                worst, info = w, (i, t)
    return worst, info


def main():
    seed, num = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    stats = collections.Counter()
    bad = 0
    t0 = time.time()
    maxK = 0
    while stats["networks"] < num:
        d = rng.choice([3, 3, 4, 4, 5])
        a, b = random_basis(rng, d, rng.choice(["any", "sparse", "positive"]))
        den = rng.choice([1, 1, 2, 5])
        if rng.random() < 0.45:
            net = weakly_reversible(rng, d, a, b, den, -2, 3)
            if not spans(net):
                continue
            typ = "WR"
        else:
            net = endotactic_not_wr(rng, d, a, b, den, -2, 3)
            if net is None:
                continue
            typ = "WR" if is_weakly_reversible(net, a, b) else "endo"
        x0 = [F(rng.randint(1, 12), rng.choice([1, 2, 3])) for _ in range(d)]
        if rng.random() < 0.3:                       # degenerate classes: several coordinates vanish at a common vertex
            x0 = [F(rng.randint(1, 2)) for _ in range(d)]
        poly = Polygon(x0, a, b)
        corners = build_corners(poly, net)
        ok = True
        for kind, hs in corners:
            hs[0].second, hs[1].second = False, True
            for h in hs:
                h.choose(rng)
            # Lemma 1(iv): the same covector at rho_min
            u = [(h.A(h.rho_min), h.B) for h in hs]
            for r in range(len(net)):
                assert u[0][0] * hs[0].vv[r][0] + u[0][1] * hs[0].vv[r][1] == u[1][0] * hs[1].vv[r][0] + u[1][1] * hs[1].vv[r][1]
            for h, o in ((hs[0], hs[1]), (hs[1], hs[0])):
                K = 2
                while True:
                    try:
                        w, info = test_half(net, h, o, K)
                    except AssertionError as e:
                        w, info = mp.mpf(-1), str(e)
                    if w > 0:
                        break
                    K *= 2
                    if K > 200000:
                        break
                if w <= 0:
                    ok = False
                    print("FAILURE", seed, stats["networks"], kind, info, net, a, b, x0)
                    break
                for f in (2, 5, 20):
                    w2, info2 = test_half(net, h, o, f * K)
                    if w2 <= 0:
                        ok = False
                        print("NOT MONOTONE", seed, stats["networks"], kind, K, f, info2, net, a, b, x0)
                maxK = max(maxK, K)
                stats["half-corner " + kind] += 1
                stats["sides"] += h.N + 1
            if not ok:
                break
        stats["networks"] += 1
        stats["type " + typ] += 1
        stats["shape " + poly.shape()] += 1
        if any(p < 0 for P, v in net for p in P):
            stats["with negative exponents"] += 1
        bad += (not ok)
    print(f"seed {seed}: networks {stats['networks']}, failures {bad}, largest first K {maxK}, time {time.time()-t0:.0f}s")
    for k in sorted(stats):
        print("  ", k, stats[k])


main()

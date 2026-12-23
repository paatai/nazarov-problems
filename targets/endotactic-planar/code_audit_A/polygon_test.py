# Curated by Paata Ivanisvili
"""Test B (end to end): Proposition 5.

Builds ALL half-planes {l >= c} of Q(lambda,Y,delta) in the coordinates of the class, cuts them with each other in
high-precision arithmetic, and checks on every side that is really present
  - Q is bounded, all x_i > 0 on Q, x0 is in Q,
  - the worst-case velocity (rates in [1/5,5]) along the conormal of the side is positive (about 40 points per side,
    logarithmically spaced from both ends).
Then the same with (lambda,Y) at levels 2K and 4K and with much smaller delta, and the monotonicity of the constants c_j.
usage: polygon_test.py seed number_of_networks [Kmax]
"""
import sys, random, time, collections
from geometry import *

ETA = mp.mpf(1) / 5


def tomp(f):
    return mp.mpf(f.numerator) / f.denominator


def linear_forms(h):
    """xi(y) = (l1,y)+l0, zeta(y) = (m1,y)+m0, exact."""
    a, b, o = h.dxi, h.dze, h.origin
    det = a[0] * b[1] - a[1] * b[0]
    l = (b[1] / det, -b[0] / det)
    m = (-a[1] / det, a[0] / det)
    return l, -(l[0] * o[0] + l[1] * o[1]), m, -(m[0] * o[0] + m[1] * o[1])


def half_planes(poly, corners, K, delta):
    """list of (normal (exact), constant (mp), tag): normal.y >= constant"""
    out = []
    ts = mp.mpf(10) ** (-K)
    for ci, (kind, hs) in enumerate(corners):
        for s, h in enumerate(hs):
            Lam = ts if h.iota == 1 else 1 / ts
            BD = h.iota * Lam
            if kind == "strip" and s == 1:
                BD = BD - tomp(hs[0].A(hs[0].rho_min))
            l, l0, m, m0 = linear_forms(h)
            As = [h.A(u) for u in h.mu]
            for i in range(h.N + 1):
                if i:
                    BD = BD + tomp(As[i] - As[i - 1]) * ts ** tomp(h.sig[i])
                if i == 0 and s == 1:
                    continue
                n = (As[i] * l[0] + h.B * m[0], As[i] * l[1] + h.B * m[1])
                out.append((n, BD - tomp(As[i] * l0 + h.B * m0), (ci, s, i)))
    for e, (key, ZE) in enumerate(poly.edges):
        n = (sum(poly.a[i] for i in ZE), sum(poly.b[i] for i in ZE))
        out.append((n, delta[e] - tomp(sum(poly.x0[i] for i in ZE)), ("edge", e)))
    return out


def sides(hp):
    """for every half-plane the segment of its boundary line inside all the others (None if empty)"""
    res = []
    N = [(tomp(n[0]), tomp(n[1])) for n, c, t in hp]
    for j, (n, c, tag) in enumerate(hp):
        n1, n2 = N[j]
        q = n1 * n1 + n2 * n2
        p = (n1 * c / q, n2 * c / q)
        d = (-n2, n1)
        lo, hi = -mp.inf, mp.inf
        for k, (nk, ck, tk) in enumerate(hp):
            if k == j:
                continue
            g = N[k][0] * d[0] + N[k][1] * d[1]
            f = ck - (N[k][0] * p[0] + N[k][1] * p[1])
            if n[0] * nk[1] - n[1] * nk[0] == 0:
                if f > 0:
                    lo, hi = mp.mpf(1), mp.mpf(0)
                    break
                continue
            if g > 0:
                lo = max(lo, f / g)
            else:
                hi = min(hi, f / g)
            if lo > hi:
                break
        res.append((p, d, lo, hi) if lo < hi else None)
    return res


def check(poly, net, corners, K, delta, npts=18):
    """returns (ok, message, number of sides, smallest normalized velocity)"""
    hp = half_planes(poly, corners, K, delta)
    if any(c > 0 for n, c, t in hp):          # x0 has the coordinates y = 0
        return False, "x0", 0, None
    sd = sides(hp)
    worst, count = mp.inf, 0
    R = mp.mp.dps / 2
    for (n, c, tag), s in zip(hp, sd):
        if s is None:
            continue
        p, d, lo, hi = s
        if lo == -mp.inf or hi == mp.inf:
            return False, "unbounded", count, None
        count += 1
        lin = [n[0] * al + n[1] * be for P, (al, be) in net]
        L = hi - lo
        pts = [lo, hi, (lo + hi) / 2]
        for t in range(1, npts):
            g = L * mp.mpf(10) ** (-(t / npts) ** 2 * R)
            pts += [lo + g, hi - g]
        for t in pts:
            y = (p[0] + t * d[0], p[1] + t * d[1])
            x = [tomp(poly.x0[i]) + tomp(poly.a[i]) * y[0] + tomp(poly.b[i]) * y[1] for i in range(poly.d)]
            if min(x) <= 0:
                return False, "not in the open class", count, None
            with mp.workdps(30):
                w = worst_velocity(net, [+u for u in x], lin, ETA)
            if w <= 0:
                return False, tag, count, w
            worst = min(worst, w)
    return True, None, count, worst


def search(poly, net, corners, Kmax):
    smax = max(h.sig[h.N] for k, hs in corners for h in hs)
    K = 1
    while K <= Kmax:
        M = int(K * max(1, float(smax))) + 2
        for _ in range(4):
            mp.mp.dps = 40 + 3 * M
            if mp.mp.dps > 6000:
                return None
            delta = [mp.mpf(10) ** (-M)] * len(poly.edges)
            ok, msg, cnt, w = check(poly, net, corners, K, delta)
            if ok:
                return K, M, cnt, w
            if msg not in ("x0",) and not (isinstance(msg, tuple) and msg[0] == "edge"):
                break
            M *= 2
        K = K * 2 if K >= 2 else K + 1
    return None


def random_case(rng):
    d = rng.choice([3, 3, 4, 4, 5])
    a, b = random_basis(rng, d, rng.choice(["any", "sparse", "positive"]))
    den = rng.choice([1, 1, 2, 5])
    if rng.random() < 0.45:
        net = weakly_reversible(rng, d, a, b, den, -2, 3)
        if not spans(net):
            return None
        typ = "WR"
    else:
        net = endotactic_not_wr(rng, d, a, b, den, -2, 3)
        if net is None:
            return None
        typ = "WR" if is_weakly_reversible(net, a, b) else "endo"
    x0 = [F(rng.randint(1, 12), rng.choice([1, 2, 3])) for _ in range(d)]
    if rng.random() < 0.3:
        x0 = [F(rng.randint(1, 2)) for _ in range(d)]
    return net, a, b, x0, typ


def main():
    seed, num = int(sys.argv[1]), int(sys.argv[2])
    Kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 48
    rng = random.Random(seed)
    stats = collections.Counter()
    t0 = time.time()
    while stats["networks"] < num:
        case = random_case(rng)
        if case is None:
            continue
        net, a, b, x0, typ = case
        poly = Polygon(x0, a, b)
        corners = build_corners(poly, net)
        for kind, hs in corners:
            for h in hs:
                h.choose(rng)
        stats["networks"] += 1
        r = search(poly, net, corners, Kmax)
        if r is None:
            stats["no polygon found with K <= Kmax (small exponent gaps)"] += 1
            print("not found:", stats["networks"], typ, poly.shape(), "smallest gap",
                  float(min(h.gap for k, hs in corners for h in hs)), flush=True)
            continue
        K, M, cnt, w = r
        stats["polygon found"] += 1
        stats["type " + typ] += 1
        stats["shape " + poly.shape()] += 1
        stats["sides tested"] += cnt
        # all smaller parameters must work as well
        bad = []
        hp0 = half_planes(poly, corners, K, [mp.mpf(10) ** (-M)] * len(poly.edges))
        for f, g in ((1, 3), (2, 2), (4, 4)):
            mp.mp.dps = 40 + 3 * M * g
            hp1 = half_planes(poly, corners, f * K, [mp.mpf(10) ** (-M * g)] * len(poly.edges))
            if f > 1 and not all(c1 < c0 for (n0, c0, t), (n1, c1, s) in zip(hp0, hp1)):
                bad.append(("constants not monotone", f))
            ok, msg, cnt2, w2 = check(poly, net, corners, f * K, [mp.mpf(10) ** (-M * g)] * len(poly.edges), 12)
            stats["sides tested"] += cnt2
            if not ok:
                bad.append((f, g, msg, w2))
        if bad:
            stats["VIOLATION AT SMALLER PARAMETERS"] += 1
            print("VIOLATION", seed, stats["networks"], K, M, bad, net, a, b, x0, flush=True)
    print(f"seed {seed}, time {time.time()-t0:.0f}s")
    for k in sorted(stats):
        print("  ", k, stats[k])


if __name__ == "__main__":
    main()

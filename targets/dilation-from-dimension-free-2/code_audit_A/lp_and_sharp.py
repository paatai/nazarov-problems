"""Curated by Paata Ivanisvili

Independent numerical tests for the hostile audit of constructor_A.md (nothing here is a proof).

 1. Linear program: minimize int alpha subject to 0 <= alpha <= 1, alpha = 1 on (0,u) and
    int alpha dnu >= nu(0,u)^delta for truncated exponentials nu on (y,z), y < u < z.  Expected optimum: u^delta.
 2. The density of Proposition 4 against random log-concave functions (log f = minimum of random affine functions, cut off
    to a random interval), and int alpha = u^delta.
 3. The sets A of 5.1: smallest margin in nu(A) >= nu(D)^delta over truncated exponentials on (0,z) (by 5.2 it is enough to take
    y = 0), grid search plus local optimization in (slope, right end point); coordinates measured from u.
 4. The operation sharp on an interval: for random sets B (unions of intervals) the components of A^sharp are computed by
    maximizing (6.1) over truncated exponentials (grid and bisection); then mu(A) >= mu(A^sharp)^delta is tested with exact
    integrals for random log-concave mu, and A_delta is compared with A^sharp.
 5. Prolongation: for A of 5.1 and x in D = (0,u) the supremum of the left side of (6.1), when (0,1) is prolonged to (-R,1) and
    (-R,0] is added to A.  A value > 1 means that x is not in the sharp-core any more (property (E0) fails for sharp).
"""
import math
import sys
import numpy as np
from scipy.integrate import quad as squad
from scipy.optimize import linprog, minimize
from scipy.special import betainc
from scipy.stats import beta as betalaw

rng = np.random.default_rng(20261222)


def expint(s, a, b):
    """int_a^b e^{s(x-b)} dx (normalized at the right end for s > 0, at the left end for s < 0: e^{s(x-a)})"""
    if abs(s) * (b - a) < 1e-9:
        return b - a
    return -math.expm1(-abs(s) * (b - a)) / abs(s)


def weights(s, y, z, edges):
    """nu(cell) for nu = e^{sx} on (y,z), normalized; cells given by edges"""
    lo, hi = np.clip(edges[:-1], y, z), np.clip(edges[1:], y, z)
    ref = z if s > 0 else y
    if abs(s) < 1e-9:
        w = hi - lo
    else:
        w = (np.exp(s * (hi - ref)) - np.exp(s * (lo - ref))) / s
    return w / w.sum()


def part1():
    for delta, u in ((0.3, 0.2), (0.5, 0.05), (0.5, 0.5), (0.7, 0.2), (0.7, 0.8)):
        n = 160
        t = np.linspace(0, 1, n + 1) ** 2                          # cells finer near u
        edges = np.concatenate([[0.0], u + (1 - u) * t])
        rows, rhs = [], []
        slopes = np.concatenate([[0.0], np.geomspace(0.3, 400, 34), -np.geomspace(0.3, 60, 12)])
        for z in np.concatenate([u + (1 - u) * np.geomspace(0.004, 1, 26)]):
            for y in (0.0, 0.5 * u):
                for s in slopes:
                    w = weights(s, y, z, edges)
                    rows.append(-w[1:]); rhs.append(w[0] - w[0] ** delta)
        c = np.diff(edges)[1:]
        res = linprog(c, A_ub=np.array(rows), b_ub=np.array(rhs), bounds=[(0, 1)] * n, method="highs")
        val = u + res.fun if res.status == 0 else float("nan")
        print(f"   delta={delta}, u={u}: LP optimum {val:.6f}, u^delta = {u ** delta:.6f}, status {res.status}")


def alpha_closed(r, u, delta):
    """closed form found in the audit: alpha_delta(r) = I_tau(delta, 1-delta), tau = u(1-r)/(r(1-u)) for r >= u (I = regularized
    incomplete beta function); compared with the definition in part 2"""
    r = np.asarray(r, float)
    return np.where(r <= u, 1.0, betainc(delta, 1 - delta, np.clip(u * (1 - r) / (np.maximum(r, u) * (1 - u)), 0, 1)))


def alpha_prop4(r, u, delta):
    if r <= u:
        return 1.0
    p = (1 - r) / (1 - u)                                          # X > r iff T < p
    f = lambda q: 1 / (betalaw.ppf(q, delta, 1 - delta) * (u - 1) + 1)
    top = betalaw.cdf(p, delta, 1 - delta)
    return u ** delta * squad(f, 0, top, limit=200)[0]


def part2(trials, m):
    worst, mass, diff = 9.9, 0.0, 0.0
    for delta, u in ((0.3, 0.2), (0.5, 0.5), (0.7, 0.05)):
        x = (np.arange(m) + 0.5) / m
        a = alpha_closed(x, u, delta)
        for r in rng.uniform(u, 1, 12):
            diff = max(diff, abs(alpha_prop4(r, u, delta) - float(alpha_closed(r, u, delta))))
        mass = max(mass, abs(a.mean() - u ** delta))
        for _ in range(trials):
            k = rng.integers(1, 6)
            sl = rng.normal(0, 1, k) * 10 ** rng.uniform(-1, 2, k)
            xo = rng.uniform(0, 1, k)
            g = np.min(sl[:, None] * (x[None, :] - xo[:, None]) + rng.uniform(0, 3, k)[:, None], axis=0)
            lo, hi = np.sort(rng.uniform(0, 1, 2)) if rng.random() < 0.6 else (0, 1)
            f = np.exp(g - g.max()) * (x >= lo) * (x <= hi)
            D, tot = f[x < u].sum(), f.sum()
            if D <= 1e-12 * tot or D >= tot * (1 - 1e-12):
                continue
            worst = min(worst, (a * f).sum() / (D ** delta * tot ** (1 - delta)))
    print(f"   grid {m}: smallest quotient of the two sides of (4.1): {worst:.5f} (>= 1 up to the grid error); |int alpha - u^delta| <= {mass:.1e}; |closed form - definition| <= {diff:.1e}")


def make_set(u, d1, M, J=None):
    """B of 5.1 as a list of intervals (from right to left)"""
    q = 1 - 1 / M
    J = J or int(math.log(1e-13) / math.log(q))
    r = u + (1 - u) * q ** np.arange(J + 2)
    be = 1 - alpha_closed(r[1:], u, d1)
    le = r[:-1] - r[1:]
    be = np.clip(be, 0, 1)
    return [(r[j] - be[j] * le[j], r[j]) for j in range(J + 1)], 1 - float(np.dot(be, le))


def part3():
    """v = nu(D).  Two quantities must be >= 0: for v >= 1/2 the relative margin (1 - v^delta - nu(B)) / (1 - v^delta), and for
    v < 1/2 the number log(nu(A) / v^delta), with nu(A) summed over the pieces of A (no cancellation).  Coordinates are
    measured from u, so that nothing is lost for z close to u."""
    for u, delta, d1, M in ((0.2, 0.5, 0.42, 60), (0.05, 0.5, 0.42, 60), (0.5, 0.3, 0.24, 80), (0.5, 0.7, 0.6, 40), (0.2, 0.5, 0.42, 6)):
        q = 1 - 1 / M
        J = int(math.log(1e-13) / math.log(q))
        rr = (1 - u) * q ** np.arange(J + 2)
        be = 1 - betainc(d1, 1 - d1, u * (1 - u - rr[1:]) / ((u + rr[1:]) * (1 - u)))
        le = rr[:-1] - rr[1:]
        R, L = rr[:-1], rr[:-1] - be * le
        size = 1 - float(np.dot(be, le))

        def both(lL, lz, sign):
            z = (1 - u) * math.exp(-max(0.0, min(lz, 23.0)))       # z - u between 1e-10 (1-u) and 1-u
            k = math.exp(max(-9.0, min(lL, 7.0))) / z
            piece = lambda lo, hi: (np.exp(k * (hi - z)) if sign > 0 else np.exp(-k * lo)) * -np.expm1(-k * (hi - lo))
            b = float(np.sum(piece(np.minimum(L, z), np.minimum(R, z))))
            a = float(np.sum(piece(np.minimum(rr[1:], z), np.minimum(L, z))))
            if sign > 0:
                logD = -k * z + math.log(-math.expm1(-k * u)); f = 1.0
            else:
                logD = math.log(-math.expm1(-k * u)); f = math.exp(-k * u)      # everything divided by e^{ku}
            a, b, D = f * a, f * b, math.exp(max(logD, -700.0))
            tot = a + b + D
            if D >= 0.5 * tot:
                if a + b < 1e-280:
                    return 9.0, 9.0
                c = -math.expm1(delta * math.log1p(-(a + b) / tot))
                return (c - b / tot) / c, 9.0
            return 9.0, math.log((a + D) / tot) - delta * (logD - math.log(tot))

        out = []
        for which in (0, 1):
            best = (9.0, None)
            for sign in (1, -1):
                f = lambda a, b: both(a, b, sign)[which]
                cand = sorted((f(a, b), a, b) for a in np.linspace(-6, 7, 40) for b in np.linspace(0, 23, 120))[:25]
                for v, a, b in cand:
                    if v > 8:
                        continue
                    res = minimize(lambda t: f(t[0], t[1]), [a, b], method="Nelder-Mead", options=dict(maxiter=300, xatol=1e-7, fatol=1e-13))
                    if res.fun < best[0]:
                        best = (float(res.fun), math.exp(res.x[0]), (1 - u) * math.exp(-max(0, res.x[1])), sign)
            out.append(best)
        print(f"   u={u}, delta={delta}, delta'={d1}, M={M}: |A| = {size:.4f} (u^delta = {u ** delta:.4f}, (1.3): {delta * u + 1 - delta:.4f});"
              f" min margin (v >= 1/2) {out[0][0]:.4f} at L={out[0][1]:.3g}, z-u={out[0][2]:.3g}, sign {out[0][3]};"
              f" min log(nu(A)/v^delta) (v < 1/2) {out[1][0]:.4f} at L={out[1][1]:.3g}, z-u={out[1][2]:.3g}, sign {out[1][3]}", flush=True)


def sup61(x, B, lo, hi, delta, slopes, ends):
    """max over truncated exponentials on [y,z] in (lo,hi) of nu(B cap [y,x)) + nu([x,z])^delta, both orientations"""
    best = 0.0
    for flip in (1, -1):
        if flip == 1:
            xx, BB, l, h = x, B, lo, hi
        else:
            xx, BB, l, h = -x, [(-b, -a) for a, b in B], -hi, -lo
        ys = np.unique(np.concatenate([l + (xx - l) * ends, [a for a, b in BB if a < xx]])); zs = h - (h - xx) * ends
        for y in ys:
            if y >= xx:
                continue
            seg = [(max(a, y), min(b, xx)) for a, b in BB if a < xx and b > y]
            if not seg:
                continue
            sa, sb = np.array([v[0] for v in seg]), np.array([v[1] for v in seg])
            for z in zs:
                if z <= xx:
                    continue
                s = slopes / (z - y)
                zero = np.abs(slopes) < 1e-9
                F = lambda v: np.where(zero, v - y, np.expm1(s * (v - y)) / np.where(zero, 1, s))
                tot = F(z)
                E = np.exp(np.outer(s, sa - y)) * np.expm1(np.outer(s, sb - sa)) / np.where(zero, 1, s)[:, None]
                b = np.where(zero, float(np.sum(sb - sa)), E.sum(axis=1))
                best = max(best, float(np.max(b / tot + ((tot - F(xx)) / tot) ** delta)))
    return best


def in_core(x, B, lo, hi, delta):
    pts = sorted([lo, hi] + [a for a, b in B] + [b for a, b in B])
    m = lambda c, d: sum(max(0, min(b, d) - max(a, c)) for a, b in B)
    return all(m(p, x) <= delta * (x - p) + 1e-12 for p in pts if p < x) and all(m(x, p) <= delta * (p - x) + 1e-12 for p in pts if p > x)


def piecewise(sl, xo, co):
    """breakpoints of g = min_i (sl_i (x-xo_i) + co_i) on (0,1)"""
    pts = {0.0, 1.0}
    for i in range(len(sl)):
        for j in range(i):
            if abs(sl[i] - sl[j]) > 1e-12:
                x = (co[j] - co[i] + sl[i] * xo[i] - sl[j] * xo[j]) / (sl[i] - sl[j])
                if 0 < x < 1:
                    pts.add(float(x))
    return sorted(pts)


def integral(lo, hi, sl, xo, co, pts, top):
    tot = 0.0
    for p, q in zip(pts[:-1], pts[1:]):
        a, b = max(lo, p), min(hi, q)
        if b <= a:
            continue
        m = (a + b) / 2
        i = int(np.argmin(sl * (m - xo) + co)); s = sl[i]
        va, vb = s * (a - xo[i]) + co[i] - top, s * (b - xo[i]) + co[i] - top
        tot += (math.exp(vb) - math.exp(va)) / s if abs(s) * (b - a) > 1e-9 else math.exp(va) * (b - a)
    return tot


T_FINE = np.concatenate([[0.0], np.geomspace(0.02, 600, 50), -np.geomspace(0.02, 600, 50)])
Z_FINE = np.unique(np.concatenate([[1.0], np.geomspace(1e-4, 1, 22), 1 - np.geomspace(1e-3, 0.5, 10)]))


def lhs(x, sa, sb, y, z, t, delta):
    """left side of (6.1) for slopes t/(z-y) (array t), intervals of B given by sa, sb"""
    t = np.atleast_1d(np.asarray(t, float)); s = t / (z - y); zero = np.abs(t) < 1e-9; s1 = np.where(zero, 1, s)
    ref = np.where(t > 0, z, y)
    G = lambda p, q: np.where(zero, q - p, np.exp(s * (p - ref)) * np.expm1(s * (q - p)) / s1)
    a, b = np.clip(sa, y, x), np.clip(sb, y, x)
    tot = G(y, z); m = sum(G(p, q) for p, q in zip(a, b) if q > p)
    return m / tot + np.clip(G(x, z) / tot, 0, 1) ** delta


def sup_fine(x, B, delta, stop=None):
    """supremum of the left side of (6.1), K = (0,1), by grid search and local optimization.  The left end points of the intervals
    of B are used as values of y: the maximum is usually attained there."""
    best, arg = 0.0, None
    for flip in (1, -1):
        xx, BB, l, h = (x, B, 0.0, 1.0) if flip == 1 else (-x, [(-b, -a) for a, b in B], -1.0, 0.0)
        sa, sb = np.array([q[0] for q in BB]), np.array([q[1] for q in BB])
        left = sa[sa < xx]
        if not len(left):
            continue
        ys = np.unique(np.concatenate([[l], left, np.linspace(l, xx, 12)[:-1]])); cand = []
        for y in ys:
            for e in Z_FINE:
                z = xx + (h - xx) * e
                v = lhs(xx, sa, sb, y, z, T_FINE, delta); k = int(np.argmax(v)); cand.append((float(v[k]), y, e, T_FINE[k]))
        cand.sort(key=lambda q: -q[0])
        if cand[0][0] > best:
            best, arg = cand[0][0], (flip,) + cand[0][1:]
        if stop and best > stop:
            return best, arg
        for v, y, e, t in cand[:3]:
            f = lambda p: -float(lhs(xx, sa, sb, y, xx + (h - xx) * min(max(math.exp(p[0]), 1e-7), 1.0), math.sinh(min(max(p[1], -7), 7)), delta)[0])
            r = minimize(f, [math.log(e), math.asinh(t)], method="Nelder-Mead", options=dict(maxiter=300, xatol=1e-9, fatol=1e-14))
            if -r.fun > best:
                best, arg = -float(r.fun), (flip, y, min(math.exp(r.x[0]), 1.0), math.sinh(r.x[1]))
    return best, arg


def components(B, delta):
    """components of A^sharp: coarse search on a grid that is refined around every interval of B, end points by bisection with
    sup_fine"""
    S0 = np.concatenate([[0.0], np.geomspace(0.05, 60, 26), -np.geomspace(0.05, 60, 26)])
    E0 = np.concatenate([[0.0], np.linspace(0.02, 0.98, 15)])
    e = np.array([1e-6, 0.5, 2, 5, 12])
    g = np.unique(np.concatenate([(np.arange(200) + 0.5) / 200] + [np.concatenate([[(p + q) / 2], p - (q - p) * e, q + (q - p) * e]) for p, q in B]))
    g = g[(g > 0) & (g < 1)]; n = len(g)
    free = lambda x: not any(a <= x < b for a, b in B)
    ok = lambda x: free(x) and sup_fine(x, B, delta, 1 + 1e-9)[0] <= 1 + 1e-9
    c0 = [free(x) and sup61(x, B, 0.0, 1.0, delta, S0, E0) <= 1 + 1e-9 for x in g]
    out, i = [], 0
    while i < n:
        if not c0[i]:
            i += 1; continue
        j = i
        while j + 1 < n and c0[j + 1]:
            j += 1
        p, q = i, j
        while p <= q and not ok(g[p]):
            p += 1
        while q >= p and not ok(g[q]):
            q -= 1
        if p <= q:
            lo, hi = 0.0, 1.0
            if p > 0:
                a, b = g[p - 1], g[p]
                for _ in range(14):
                    m = (a + b) / 2
                    a, b = (a, m) if ok(m) else (m, b)
                lo = float(a)
            if q < n - 1:
                a, b = g[q], g[q + 1]
                for _ in range(14):
                    m = (a + b) / 2
                    a, b = (m, b) if ok(m) else (a, m)
                hi = float(b)
            out.append((lo, hi))
        i = j + 1
    return out


def part4(sets):
    """Two earlier versions gave quotients down to 0.98.  Both were errors of the test (a coarse grid; test measures whose left end
    is never the left end of an interval of B, so that A^sharp came out too large), see the audit, Section 5."""
    worst, viol, gain = 9.9, 0, 0.0
    for _ in range(sets):
        delta = rng.uniform(0.2, 0.8)
        k = rng.integers(1, 5)
        c = np.sort(rng.uniform(0, 1, 2 * k))
        shrink = rng.uniform(0.1, 1, k)
        B = [(float(c[2 * i]), float(c[2 * i] + shrink[i] * (c[2 * i + 1] - c[2 * i]))) for i in range(k)]
        comps = components(B, delta)
        t = rng.uniform(0, 1, 400)
        core = [x for x in t if not any(a <= x < b for a, b in B) and in_core(x, B, 0.0, 1.0, delta)]
        viol += sum(not any(lo - 1e-5 <= x <= hi + 1e-5 for lo, hi in comps) for x in core)
        gain = max(gain, sum(hi - lo for lo, hi in comps) - len(core) / 400)
        for _ in range(60):
            kk = rng.integers(1, 5)
            sl = rng.normal(0, 1, kk) * 10 ** rng.uniform(-1, 1.7, kk); xo = rng.uniform(0, 1, kk); co = rng.uniform(0, 2, kk)
            pts = piecewise(sl, xo, co); top = max(float(np.min(sl * (q - xo) + co)) for q in pts)
            I = lambda a, b: integral(a, b, sl, xo, co, pts, top)
            tot, S = I(0, 1), sum(I(a, b) for a, b in comps)
            if S > 0:
                worst = min(worst, (1 - sum(I(a, b) for a, b in B) / tot) / (S / tot) ** delta)
    print(f"   {sets} random sets, 60 densities each: smallest mu(A)/mu(A^sharp)^delta = {worst:.8f}; core points outside sharp: {viol};"
          f" largest measure of A^sharp minus A_delta (about): {gain:.3f}")


def part5():
    slopes = np.concatenate([[0.0], np.geomspace(0.05, 200, 40), -np.geomspace(0.05, 60, 20)])
    ends = np.concatenate([[0.0], np.geomspace(1e-4, 0.98, 24)])
    u, delta, d1, M = 0.2, 0.5, 0.42, 60
    B, size = make_set(u, d1, M)
    B = [b for b in B if b[1] - b[0] > 1e-7]
    for x in (0.05, 0.15, 0.19):
        row = []
        for R in (0.0, 0.1, 0.5, 1.0, 3.0, 10.0):
            row.append(sup61(-x, [(-b, -a) for a, b in B], -1.0, R, delta, slopes, ends))
        print(f"   x = {x}: sup of (6.1) when K = (0,1) is prolonged to (-R,1), R = 0, 0.1, 0.5, 1, 3, 10: " + " ".join(f"{v:.4f}" for v in row)
              + f";  x in A_delta: {in_core(x, B, 0.0, 1.0, delta)}")


if __name__ == "__main__":
    quick = len(sys.argv) > 1
    print("1. linear program"); part1()
    print("2. Proposition 4")
    for m in (2000, 8000, 32000):
        rng = np.random.default_rng(5); part2(200 if quick else 1500, m)
    print("3. the sets of 5.1"); part3()
    print("4. the operation sharp"); part4(4 if quick else 15)
    print("5. prolongation"); part5()

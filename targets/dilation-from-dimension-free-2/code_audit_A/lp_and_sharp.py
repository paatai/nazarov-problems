"""Curated by Paata Ivanisvili

Independent numerical tests for the hostile audit of constructor_A.md (nothing here is a proof).

 1. Linear program: minimize int alpha subject to 0 <= alpha <= 1, alpha = 1 on (0,u) and
    int alpha dnu >= nu(0,u)^delta for truncated exponentials nu on (y,z), y < u < z.  Expected optimum: u^delta.
 2. The density of Proposition 4 against random log-concave functions (log f = minimum of random affine functions, cut off
    to a random interval), and int alpha = u^delta.
 3. The sets A of 5.1: smallest value of nu(A)/nu(D)^delta over truncated exponentials, by local optimization in
    (slope, right end point) from many starting points, exact integrals in extended precision.
 4. The operation sharp on an interval: for random sets B (unions of intervals) the set D_* is computed on a grid by
    maximizing (6.1) over truncated exponentials; then mu(A) >= mu(A^sharp)^delta is tested for random log-concave mu, and
    A_delta is compared with A^sharp.
 5. Prolongation: for the sets A of 5.1, the largest R such that the points of D near u stay in the sharp-core of
    A + [1, 1+R) (this property fails for sharp and holds for A_delta).
"""
import math
import sys
import numpy as np
from mpmath import mp, mpf, exp as mexp, quad
from scipy.integrate import quad as squad
from scipy.optimize import linprog, minimize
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


def alpha_prop4(r, u, delta):
    if r <= u:
        return 1.0
    p = (1 - r) / (1 - u)                                          # X > r iff T < p
    f = lambda q: 1 / (betalaw.ppf(q, delta, 1 - delta) * (u - 1) + 1)
    top = betalaw.cdf(p, delta, 1 - delta)
    return u ** delta * squad(f, 0, top, limit=200)[0]


def part2(trials):
    worst, mass = 9.9, 0.0
    for delta, u in ((0.3, 0.2), (0.5, 0.5), (0.7, 0.05)):
        m = 4000
        x = (np.arange(m) + 0.5) / m
        nodes = np.linspace(0, 1, 400)
        a = np.interp(x, nodes, [alpha_prop4(r, u, delta) for r in nodes])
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
    print(f"   smallest quotient of the two sides of (4.1): {worst:.5f} (>= 1 up to the grid error); |int alpha - u^delta| <= {mass:.1e}")


def make_set(u, d1, M, J=None):
    """B of 5.1 as a list of intervals (from right to left)"""
    q = 1 - 1 / M
    J = J or int(math.log(1e-13) / math.log(q))
    r = u + (1 - u) * q ** np.arange(J + 2)
    be = np.array([1 - alpha_prop4(x, u, d1) for x in r[1:]])
    le = r[:-1] - r[1:]
    be = np.clip(be, 0, 1)
    return [(r[j] - be[j] * le[j], r[j]) for j in range(J + 1)], 1 - float(np.dot(be, le))


def part3():
    for u, delta, d1, M in ((0.2, 0.5, 0.42, 60), (0.05, 0.5, 0.42, 60), (0.5, 0.3, 0.24, 80), (0.5, 0.7, 0.6, 40)):
        Bs, size = make_set(u, d1, M)
        L, R = np.array([b[0] for b in Bs]), np.array([b[1] for b in Bs])

        def quot(ls, lz, sign=1):
            z = u + (1 - u) / (1 + math.exp(-lz)); s = sign * math.exp(ls) / (z - u)
            lo, hi = np.minimum(L, z), np.minimum(R, z)
            if s > 0:
                e = lambda v: np.exp(s * (v - z))
                tot = -math.expm1(-s * z); D = math.exp(s * (u - z)) * -math.expm1(-s * u)
                b = float(np.sum(e(hi) * -np.expm1(-s * (hi - lo))))
            else:
                k = -s
                tot = -math.expm1(-k * z); D = -math.expm1(-k * u)
                b = float(np.sum(np.exp(-k * lo) * -np.expm1(-k * (hi - lo))))
            return math.log((tot - b) / tot) - delta * math.log(D / tot)

        best = (9.9, None)
        for sign in (1, -1):
            for ls in np.linspace(-6, 6.5, 26):
                for lz in np.linspace(-14, 14, 57):
                    v = quot(ls, lz, sign)
                    if v < best[0]:
                        best = (v, (ls, lz, sign))
            for _ in range(60):
                x0 = [rng.uniform(-4, 6), rng.uniform(-12, 12)]
                res = minimize(lambda p: quot(min(p[0], 6.5), max(min(p[1], 30), -25), sign), x0, method="Nelder-Mead",
                               options=dict(maxiter=400, xatol=1e-6, fatol=1e-12))
                if res.fun < best[0]:
                    best = (res.fun, (*res.x, sign))
        print(f"   u={u}, delta={delta}, delta'={d1}, M={M}: |A| = {size:.4f} (u^delta = {u ** delta:.4f}, (1.3): {delta * u + 1 - delta:.4f});"
              f" min log(nu(A)/nu(D)^delta) = {best[0]:.2e} at (log L, logit, sign) = {tuple(round(float(v), 2) for v in best[1])}")


def sup61(x, B, lo, hi, delta, slopes, ends):
    """max over truncated exponentials on [y,z] in (lo,hi) of nu(B cap [y,x)) + nu([x,z])^delta, both orientations"""
    best = 0.0
    for flip in (1, -1):
        if flip == 1:
            xx, BB, l, h = x, B, lo, hi
        else:
            xx, BB, l, h = -x, [(-b, -a) for a, b in B], -hi, -lo
        ys = l + (xx - l) * ends; zs = h - (h - xx) * ends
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
                F = lambda v: np.where(np.abs(slopes) < 1e-9, v - y, np.expm1(s * (v - y)) / np.where(s == 0, 1, s))
                tot = F(z)
                b = sum(F(q) - F(p) for p, q in zip(sa, sb))
                best = max(best, float(np.max(b / tot + ((tot - F(xx)) / tot) ** delta)))
    return best


def in_core(x, B, lo, hi, delta):
    pts = sorted([lo, hi] + [a for a, b in B] + [b for a, b in B])
    m = lambda c, d: sum(max(0, min(b, d) - max(a, c)) for a, b in B)
    return all(m(p, x) <= delta * (x - p) + 1e-12 for p in pts if p < x) and all(m(x, p) <= delta * (p - x) + 1e-12 for p in pts if p > x)


def part4(sets):
    slopes = np.concatenate([[0.0], np.geomspace(0.05, 60, 26), -np.geomspace(0.05, 60, 26)])
    ends = np.concatenate([[0.0], np.linspace(0.02, 0.98, 15)])
    worst, viol, gain = 9.9, 0, 0.0
    for _ in range(sets):
        delta = rng.uniform(0.2, 0.8)
        k = rng.integers(1, 5)
        c = np.sort(rng.uniform(0, 1, 2 * k))
        shrink = rng.uniform(0.1, 1, k)
        B = [(c[2 * i], c[2 * i] + shrink[i] * (c[2 * i + 1] - c[2 * i])) for i in range(k)]
        g = (np.arange(200) + 0.5) / 200
        inB = np.array([any(a <= x < b for a, b in B) for x in g])
        sharp = np.array([(not ib) and sup61(x, B, 0.0, 1.0, delta, slopes, ends) <= 1 + 1e-9 for x, ib in zip(g, inB)])
        core = np.array([(not ib) and in_core(x, B, 0.0, 1.0, delta) for x, ib in zip(g, inB)])
        viol += int(np.sum(core & ~sharp))
        gain = max(gain, float(np.mean(sharp & ~core)))
        for _ in range(60):
            kk = rng.integers(1, 5)
            sl = rng.normal(0, 1, kk) * 10 ** rng.uniform(-1, 1.7, kk)
            f = np.exp(np.min(sl[:, None] * (g[None, :] - rng.uniform(0, 1, kk)[:, None]) + rng.uniform(0, 2, kk)[:, None], axis=0))
            f /= f.sum()
            S = f[sharp].sum()
            if S > 0:
                worst = min(worst, f[~inB].sum() / S ** delta)
    print(f"   {sets} random sets: smallest mu(A)/mu(A^sharp)^delta = {worst:.4f}; core points outside sharp: {viol};"
          f" largest measure of A^sharp minus A_delta: {gain:.3f}")


def part5():
    slopes = np.concatenate([[0.0], np.geomspace(0.05, 200, 40), -np.geomspace(0.05, 60, 20)])
    ends = np.concatenate([[0.0], np.geomspace(1e-4, 0.98, 24)])
    u, delta, d1, M = 0.2, 0.5, 0.42, 60
    B, size = make_set(u, d1, M)
    B = [b for b in B if b[1] - b[0] > 1e-9]
    for x in (0.05, 0.15, 0.19):
        row = []
        for R in (0.0, 0.1, 0.5, 1.0, 3.0, 10.0):
            row.append(sup61(-x, [(-b, -a) for a, b in B], -1.0, R, delta, slopes, ends))
        print(f"   x = {x}: sup of (6.1) when K = (0,1) is prolonged to (-R,1), R = 0, 0.1, 0.5, 1, 3, 10: " + " ".join(f"{v:.4f}" for v in row)
              + f";  x in A_delta: {in_core(x, B, 0.0, 1.0, delta)}")


if __name__ == "__main__":
    quick = len(sys.argv) > 1
    print("1. linear program"); part1()
    print("2. Proposition 4"); part2(200 if quick else 3000)
    print("3. the sets of 5.1"); part3()
    print("4. the operation sharp"); part4(6 if quick else 60)
    print("5. prolongation"); part5()

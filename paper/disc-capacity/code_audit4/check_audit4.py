"""Own numerical checks for paper audit 4 of disc-capacity (evidence only).

1. Moebius family of Section 4: cap{u_a<=-t} by (4.1); the quotients with eps^c rho^(1-c).
2. Many-atom family for the optional addition: positivity of the measure, lower bound for
   the capacity of E_{s0}, size of -u outside D(1,4 ell).
3. Area: the optional lower bound on random sums of Green functions (areas on a grid).
"""
import math
import numpy as np

rng = np.random.default_rng(20261222)


def rho(delta, eps):
    return delta / math.log1p(delta / eps)


def log_cap_level(a, m, t):
    """log of (4.1); 1-a^2 = 4m/(1+m)^2 is used to avoid cancellation."""
    q = 4 * m / (1 + m) ** 2
    return -t / m + math.log(q) - math.log(-math.expm1(-2 * t / m) + math.exp(-2 * t / m) * q)


def part1():
    lo, hi_b, hi_c, big = 9.0, 0.0, 0.0, 0.0
    n = 0
    while n < 200000:
        m = 10 ** (-rng.uniform(0, 8))
        delta = 10 ** (-rng.uniform(-1.5, 9))
        c = 10 ** (-rng.uniform(0, 5))
        if c >= 1:
            continue
        a = (1 - m) / (1 + m)
        le = log_cap_level(a, m, delta)
        if le < -600 or le >= 0 or delta > -le:
            continue
        n += 1
        r = rho(delta, math.exp(le))
        lq = log_cap_level(a, m, c * delta) - c * le - (1 - c) * math.log(r)
        q = math.exp(lq)
        lo = min(lo, q)
        hi_b = max(hi_b, c * q)
        if c * delta >= r:
            hi_c = max(hi_c, q)
        if delta <= m <= c:
            big = max(big, q)
    print("1. Moebius family, %d samples: smallest quotient %.3f (must be positive)," % (n, lo))
    print("   largest c*quotient %.3f (<= 6), largest quotient for c delta >= rho %.3f (<= 24)" % (hi_b, hi_c))


def atoms(ell, n):
    d = ell / n
    return d, (1 - d) * np.exp(1j * d * np.arange(1, n + 1))


def part2():
    worst = 0.0
    for n in (2, 3, 5, 10, 40, 200, 1000):
        for ell in (1.0, 0.3, 0.01):
            d, a = atoms(ell, n)
            th = np.concatenate([d * np.linspace(-3, n + 4, 40 * (n + 7) + 1), np.linspace(-math.pi, math.pi, 2001)])
            z = np.exp(1j * th)
            s = np.zeros(len(z))
            for w in a:
                s += (1 - abs(w) ** 2) / abs(z - w) ** 2
            worst = max(worst, d * s.max())
    low, out, cnt, cnt3 = 1e9, 0.0, 0, 0
    while cnt < 1500:
        eps = 10 ** (-rng.uniform(1, 14))
        delta = math.log(1 / eps) * 10 ** (-rng.uniform(0, 7))
        c = 10 ** (-rng.uniform(0, 4))
        r = rho(delta, eps)
        if 60 * r > 1 or c * delta >= r:
            continue
        m, ell = 2 * r, 60 * r
        n = math.floor(2 * m / (c * delta)) + 1
        if n > 1200:
            continue
        cnt += 1
        d, a = atoms(ell, n)
        D = abs(a[:, None] - a[None, :])
        off = ~np.eye(n, dtype=bool)
        logs0 = math.log(d / 2) - n * delta / m
        energy = -logs0 / n - np.log(D[off]).sum() / n ** 2
        low = min(low, -energy - math.log(eps))
        assert D[off].min() > 2 * math.exp(logs0)
        if cnt3 < 150 and 4 * ell < 1.9:
            cnt3 += 1
            ph = np.linspace(-math.pi, math.pi, 4001)
            z = np.concatenate([1 + x * np.exp(1j * ph) for x in 4 * ell * np.exp(np.linspace(0, math.log(2 / (4 * ell)), 6))])
            z = z[abs(z) < 1]
            u = np.zeros(len(z))
            for w in a:
                u += np.log(abs((z - w) / (1 - np.conj(w) * z)))
            out = max(out, (-u * m / n).max() / (c * delta))
    print("2. many atoms: d*max(sum of Poisson kernels) %.3f (<= 30);" % worst)
    print("   smallest log(bound for cap E_{s0} / eps) %.3f (>= 0), %d samples;" % (low, cnt))
    print("   largest -u/(c delta) outside D(1,4 ell) %.3f (< 1), %d samples" % (out, cnt3))


def part3():
    N = 700
    x = (np.arange(N) + 0.5) / N * 2 - 1
    X, Y = np.meshgrid(x, x)
    Z = X + 1j * Y
    Z = Z[abs(Z) < 1]
    cell = (2 / N) ** 2
    worst = 1e9
    for _ in range(150):
        k = int(rng.integers(1, 12))
        a = np.sqrt(rng.uniform(0, 1, k)) * np.exp(2j * math.pi * rng.uniform(0, 1, k))
        a = a * (1 - 10 ** (-rng.uniform(0.5, 2.0)))
        w = rng.dirichlet(np.ones(k))
        th = np.exp(1j * np.linspace(-math.pi, math.pi, 6000))
        s = sum(wi * (1 - abs(ai) ** 2) / abs(th - ai) ** 2 for wi, ai in zip(w, a))
        m = 1 / s.max()
        u = m * sum(wi * np.log(abs((Z - ai) / (1 - np.conj(ai) * Z)) + 1e-300) for wi, ai in zip(w, a))
        for delta in np.quantile(-u, [0.6, 0.9, 0.97, 0.995]):
            E = (u <= -delta).sum() * cell
            if E < 60 * cell:
                continue
            for c in (0.1, 0.3, 0.5, 0.8):
                A = (u <= -c * delta).sum() * cell
                L = max(math.log(1 / E), 0.0)
                f = E ** c * min(1.0, delta / L if L > 0 else 1.0) ** (2 * (1 - c))
                worst = min(worst, A / f)
    print("3. area: smallest quotient |A_{c delta}| / (|E|^c min{1,delta/log(1/|E|)}^(2(1-c))) = %.3f" % worst)


part1()
part2()
part3()

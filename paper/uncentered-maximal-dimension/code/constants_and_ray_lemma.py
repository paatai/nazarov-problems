"""Blind reconstruction C (N029), evidence only.

1. kappa_n and gamma_n(lambda): definition vs. the substituted form
   gamma_n(lambda) = int_0^1 lambda n v^(n-1) / (lambda + v) dv, closed forms for n = 1, 2, 3,
   and the bounds 1/2 < kappa_n <= 1/2 + 1/(2(n+1)) and gamma_n(lambda) > lambda/(1+lambda).
2. The ray lemma: for 1-Lipschitz g >= 0 on [0, inf) with g(0) = d > 0,
       int_0^inf 1[lambda s <= g(s)] g(s)^(-n) s^(n-1) ds >= int_0^1 t^(n-1) (1+lambda-t)^(-n) dt,
   tested on random piecewise-linear g (slopes in [-1, 1]), with equality for g(s) = (1+lambda)R - s.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def kappa(n):
    return mp.quad(lambda u: n * u ** (n - 1) / (1 + u), [0, 1])


def gamma_def(n, lam):
    return n * lam ** n * mp.quad(lambda t: t ** (n - 1) * (1 + lam - t) ** (-n), [0, 1])


def gamma_sub(n, lam):
    return mp.quad(lambda v: lam * n * v ** (n - 1) / (lam + v), [0, 1])


def part1():
    print("== constants ==")
    print("kappa_1 - log 2          =", mp.nstr(kappa(1) - mp.log(2), 5))
    print("kappa_2 - (2 - 2 log 2)  =", mp.nstr(kappa(2) - (2 - 2 * mp.log(2)), 5))
    print("kappa_3 - (3 log2 - 3/2) =", mp.nstr(kappa(3) - (3 * mp.log(2) - mp.mpf(3) / 2), 5))
    print("1/kappa_2 =", mp.nstr(1 / kappa(2), 10), " 1/kappa_3 =", mp.nstr(1 / kappa(3), 10))
    worst = 0
    for n in list(range(1, 31)) + [50, 100, 200, 1000]:
        k = kappa(n)
        assert k > mp.mpf(1) / 2 and k <= mp.mpf(1) / 2 + mp.mpf(1) / (2 * (n + 1)), n
        if n <= 6 or n in (10, 100, 1000):
            print(f"n={n:5d} kappa_n={mp.nstr(k, 12)} 1/kappa_n={mp.nstr(1 / k, 12)} "
                  f"1/2+1/(2(n+1))={mp.nstr(mp.mpf(1) / 2 + mp.mpf(1) / (2 * (n + 1)), 8)}")
        for lam in [mp.mpf('0.001'), mp.mpf('0.01'), mp.mpf('0.1'), mp.mpf('0.37'), mp.mpf('0.8'), mp.mpf(1)]:
            if n > 60:
                continue
            gd, gs = gamma_def(n, lam), gamma_sub(n, lam)
            worst = max(worst, abs(gd - gs))
            assert gs > lam / (1 + lam), (n, lam)
            if lam == 1:
                assert abs(gs - k) < mp.mpf(10) ** -20
    print("max |gamma_def - gamma_sub| over grid =", mp.nstr(worst, 5))
    print("gamma_n(lambda) > lambda/(1+lambda) and gamma_n(1) = kappa_n: OK on the grid")


_GX, _GW = np.polynomial.legendre.leggauss(40)


def ray_integral_pl(xs, vals, lam, n):
    """Exact-support integral of 1[lam s <= g] g^-n s^(n-1) for piecewise-linear g through (xs, vals).
    On each linear piece the set {lam s <= g} is an interval found exactly; the smooth integrand is then
    integrated with composite Gauss-Legendre (4 panels x 40 nodes)."""
    total = 0.0
    for x0, x1, v0, v1 in zip(xs[:-1], xs[1:], vals[:-1], vals[1:]):
        if x1 <= x0:
            continue
        beta = (v1 - v0) / (x1 - x0)
        # h(s) = g(s) - lam s = (v0 - beta x0) + (beta - lam) s, linear
        a0, a1 = v0 - beta * x0, beta - lam
        lo, hi = x0, x1
        if abs(a1) < 1e-300:
            if a0 < 0:
                continue
        else:
            root = -a0 / a1
            if a1 > 0:
                lo = max(lo, root)
            else:
                hi = min(hi, root)
        if hi <= lo:
            continue
        edges = np.linspace(lo, hi, 5)
        for p, q in zip(edges[:-1], edges[1:]):
            s = 0.5 * (q - p) * _GX + 0.5 * (q + p)
            g = v0 + beta * (s - x0)
            total += 0.5 * (q - p) * np.sum(_GW * s ** (n - 1) / g ** n)
    return total


def random_lipschitz(rng, d, smax, kinks):
    """Random piecewise-linear g with g(0) = d, slopes in [-1, 1], stopped exactly where it hits 0,
    and continued with slope -1 after smax until it hits 0 (so g has compact support)."""
    xs = np.sort(rng.uniform(0, smax, kinks))
    xs = np.concatenate([[0.0], xs, [smax]])
    mode = rng.integers(3)
    if mode == 0:
        slopes = rng.uniform(-1, 1, len(xs) - 1)
    elif mode == 1:
        slopes = rng.choice([-1.0, 1.0], len(xs) - 1)
    else:
        slopes = np.clip(rng.normal(-0.6, 0.6, len(xs) - 1), -1, 1)
    X, Vv = [0.0], [d]
    for k in range(len(xs) - 1):
        dx = xs[k + 1] - xs[k]
        v_end = Vv[-1] + slopes[k] * dx
        if v_end <= 0:
            X.append(xs[k] + Vv[-1] / (-slopes[k]))
            Vv.append(0.0)
            return np.array(X), np.array(Vv)
        X.append(xs[k + 1])
        Vv.append(v_end)
    X.append(X[-1] + Vv[-1])
    Vv.append(0.0)
    return np.array(X), np.array(Vv)


def part2(seed=1):
    print("== ray lemma (random 1-Lipschitz g, g(0) = 1) ==")
    rng = np.random.default_rng(seed)
    for n in [1, 2, 3, 5, 10]:
        for lam in [0.05, 0.3, 1.0]:
            bound = float(mp.quad(lambda t: t ** (n - 1) * (1 + lam - t) ** (-n), [0, 1]))
            worst_ratio = np.inf
            for _ in range(400):
                smax = rng.uniform(0.5, 6.0)
                xs, vals = random_lipschitz(rng, 1.0, smax, rng.integers(1, 12))
                J = ray_integral_pl(xs, vals, lam, n)
                worst_ratio = min(worst_ratio, J / bound)
            # extremal profile g(s) = (1+lam) R - s on [0, R], R = 1/(1+lam), then g(s) < lam s
            R = 1.0 / (1 + lam)
            Jext = ray_integral_pl(np.array([0.0, (1 + lam) * R]), np.array([(1 + lam) * R, 0.0]), lam, n)
            print(f"n={n:2d} lam={lam:4.2f} bound={bound:.6e} min J/bound over 400 random g = {worst_ratio:.9f};"
                  f" extremal J/bound = {Jext / bound:.12f}")


if __name__ == "__main__":
    part1()
    part2()

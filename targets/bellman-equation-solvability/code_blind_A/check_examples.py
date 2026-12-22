# Curated by Paata Ivanisvili
"""Numerical sanity checks (evidence only, never proof) for blind_reconstruction_A.md.

Run:  nice -n 10 python3 check_examples.py        (one core, about one minute)
"""
import math
import random

import mpmath as mp
import numpy as np

random.seed(1)
rng = np.random.default_rng(1)
L2 = math.log(2)


def hess(fun, x, y, h=mp.mpf("1e-12")):
    f = fun
    fxx = (f(x + h, y) - 2 * f(x, y) + f(x - h, y)) / h**2
    fyy = (f(x, y + h) - 2 * f(x, y) + f(x, y - h)) / h**2
    fxy = (f(x + h, y + h) - f(x + h, y - h) - f(x - h, y + h) + f(x - h, y - h)) / (4 * h**2)
    tr, det = fxx + fyy, fxx * fyy - fxy**2
    disc = mp.sqrt(max(tr**2 - 4 * det, 0))
    return (tr + disc) / 2, (tr - disc) / 2  # lambda_max, lambda_min


def example_i():
    mp.mp.dps = 50
    eps = mp.mpf("0.99")
    b = lambda x1, x2: (1 - mp.sqrt(eps**2 - x2 + x1**2)) / (1 - eps) * mp.exp(x1 + mp.sqrt(eps**2 - x2 + x1**2) - eps)
    worst = 0
    for _ in range(300):
        x1 = mp.mpf(random.uniform(-2, 2))
        v = eps**2 * mp.mpf(random.uniform(0.02, 0.98))
        lmax, lmin = hess(b, x1, x1**2 + v)
        assert lmin < 0
        worst = max(worst, abs(lmax / lmin))
    print("(i)  b_eps: max |lambda_max/lambda_min| of the Hessian =", mp.nstr(worst, 3))
    a = 0.695
    assert L2 <= a < float(eps) / math.sqrt(2)
    for n in (10, 100, 1000):
        # phi = a k on [2^-k-1, 2^-k), k<n; the last interval carries a(n+1) +- sqrt(2) a
        m1 = sum(2.0 ** (-k - 1) * a * k for k in range(n)) + 2.0**-n * a * (n + 1)
        m2 = sum(2.0 ** (-k - 1) * (a * k) ** 2 for k in range(n)) + 2.0**-n * (a * a * (n + 1) ** 2 + 2 * a * a)
        val = sum(math.exp(a * k - (k + 1) * L2) for k in range(n))
        print(f"     n={n:5d}: mean-a={m1-a:+.1e}, second moment-3a^2={m2-3*a*a:+.1e}, <e^phi> >= {val:.3e} (>= n/2)")


def V0(x1, x2):
    return -np.maximum(4.0, x1**2) - x2**2


def comb_masks(x1, x2):
    O = (np.abs(x1) >= 2) & (np.abs(x1) <= 3) & (x2 >= 0) & (x2 <= 1)
    M = (np.abs(x1) <= 0.5) & (x2 >= 0) & (x2 < 1)
    T = (np.abs(x1) <= 3) & (x2 >= 1) & (x2 <= 2)
    return O, M, T


def V_comb(x1, x2):
    O, M, T = comb_masks(x1, x2)
    w = 1 - x2
    with np.errstate(divide="ignore", invalid="ignore"):
        vm = -4 - x2**2 - w**2 * np.abs(x1) / (1 - np.abs(x1))
    return np.where(M, vm, V0(x1, x2)), O | M | T


def example_ii():
    n = 4_000_000
    x1 = rng.uniform(-3, 3, n)
    x2 = rng.uniform(0, 2, n)
    half = n // 2
    x1[:half] = rng.uniform(-0.5, 0.5, half)  # half of the centres in the middle tooth
    x2[:half] = rng.uniform(0, 1, half)
    a1 = rng.uniform(-3.5, 3.5, n)
    a2 = rng.uniform(-1, 1, n) * rng.choice([1, 0.1, 0.01, 0], n)
    a1 *= rng.choice([1, 1, 0.2, 0.05], n)
    v, i0 = V_comb(x1, x2)
    vp, ip = V_comb(x1 + a1, x2 + a2)
    vm, im = V_comb(x1 - a1, x2 - a2)
    ok = i0 & ip & im
    gap = v - 0.5 * (vp + vm)
    M = comb_masks(x1, x2)[1]
    print(f"(ii) majorant on the comb: {ok.sum()} admissible chords ({(ok & M).sum()} centred in M), min gap = {gap[ok].min():.2e}")

    # value iteration on a grid: a lower bound of B (grid chords only)
    h = 0.125
    xs = np.arange(-24, 25)
    ys = np.arange(0, 17)
    X, Y = np.meshgrid(xs * h, ys * h, indexing="ij")
    O, Mm, T = comb_masks(X, Y)
    inD = O | Mm | T
    g = np.where(O, -(X**2 + Y**2), -20.0)
    B = np.where(inD, g, -np.inf)
    nx, ny = B.shape
    for _ in range(60):
        old = B.copy()
        for i in range(0, 25):
            for j in range(-16, 17):
                if (i, j) == (0, 0) or (i == 0 and j < 0):
                    continue
                P = np.full((nx, ny), -np.inf)
                Q = np.full((nx, ny), -np.inf)
                js, je = max(0, -j), min(ny, ny - j)
                P[: nx - i, js:je] = B[i:, js + j : je + j]
                js, je = max(0, j), min(ny, ny + j)
                Q[i:, js:je] = B[: nx - i, js - j : je - j]
                B = np.where(inD, np.maximum(B, 0.5 * (P + Q)), B)
        if np.max(np.abs(B[inD] - old[inD])) < 1e-12:
            break
    bound = -4 - Y**2 - (1 - Y) ** 2 * np.abs(X)
    with np.errstate(divide="ignore", invalid="ignore"):
        better = -4 - Y**2 - (1 - Y) ** 2 * np.abs(X) / (1 - np.abs(X))
    print(f"     grid h={h}: max(B_grid-bound) on M = {np.max((B-bound)[Mm]):.2e}, max(B_grid-better bound) = {np.max(B[Mm]-better[Mm]):.2e}")
    mid = np.argmin(np.abs(xs))
    print("     B_grid(0,x2)+4+x2^2 for x2<1:", np.max(np.abs(B[mid, :8] + 4 + Y[mid, :8] ** 2)))
    print("     B_grid at x2=1/2, x1=0,1/8,..,1/2:", np.round(B[mid : mid + 5, 4], 4), " bound:", np.round(bound[mid : mid + 5, 4], 4))
    print("     range of B_grid:", B[inD].min(), B[inD].max())


def example_d():
    mp.mp.dps = 50
    worst_gap = 10
    for C in [mp.mpf(x) for x in ("1.0001", "1.01", "1.1", "1.5", "2", "5", "20", "1000", "1e6")]:
        a = mp.findroot(lambda s: mp.log((1 - s)) + s + mp.log(C), (mp.mpf("1e-30"), 1 - mp.mpf("1e-30")), solver="bisect", tol=mp.mpf("1e-40"))
        lam = 1 + mp.sqrt(1 - 1 / C)
        lo, hi = mp.log(2) / mp.log(lam), 1 / a
        assert 1 < lo < hi
        p = (lo + hi) / 2
        A = mp.exp(-p * a) / (1 - p * a)

        def sig(x1, x2):
            r = x1 * mp.exp(-x2) / C
            return -1 - mp.lambertw(-r / mp.e, 0) if r < 1 else mp.mpf(0)

        def V(x1, x2):
            s = sig(x1, x2)
            s = mp.re(s)
            return A * mp.exp(p * (x2 - s)) * (1 + p * s)

        # sigma in [-a,0): (1+s)e^{-s}=r  <=>  -(1+s)e^{-(1+s)} = -r/e, so 1+s=-W_0(-r/e), s=-1-W_0
        worst = 0
        K = (1 - a) ** p / (1 - p * a)
        for _ in range(40):
            x2 = mp.mpf(random.uniform(-1, 1))
            ratio = 1 + (C - 1) * mp.mpf(random.uniform(0.02, 0.98))
            x1 = ratio * mp.exp(x2)
            s = mp.re(sig(x1, x2))
            assert -a < s < 0 and abs(C * (1 + s) * mp.exp(-s) - ratio) < mp.mpf("1e-30") * C
            lmax, lmin = hess(V, x1, x2)
            assert lmin < 0
            worst = max(worst, abs(lmax / lmin))
            q = V(x1, x2) / x1**p
            assert 1 <= q <= K
        mu = (mp.mpf(2) ** (1 / p) + lam) / 2
        assert mu**p >= 2 and 1 < 1 / (mu * (2 - mu)) < C
        worst_gap = min(worst_gap, hi - lo)
        print(f"(d)  C={mp.nstr(C,6):>9}: ln2/ln lam={mp.nstr(lo,7)} < 1/a={mp.nstr(hi,7)}; |lmax/lmin|<={mp.nstr(worst,2)}; mu={mp.nstr(mu,6)} gives B=+inf at p={mp.nstr(p,6)}")
    c = [(k - 1) - (2**k - 2) * L2**k for k in range(2, 12)]
    print("     c_2..c_11:", [round(t, 5) for t in c])


def two_weights():
    n = 2_000_000
    u = np.exp(rng.uniform(-3, 3, n))
    v = rng.uniform(0, 1, n) / u
    p = u * rng.uniform(-1, 1, n)
    q = v * rng.uniform(-1, 1, n) * rng.choice([1.0, 1.0, 10.0], n)
    ok = (v + q >= 0) & (v - q >= 0) & ((u + p) * (v + q) <= 1) & ((u - p) * (v - q) <= 1)
    f = lambda a, b: 16 * np.sqrt(np.maximum(a * b, 0)) - 4 * a * b
    gap = f(u, v) - 0.5 * (f(u + p, v + q) + f(u - p, v - q)) - 4 * np.abs(p * q)
    print(f"(b)  discrete inequality for 16 sqrt(uv)-4uv: {ok.sum()} chords in D, min gap = {gap[ok].min():.2e}")


def comparison_cww():
    # sign of u - (1/2)(u(x+a,t-a^2)+u(x-a,t-a^2)) for u=Phi(x/sqrt t), t=1
    mp.mp.dps = 40
    Phi = lambda s: mp.quad(lambda y: mp.exp(-y * y / 2), [s, s + 5, mp.inf])
    out = []
    for xi in ("0.3", "1.0", "1.2", "1.5", "1.7", "1.76", "2.0", "3.0"):
        x = mp.mpf(xi)
        a = mp.mpf("0.02")
        r = mp.sqrt(1 - a * a)
        d = Phi(x) - (Phi((x + a) / r) + Phi((x - a) / r)) / 2
        pred = a**4 / 12 * (x**3 - 3 * x) * mp.exp(-x * x / 2)
        out.append((xi, mp.nstr(d, 4), mp.nstr(pred, 4)))
    print("4    xi, Phi-average, predicted (a^4/12)(xi^3-3xi)exp(-xi^2/2):")
    for o in out:
        print("    ", *o)


if __name__ == "__main__":
    example_i()
    example_ii()
    example_d()
    two_weights()
    comparison_cww()

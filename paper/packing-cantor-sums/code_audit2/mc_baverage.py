"""Audit 2: (1) Monte Carlo check of P(|A+B| <= r) via the difference representation A = x - x', B = y - y'
with x, x' ~ mu_a and y, y' ~ mu_b drawn from random binary digits (a method independent of the enumeration);
(2) the b-average of r^{-s(b)} C_{nu_b}(r) for a = 0.1, I = [0.1, 0.2], m = 7 on a deterministic midpoint grid."""
import math
import sys
import numpy as np
from enum2 import bracket, E_bracket


def d(x):
    return math.log(2) / math.log(1 / x)


def sample_cantor(rng, a, n, digits=40):
    x = np.zeros(n)
    w = 1.0 - a
    for _ in range(digits):
        x += w * rng.integers(0, 2, size=n)
        w *= a
    return x


def mc(a, b, radii, N=20_000_000, chunk=2_000_000, seed=12345):
    rng = np.random.default_rng(seed)
    cnt = np.zeros(len(radii))
    for _ in range(N // chunk):
        z = np.abs(sample_cantor(rng, a, chunk) - sample_cantor(rng, a, chunk)
                   + sample_cantor(rng, b, chunk) - sample_cantor(rng, b, chunk))
        for i, r in enumerate(radii):
            cnt[i] += np.count_nonzero(z <= r)
    return cnt / N


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("mc", "all"):
        for (a, b, radii) in [(0.1, 0.13, [1e-1, 1e-2, 1e-3]), (1 / 9, 1 / 3, [3.0 ** -2, 3.0 ** -4, 3.0 ** -6]),
                              (0.15, 0.27, [0.15, 0.15 ** 2, 0.15 ** 3])]:
            s = d(a) + d(b)
            p = mc(a, b, radii)
            N = 20_000_000
            for r, pr in zip(radii, p):
                lo, hi, _, _ = E_bracket(a, b, r)
                se = math.sqrt(pr * (1 - pr) / N) / r ** s
                print(f"MC ({a:.4g},{b:.4g}) r={r:.3e}: E_MC={pr / r ** s:.4f} +- {se:.4f}   enumeration [{lo:.4f},{hi:.4f}]", flush=True)
    if what in ("bavg", "all"):
        a, b1, b2, m = 0.1, 0.1, 0.2, 7
        G = int(sys.argv[2]) if len(sys.argv) > 2 else 200
        bs = b1 + (b2 - b1) * (np.arange(G) + 0.5) / G
        for n in (2, 4, 6, 8, 10):
            r = 10.0 ** -n
            los, his = [], []
            for b in bs:
                s = d(a) + d(b)
                lo, hi, _, _ = bracket(0.0, [(1.0, a), (b ** m, b)], r)
                los.append(lo / r ** s)
                his.append(hi / r ** s)
            los, his = np.array(los), np.array(his)
            i = int(np.argmax(his))
            print(f"b-average, grid of {G} midpoints, r=1e-{n}: mean in [{los.mean():.3f},{his.mean():.3f}],"
                  f" |I|*mean <= {(b2 - b1) * his.mean():.3f}, max {his[i]:.2f} at b={bs[i]:.5f}", flush=True)

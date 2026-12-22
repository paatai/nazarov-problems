# Curated by Paata Ivanisvili
"""Sanity checks for the windowed sign test (constructor_A.md, Theorem 1 and its corollaries). Floating point, evidence only.

(1) identity  int_I h(t) e(mu t) dt = (i/(pi mu)) (1 - sinc(mu)),  h(t) = sign(t)(1 - 2|t|);
    and the shifted version with half-width r about tau: (i/(pi mu)) (1 - sinc(2 r mu)).
(2) kappa = 1 - max_{x >= 1} sinc(x).
(3) Littlewood sums on bounded-gap 1-separated sets: int_I |sum e(lambda_j t)| dt versus kappa H_{N-1}/(pi G)
    and versus (1/pi) sum_{j>=2} (1 - sinc(lambda_j - lambda_1))/(lambda_j - lambda_1).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss


def quad_I(fun, n_panels, deg=24, a=-0.5, b=0.5):
    x, w = leggauss(deg)
    edges = np.linspace(a, b, n_panels + 1)
    mid = (edges[:-1] + edges[1:]) / 2; half = (edges[1:] - edges[:-1]) / 2
    t = (mid[:, None] + half[:, None] * x[None, :]).ravel()
    ww = (half[:, None] * w[None, :]).ravel()
    return np.sum(ww * fun(t))


def sinc(x):
    return np.sinc(x)


def main():
    rng = np.random.default_rng(1)
    # (1)
    err = 0.0
    for mu in [0.3, 0.7, 1.0, 1.43, 2.46, 3.5, 10.2, 57.3]:
        val = quad_I(lambda t: np.sign(t) * (1 - 2 * np.abs(t)) * np.exp(2j * np.pi * mu * t), 400)
        err = max(err, abs(val - 1j / (np.pi * mu) * (1 - sinc(mu))))
    for tau, r in [(0.2, 0.3), (-0.35, 0.15), (0.45, 0.05)]:
        for mu in [1.0, 2.7, 13.3]:
            val = quad_I(lambda t: np.sign(t - tau) * np.maximum(1 - np.abs(t - tau) / r, 0)
                         * np.exp(2j * np.pi * mu * (t - tau)), 2000)
            err = max(err, abs(val - 1j / (np.pi * mu) * (1 - sinc(2 * r * mu))))
    print(f"(1) max identity error: {err:.2e}")
    # (2)
    x = np.linspace(1, 60, 2_000_001)
    print(f"(2) max sinc on [1,60] = {sinc(x).max():.6f} at x = {x[np.argmax(sinc(x))]:.5f};  kappa = {1 - sinc(x).max():.6f}")
    # (3)
    kappa = 1 - sinc(x).max()
    def lnorm(lam):
        span = lam[-1] - lam[0]
        def g(t):
            s = np.zeros_like(t, dtype=complex)
            for l in lam:
                s += np.exp(2j * np.pi * (l - lam[0]) * t)
            return np.abs(s)
        return quad_I(g, int(3 * span) + 50, deg=12)
    tests = {}
    N = 400
    tests['integers'] = np.arange(N, dtype=float)
    tests['dilation 1.9'] = 1.9 * np.arange(N)
    tests['random gaps [1,2]'] = np.cumsum(np.concatenate([[0.0], rng.uniform(1, 2, N - 1)]))
    tests['gaps {1,2} iid'] = np.cumsum(np.concatenate([[0.0], rng.choice([1.0, 2.0], N - 1)]))
    lam, r = [0.0], 1
    while len(lam) < N:   # dyadic runs with junction gaps 3/2 (cosets Z and Z+1/2 alternate)
        lam.append(lam[-1] + (1.5 if (len(lam) & (len(lam) - 1)) == 0 else 1.0))
    tests['dyadic jumps 1/2'] = np.array(lam)
    # tapered: gaps from 2 down to 1 slowly (locally AP-like)
    tests['tapered 2->1'] = np.cumsum(np.concatenate([[0.0], 1 + 1.0 / (1 + np.log1p(np.arange(1, N)))]))
    for name, lam in tests.items():
        gaps = np.diff(lam); G = gaps.max()
        mu = lam[1:] - lam[0]
        test = np.sum((1 - sinc(mu)) / mu) / np.pi
        L = lnorm(lam)
        low = kappa * np.sum(1.0 / np.arange(1, N)) / (np.pi * G)
        print(f"(3) {name:20s} N={N} G={G:.2f} mingap={gaps.min():.2f}: L1={L:.4f}  test bound={test:.4f}  "
              f"kappa*H/(pi G)={low:.4f}  ok={L >= test - 1e-6 and test >= low - 1e-9}")


if __name__ == '__main__':
    main()

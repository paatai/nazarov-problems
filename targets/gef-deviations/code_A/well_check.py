"""Monte Carlo sanity check (evidence only) of the two lower-bound mechanisms of constructor_A.md, Section 3.

Well (Prop. 3.4, event E1): conditionally on W = {|xi_n| <= e^{-s}, n < n0}, the average of log|hat Phi| over D(0, rho)
should be <= -s + (3/2) log 2 with probability >= 3/4; heuristically it is about -s - gamma/2.
Tilt (Prop. 3.8): if xi_n ~ N_C(0, e^{-2a}) for n < n0, the average of log|hat Phi| over D(0, rho) is about -a - gamma/2.
"""
import math

import numpy as np

rng = np.random.default_rng(20261207)
GAMMA = 0.5772156649015329
NMAX = 260


def grid(rho, h=0.25):
    xs = np.arange(-rho, rho + h / 2, h)
    X, Y = np.meshgrid(xs, xs)
    Z = (X + 1j * Y).ravel()
    return Z[np.abs(Z) < rho]


def basis(Z):
    """B[n, k] = Z_k^n / sqrt(n!) * exp(-|Z_k|^2 / 2), by a stable recursion."""
    B = np.empty((NMAX, Z.size), dtype=complex)
    B[0] = np.exp(-np.abs(Z) ** 2 / 2)
    for n in range(1, NMAX):
        B[n] = B[n - 1] * Z / math.sqrt(n)
    return B


def std_cgauss(n):
    return (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / math.sqrt(2)


def small_cgauss(n, s):
    """Standard complex Gaussian conditioned on |xi| <= e^{-s}: |xi|^2 ~ Exp(1) truncated to [0, e^{-2s}]."""
    c = 1 - math.exp(-math.exp(-2 * s))
    e = -np.log1p(-c * rng.random(n))
    return np.sqrt(e) * np.exp(2j * math.pi * rng.random(n))


def run(rho, s, a, trials=400):
    n0 = math.ceil(rho ** 2 + 3 * rho * math.sqrt(s))
    Z = grid(rho)
    B = basis(Z)
    well, tilt, plain = [], [], []
    for _ in range(trials):
        tail = std_cgauss(NMAX - n0)
        xi = np.concatenate([small_cgauss(n0, s), tail])
        well.append(np.mean(np.log(np.abs(xi @ B))))
        xi = np.concatenate([math.exp(-a) * std_cgauss(n0), tail])
        tilt.append(np.mean(np.log(np.abs(xi @ B))))
        xi = std_cgauss(NMAX)
        plain.append(np.mean(np.log(np.abs(xi @ B))))
    well, tilt, plain = map(np.array, (well, tilt, plain))
    thr = -s + 1.5 * math.log(2)
    print(f"rho={rho} s={s} n0={n0} a={a} grid points={Z.size}")
    print(f"  well : mean {well.mean():+.4f} (heuristic {-s - GAMMA / 2:+.4f}), sd {well.std():.4f}, "
          f"P(avg <= -s+1.5log2={thr:+.3f}) = {np.mean(well <= thr):.3f} (claimed >= 0.75)")
    print(f"  tilt : mean {tilt.mean():+.4f} (heuristic {-a - GAMMA / 2:+.4f}), sd {tilt.std():.4f}")
    print(f"  plain: mean {plain.mean():+.4f} (exact {-GAMMA / 2:+.4f}), sd {plain.std():.4f}")


if __name__ == "__main__":
    for rho, s, a in [(3.0, 1.0, 0.1), (4.0, 1.5, 0.1), (5.0, 2.0, 0.05)]:
        run(rho, s, a)

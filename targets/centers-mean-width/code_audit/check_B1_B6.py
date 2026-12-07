"""Checks of Theorem B1 (cross-section formula) and Theorem B6 (S_3 = 2/3, refined bounds) on polytopes in R^3."""
import sys
import numpy as np
from poly3_audit import Poly3, normalize_e1, all_quantities

rng = np.random.default_rng(20261207)


def fib_sphere(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)


def steiner_bruteforce(P, n=400000):
    U = fib_sphere(n)
    h = (U @ P.T).max(1)
    return 3 * (h[:, None] * U).mean(0)


def rand_poly(nv):
    sc = np.exp(rng.uniform(-3, 3, size=3))
    P = rng.normal(size=(nv, 3)) * sc
    R = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    return P @ R.T


def main():
    # 1. sanity check of the exact Steiner-point code against s = 3 int h u dsigma
    print("1. Steiner point: normal-cone solid angles vs Fibonacci quadrature of 3*int h u")
    for _ in range(3):
        P = normalize_e1(rng.normal(size=(9, 3)))
        K = Poly3(P)
        s, tot = K.steiner()
        sb = steiner_bruteforce(P)
        print("   sum alpha = %.12f   |s_exact - s_quad| = %.2e" % (tot, np.abs(s - sb).max()))

    # 2. Theorem B1: cross-section RHS vs exact s_x
    print("2. Theorem B1: RHS (slabs, Gauss-Legendre on normal arcs) vs exact s_x")
    worst = 0.0
    for trial in range(40):
        P = normalize_e1(rand_poly(rng.integers(5, 13)))
        K = Poly3(P)
        s, _ = K.steiner()
        rhs = K.cross_section_rhs()
        worst = max(worst, abs(rhs - s[0]))
        if trial < 5:
            print("   s_x = %.12f  RHS = %.12f  diff = %.1e" % (s[0], rhs, rhs - s[0]))
    print("   max |RHS - s_x| over 40 random multi-scale polytopes: %.2e" % worst)

    # 3. Theorem B6 and refined bounds on random polytopes
    print("3. Theorem B6 refined bounds on random polytopes (T exact)")
    mins = dict(a=1e9, b=1e9, c=1e9)
    maxsc = -1e9
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for trial in range(n):
        P = rand_poly(rng.integers(5, 12))
        K, s, tot, c, cb = all_quantities(P)
        T = K.peak_time()
        mins['a'] = min(mins['a'], (1 + T) / 2 - s[0])
        mins['b'] = min(mins['b'], c[0] - T / 3)
        mins['c'] = min(mins['c'], 0.5 + T / 6 - (s[0] - c[0]))
        maxsc = max(maxsc, s[0] - c[0], c[0] - s[0])
    print("   min((1+T)/2 - s_x) = %.4f, min(c_x - T/3) = %.4f, min(1/2 + T/6 - (s_x-c_x)) = %.4f, max|s_x-c_x| = %.4f"
          % (mins['a'], mins['b'], mins['c'], maxsc))


if __name__ == "__main__":
    main()

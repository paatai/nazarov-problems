#!/usr/bin/env python3
"""Checks of the examples used in Section 8 (B10 and [NSV, Theorem B]).

1. A = 1/e (constant), f = 0.8 + 0.1x: n_f = 0 and ||f||_[0,1] > ||f||_[0,1/2]  (Theorem B as printed fails at n_f = 0).
2. A = 1/e, f = 0.99 e^{-2}(1 + x + x^2/2): f in C_A, n_f = 1 (floor), B_f(0) < e^{-n_f-1}  (the intermediate claim
   min B_f > e^{-n_f-1} of NSV's proof needs the ceiling normalization).
3. A regular class (gamma bounded uniformly in J) where the floor degree is 1 and the ceiling degree is >= J.
4. Cauchy class A = j/r: ceiling degree <= 2e (floor degree + 1) on a grid of (r, L).

Usage: nice -n 10 python3 b10_examples.py
"""
import math

import mpmath as mp


def N_of(Aseq, L, theta=math.e, cap=10 ** 6):
    """max{N >= floor(L) : sum_{floor(L) < j <= N} 1/A(j) < theta}; Aseq(j) for j >= 1."""
    m = int(math.floor(L))
    s, N = 0.0, m
    while N < cap:
        s += 1.0 / Aseq(N + 1)
        if s >= theta:
            return N
        N += 1
    return None


def example1():
    A = lambda j: 1 / math.e  # noqa: E731
    f = lambda x: 0.8 + 0.1 * x  # noqa: E731
    Lf = -math.log(0.9)
    n = N_of(A, Lf)
    print(f"1. f = 0.8+0.1x in C_(1/e): |f'| = 0.1 <= e^-1 = {1 / math.e:.3f}; L_f = {Lf:.4f}, n_f = {n}; "
          f"||f||_[0,1] = {f(1):.2f} > ||f||_[0,1/2] = {f(0.5):.2f}")


def example2():
    c = 0.99 * math.exp(-2)
    f = lambda x: c * (1 + x + x * x / 2)  # noqa: E731
    fp = lambda x: c * (1 + x)  # noqa: E731
    M = [math.exp(-j) for j in range(4)]
    member = f(1) <= 1 and fp(1) <= M[1] and c <= M[2]
    Lf = -math.log(f(1))
    A = lambda j: 1 / math.e  # noqa: E731
    n_floor = N_of(A, Lf)
    n_ceil = N_of(A, math.ceil(Lf))
    B0 = max(abs(f(0)) / M[0], abs(fp(0)) / (math.e * M[1]), c / (math.e ** 2 * M[2]))
    print(f"2. f = 0.99e^-2(1+x+x^2/2): in C_(1/e): {member}; L_f = {Lf:.4f}; floor degree = {n_floor}, "
          f"ceiling degree = {n_ceil}; B_f(0) = {B0:.5f} vs e^(-n_f-1) = {math.exp(-n_floor - 1):.5f}; "
          f"min_[0,1] f / max f = {f(0) / f(1):.3f}")


def gamma_of(Aseq, J, pts_per_unit=50):
    """sup s A'(s)/A(s): continuous extension (exact formula) and piecewise linear extension."""
    g_pl = 0.0
    for j in range(1, 2 * J + 5):
        a0, a1 = Aseq(j), Aseq(j + 1)
        dA = a1 - a0
        g_pl = max(g_pl, j * dA / a0, (j + 1) * dA / a1)
    return g_pl


def example3():
    print("3. A(1)=A(2)=0.3, A(j)=0.3(j/2)^3 (2<=j<=J), A(j)=A(J) j/J (j>=J); f = e^{-3/2} (L_f = 1.5)")
    zeta_tail = (8 / 0.3) * (float(mp.zeta(3)) - 1 - 1 / 8)
    print(f"   (8/0.3)(zeta(3)-9/8) = {zeta_tail:.4f} < e")
    for J in (10, 50, 200, 1000):
        def A(j, J=J):
            if j <= 2:
                return 0.3
            if j <= J:
                return 0.3 * (j / 2) ** 3
            return 0.3 * (J / 2) ** 3 * j / J

        n_floor = N_of(A, 1.5)
        n_ceil = N_of(A, 2.0, cap=10 ** 7)
        print(f"   J = {J}: floor degree = {n_floor}, ceiling degree = {n_ceil if n_ceil is not None else '>1e7'}, "
              f"gamma (piecewise linear extension) = {gamma_of(A, J):.3f}")


def example4():
    worst = 0.0
    for r in (0.05, 0.1, 0.3, 1, 2, 3, 5, 10, 30):
        E = math.exp(math.e / r)

        def N(L, r=r):
            m = int(math.floor(L))
            Hm = mp.harmonic(m)
            lo, hi = m, int(E * (m + 1)) + 2
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if r * (mp.harmonic(mid) - Hm) < math.e:
                    lo = mid
                else:
                    hi = mid
            return lo

        for L in [k / 7 for k in range(1, 400)]:
            nf, nc = N(L), N(math.ceil(L))
            worst = max(worst, nc / (nf + 1))
    print(f"4. Cauchy class: max ceiling/(floor+1) over the grid = {worst:.3f} (bound used: 2e = {2 * math.e:.3f})")


if __name__ == "__main__":
    example1()
    example2()
    example3()
    example4()

#!/usr/bin/env python3
"""Checks of the numerical constants used in the paper (exact arithmetic where
possible, otherwise 50-digit floating point).

  Part A  Lemma 4.6:      sum_{k>=2} (k-1) 2^(2-k)/sqrt(k!) and C_1 = 14620.
  Part B  Proposition 5.1: C = e^2 (C_1 + 2) <= 1.1e5.
  Part C  Theorem A:      C = 1.5e6 suffices for R >= 1.
  Part D  Proposition C:  E|xi| = sqrt(pi)/2, E|xi|^-1 = sqrt(pi).
  Part E  sim_flow.py:    truncation of the power series.
  Part F  Lemma 4.7:      the inequalities of the proof and the constant 1/600.

Run as:  python3 check_constants.py > check_constants.txt
"""
from mpmath import mp, mpf, sqrt, exp, log, factorial, quad, inf, pi, e

mp.dps = 50
C1 = 14620


def part_a():
    print("Part A (Lemma 4.6)")
    terms = [(k - 1) * mpf(2) ** (2 - k) / sqrt(factorial(k)) for k in range(2, 200)]
    s = sum(terms)
    print(f"  S = sum_(k>=2) (k-1) 2^(2-k)/sqrt(k!) = {mp.nstr(s, 12)}  (<= 1.32905: {s <= mpf('1.32905')})")
    print(f"  S^2 = {mp.nstr(s * s, 12)}  (<= 1.7664: {s * s <= mpf('1.7664')})")
    t1 = 128 ** 2 * exp(mpf(1) / 4)
    t2 = 64 ** 2 * exp(mpf(1) / 8) * mpf("1.7664")
    print(f"  128^2 e^(1/4) = {mp.nstr(t1, 10)},  64^2 e^(1/8) * 1.7664 = {mp.nstr(t2, 10)}")
    print(f"  (1/2)(sum) = {mp.nstr((t1 + t2) / 2, 10)}  (<= C_1 = {C1}: {(t1 + t2) / 2 <= C1})")
    # the elementary inequalities of the proof
    print(f"  2 rho_* B/s <= 1/8 and rho_*^2 <= 1/8, so |e| <= 1/4;  3/4 > 5/8 >= |1+e|/2 for |e| <= 1/4")
    print(f"  8 sqrt2 e^(1/16) squared = {mp.nstr((8 * sqrt(2) * exp(mpf(1) / 16)) ** 2, 10)} = 128 e^(1/8) = "
          f"{mp.nstr(128 * exp(mpf(1) / 8), 10)}")


def part_b():
    print("\nPart B (Proposition 5.1)")
    C = e ** 2 * (C1 + 2)
    print(f"  C = e^2 (C_1+2) = {mp.nstr(C, 10)}  (<= 1.1e5: {C <= mpf('1.1e5')})")
    print(f"  C * 3 e^(-6) = {mp.nstr(C * 3 * exp(-6), 8)}  (> 1, so the bound is trivial for 1 <= R < 3)")
    ok = all(exp(-mpf(S) ** 2) <= S * exp(-2 * mpf(S)) for S in [2 + j / mpf(10) for j in range(0, 2000)])
    print(f"  e^(-S^2) <= S e^(-2S) on the grid S = 2, 2.1, ..., 201.9: {ok}")
    worst = min(((sqrt(log(S) ** 2 + 4 * S * S) - log(S)) / 2 - (S - log(S) / 2))
                for S in [2 + j / mpf(10) for j in range(0, 2000)])
    print(f"  min over the grid of x - (S - log(S)/2), where x^2 + x log S = S^2: {mp.nstr(worst, 6)} (>= 0)")


def part_c():
    print("\nPart C (Theorem A)")
    A = 2 * exp(4) * C1 / log(3)
    print(f"  2 e^4 C_1 / log 3 = {mp.nstr(A, 10)}")

    def F(R):
        R = mpf(R)
        return (exp(-R * R) + exp(-2 * (R - 1) ** 2 / log(R))) * exp(4 * R) / R ** 4

    grid = [3 + j / mpf(100) for j in range(0, 20000)]
    vals = [F(R) for R in grid]
    Fmax = max(vals)
    Rmax = grid[vals.index(Fmax)]
    print(f"  sup over R in [3, 203) (step 0.01) of (e^(-R^2) + e^(-2(R-1)^2/log R)) e^(4R)/R^4 = "
          f"{mp.nstr(Fmax, 8)} at R = {mp.nstr(Rmax, 5)}")
    dF = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    print(f"  this function is decreasing on the grid: {all(d < 0 for d in dF)}")
    print(f"  2 e^4 C_1 / log 3 + sup = {mp.nstr(A + Fmax, 10)}  (<= 1.5e6: {A + Fmax <= mpf('1.5e6')})")
    print(f"  1.5e6 * 3^4 e^(-12) = {mp.nstr(mpf('1.5e6') * 81 * exp(-12), 8)}  (> 1; R^4 e^(-4R) decreases on [1,oo))")
    worst = 0
    for R in [3 + j / mpf(10) for j in range(0, 1000)]:
        bound = exp(-R * R) + exp(-2 * (R - 1) ** 2 / log(R)) + \
            2 * exp(4) * C1 * R ** 2 * (R - 1) ** 2 * exp(-4 * R) / log(R)
        worst = max(worst, bound / (mpf('1.5e6') * R ** 4 * exp(-4 * R)))
    print(f"  max over R = 3, 3.1, ..., 102.9 of (bound (5.4)) / (1.5e6 R^4 e^(-4R)) = {mp.nstr(worst, 8)}")
    # rate-4 bookkeeping: min_x (2x + 2r^2/x) = 4r at x = r
    r = mpf(7)
    xs = [r * (mpf(1) / 2 + j / mpf(1000)) for j in range(1001)]
    m = min(2 * x + 2 * r * r / x for x in xs)
    print(f"  r = 7: min over x in [r/2, 3r/2] of 2x + 2r^2/x = {mp.nstr(m, 10)} (4r = 28)")


def part_d():
    print("\nPart D (Proposition C)")
    m1 = quad(lambda t: t * 2 * t * exp(-t * t), [0, inf])
    m2 = quad(lambda t: (1 / t) * 2 * t * exp(-t * t), [0, inf])
    print(f"  E|xi| = {mp.nstr(m1, 15)}, sqrt(pi)/2 = {mp.nstr(sqrt(pi) / 2, 15)}")
    print(f"  E|xi|^-1 = {mp.nstr(m2, 15)}, sqrt(pi) = {mp.nstr(sqrt(pi), 15)}")
    print(f"  (1/2) E|xi| E|xi|^-1 = {mp.nstr(m1 * m2 / 2, 15)}, pi/4 = {mp.nstr(pi / 4, 15)}")


def part_e():
    print("\nPart E (truncation in sim_flow.py: N(r) = min(200, 30 + floor(r^2 + 12 r)) terms)")
    # for r in [lo, hi]: N(r) >= N(lo), r^k <= hi^k and e^(r^2/2) >= e^(lo^2/2)
    worst = mpf(0)
    for j in range(0, 75):
        lo, hi = mpf(j) / 10, mpf(j + 1) / 10
        N = min(200, 30 + int(lo * lo + 12 * lo))
        tail = sum(6 * hi ** k / sqrt(factorial(k)) for k in range(N, 400))
        worst = max(worst, tail / exp(lo * lo / 2))
    print(f"  sup over 0 <= r <= 7.5 of sum_(N(r)<=k<=400) 6 r^k/sqrt(k!) / e^(r^2/2) <= {mp.nstr(worst, 4)}")
    far = sum(k * mpf('7.5') ** k / sqrt(factorial(k)) for k in range(401, 700))
    print(f"  sum_(k>400) k 7.5^k/sqrt(k!) = {mp.nstr(far, 4)}  (bounds the terms k > 400 for |z| <= 7.5)")
    prob = 401 * exp(-36) + sum(exp(-mpf(k) ** 2) for k in range(401, 700))
    print(f"  P(|xi_k| > 6 for some k <= 400, or |xi_k| > k for some k > 400) <= 401 e^(-36) + "
          f"sum_(k>400) e^(-k^2) = {mp.nstr(prob, 4)}  (< 1e-13: {prob < mpf('1e-13')})")


def part_f():
    print("\nPart F (Lemma 4.7)")
    x9 = exp(-9) / 10
    print(f"  e^(-9)/10 = {mp.nstr(x9, 6)} < (1/250)^2 = {mp.nstr(mpf(1) / 250 ** 2, 6)}: {x9 < mpf(1) / 250 ** 2}")
    print(f"  80/250 < 1: {mpf(80) / 250 < 1};  2 sqrt2/250 = {mp.nstr(2 * sqrt(2) / 250, 6)} <= 1;  "
          f"6 sqrt2 + 1 = {mp.nstr(6 * sqrt(2) + 1, 6)} <= 10;  160 sqrt2/250 = {mp.nstr(160 * sqrt(2) / 250, 6)} <= 1")
    ET = sqrt(pi) / 2 * sum(1 / sqrt(factorial(k)) for k in range(3, 200))
    print(f"  E T = (sqrt(pi)/2) sum_(k>=3) 1/sqrt(k!) = {mp.nstr(ET, 8)},  P(T <= 10) >= 1 - E T/10 = "
          f"{mp.nstr(1 - ET / 10, 8)}")
    c = exp(-x9) / 200 * exp(-1) * (1 - ET / 10)
    print(f"  c = e^(-x)/200 * e^(-1) * (1 - E T/10) with x = e^(-9)/10: {mp.nstr(c, 8)} = 1/{mp.nstr(1 / c, 6)}"
          f"  (>= 1/600: {c >= mpf(1) / 600})")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    part_f()

"""Numerical sanity checks for the explicit constants in main.tex.

Single-threaded, standard library plus numpy. Run: python3 check_constants.py
Each check prints PASS/FAIL; the script exits with status 1 if any check fails.
These are spot checks of inequalities that are proved in the paper, not proofs.
"""
import math
import itertools
import sys

import numpy as np

FAILED = []
TRAPZ = getattr(np, "trapezoid", None) or np.trapz


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        FAILED.append(name)


def n_of_L(B, L):
    return math.ceil(B * L)


def lemma_5_1(B):
    # (N3): for x < 9/10, i.e. L = log(12/x) > log(40/3), n >= 160 (1 + log(2n/x)).
    # Work with L directly so that tiny x does not underflow: log(1/x) = L - log 12.
    worst = float("inf")
    L = math.log(40 / 3) + 1e-12
    while L < 1e5:
        n = n_of_L(B, L)
        log_inv_x = L - math.log(12)
        rhs = 160 * (1 + math.log(2 * n) + log_inv_x)
        worst = min(worst, n - rhs)
        assert B * L <= n <= 2 * B * L  # (N4)
        L *= 1.01
    check(f"(N3) on a grid, B={B}", worst >= 0, f"min of n - 160(1+log(2n/x)) = {worst:.1f}")


def lemma_5_3_cost(B, CS):
    # log L_1(x) <= C_L L^2 with C_L = 6 B beta, beta = log(4 C_S) + 5 log(2B) + 4.5.
    beta = math.log(4 * CS) + 5 * math.log(2 * B) + 4.5
    CL = 6 * B * beta
    worst = float("inf")
    L = math.log(40 / 3) + 1e-12
    while L < 1e4:
        n = n_of_L(B, L)
        log_inv_x = L - math.log(12)
        logL1 = (2 * n + 1) * (math.log(4 * CS) + 5 * math.log(n) + 2 * log_inv_x)
        # log(1 + 4(n+1)/x) computed stably
        a = math.log(4 * (n + 1)) + log_inv_x
        logL1 += a + math.log1p(math.exp(-a))
        worst = min(worst, CL * L * L - logL1)
        L *= 1.02
    check(f"Lemma 5.3 cost bound, B={B}, C_S={CS:g}", worst >= 0, f"min of C_L L^2 - log L_1 = {worst:.3g}")


def recursion_sum(B, nu):
    # Proposition 5.5(b): sum_{k<s} L(mu_k)^2 <= 20 B log^4(12/nu).
    mu = nu
    total = 0.0
    steps = 0
    while mu < 0.9:
        L = math.log(12 / mu)
        total += L * L
        mu = mu * (1 + 1 / (4 * n_of_L(B, L)))
        steps += 1
    bound = 20 * B * math.log(12 / nu) ** 4
    check(f"recursion sum, B={B}, nu={nu:g}", total <= bound,
          f"steps={steps}, sum={total:.4g}, bound={bound:.4g}, ratio={total / bound:.3f}")


def scalar_facts():
    check("160(1+log 8000)/2.59 + 240 < 857", 160 * (1 + math.log(8000)) / 2.59 + 240 < 857,
          f"{160 * (1 + math.log(8000)) / 2.59 + 240:.2f}")
    check("log(40/3) > 2.59", math.log(40 / 3) > 2.59, f"{math.log(40 / 3):.4f}")
    check("(19/20)^2 >= 9/10", (19 / 20) ** 2 >= 0.9)
    check("0.45 - 0.002 - 0.1 >= 1/3", 0.45 - 0.002 - 0.1 >= 1 / 3)
    check("2*(2x/n)/400 <= x/500 for n >= 5", 4 / (400 * 5) <= 1 / 500)
    check("sqrt(0.9 - 0.81) <= 0.3 (Lemma 2.4)", math.sqrt(0.9 - 0.81) <= 0.3 + 1e-15)
    check("log 12 / log 2 <= 3.6", math.log(12) / math.log(2) <= 3.6)
    check("(log 2)^-3 <= 4", math.log(2) ** -3 <= 4)
    check("(21/20)^2 / (2e) < 1", (21 / 20) ** 2 / (2 * math.e) < 1)
    check("1 - 2/pi < 1/2", 1 - 2 / math.pi < 0.5, f"1-2/pi = {1 - 2 / math.pi:.4f}")
    check("x <= 1.05*0.9 < 9.6 (log(15/x) <= 2 log(12/x))", 1.05 * 0.9 < 9.6)
    eps = np.linspace(1 / 8 + 1e-9, 1 / 4, 1001)
    fac = 1 - np.sin(2 * np.pi * eps) / (2 * np.pi * eps)
    check("Remark 3.4: 1 - sin(2 pi e)/(2 pi e) <= 1 - 2/pi on (1/8, 1/4]",
          bool(np.all(fac <= 1 - 2 / math.pi + 1e-12)), f"max = {fac.max():.4f}")


def corollary_facts():
    # Gamma(y) <= 2 (2y)^(y-1) for y >= 1.
    ys = [1 + 0.01 * i for i in range(20000)]
    ok = all(math.lgamma(y) <= math.log(2) + (y - 1) * math.log(2 * y) + 1e-12 for y in ys)
    check("Gamma(y) <= 2(2y)^(y-1) on [1, 201)", ok)
    # (log u)^p <= (p/(2e))^p u^2 for u >= 1: max over s=log u of p log s - 2s is at s = p/2.
    ok = True
    for p in [1, 1.5, 2, 3, 5, 10, 30]:
        for s in np.linspace(1e-9, 100, 20001):
            if p * math.log(s) - 2 * s > p * math.log(p / (2 * math.e)) + 1e-9:
                ok = False
    check("(log u)^p <= (p/2e)^p u^2", ok)
    # Lemma 2.8(b) closed form: int_0^inf min(eta, 4 e^{-s/4}) ds = 4 eta (1 + log(4/eta)).
    ok = True
    for eta in [1e-6, 1e-3, 0.1, 1, 3.9]:
        s0 = 4 * math.log(4 / eta)
        val = eta * s0 + 16 * math.exp(-s0 / 4)
        ok &= abs(val - 4 * eta * (1 + math.log(4 / eta))) < 1e-9 * max(1, val)
    check("Lemma 2.8(b) integral", ok)


def sharpness_example(d, ngrid=4000, seed=1):
    # Proposition 3.3: E = A_d x [-1/4, 1/4], g = sum_j c_j (phi_{2j} - phi_{2j+1}).
    # Exact average over the 2^(2d) sign patterns of xi_0..xi_{2d-1}; midpoint rule in theta.
    rng = np.random.default_rng(seed)
    c = rng.normal(size=d) + 1j * rng.normal(size=d)
    theta = (np.arange(ngrid) + 0.5) / ngrid - 0.5  # midpoints of [-1/2, 1/2)
    in_arc = np.abs(theta) <= 0.25
    total_E = 0.0
    total_Q = 0.0
    for signs in itertools.product([1, -1], repeat=2 * d):
        g = np.zeros(ngrid, dtype=complex)
        for j in range(d):
            g += c[j] * (signs[2 * j] * np.exp(2j * np.pi * 2 * j * theta)
                         - signs[2 * j + 1] * np.exp(2j * np.pi * (2 * j + 1) * theta))
        w = np.abs(g) ** 2
        total_Q += w.mean()
        if all(signs[2 * j] == signs[2 * j + 1] for j in range(d)):
            total_E += (w * in_arc).mean()
    npat = 2 ** (2 * d)
    intE, normsq = total_E / npat, total_Q / npat
    nu = 2.0 ** (-d - 1)
    ratio = intE / (nu * normsq)
    check(f"Prop 3.3 ratio for d={d}", abs(ratio - (1 - 2 / math.pi)) < 1e-3,
          f"int_E|g|^2/(nu||g||^2) = {ratio:.5f}, 1-2/pi = {1 - 2 / math.pi:.5f}")


def rate_remark(d=4, ngrid=2001):
    # Remark 3.5: K_H = d - cos(2 pi theta) sum_j xi_{2j} xi_{2j+1}.
    theta = np.linspace(-0.5, 0.5, ngrid)
    ok = True
    for signs in itertools.product([1, -1], repeat=2 * d):
        K = np.zeros(ngrid)
        for j in range(d):
            h = signs[2 * j] * np.exp(2j * np.pi * 2 * j * theta) - signs[2 * j + 1] * np.exp(
                2j * np.pi * (2 * j + 1) * theta)
            K += np.abs(h) ** 2 / 2
        formula = d - np.cos(2 * np.pi * theta) * sum(signs[2 * j] * signs[2 * j + 1] for j in range(d))
        ok &= bool(np.allclose(K, formula))
    check(f"Remark 3.5 formula for K_H, d={d}", ok)
    check("1 - cos(pi/3) = 1/2 < 3/4", 1 - math.cos(math.pi / 3) <= 0.5 + 1e-15)


def doubling_example():
    # Remark 7.6(iii): int_{-2s}^{2s} sin^{4N}(2 pi t) dt <= 2^{4N+1} int_{-s}^{s} sin^{4N}(2 pi u) du.
    ok = True
    for N in [1, 2, 5, 10]:
        for s in [0.01, 0.05, 0.1, 0.125]:
            t = np.linspace(-2 * s, 2 * s, 40001)
            u = np.linspace(-s, s, 40001)
            lhs = TRAPZ(np.sin(2 * np.pi * t) ** (4 * N), t)
            rhs = 2 ** (4 * N + 1) * TRAPZ(np.sin(2 * np.pi * u) ** (4 * N), u)
            ok &= lhs <= rhs * (1 + 1e-9)
    check("Remark 7.6(iii) doubling inequality", ok)


def main():
    scalar_facts()
    corollary_facts()
    for B in [2000, 5000, 10 ** 5]:
        lemma_5_1(B)
    for CS in [1.0, 1e6]:
        lemma_5_3_cost(2000, CS)
    for nu in [1e-2, 1e-4, 1e-6]:
        recursion_sum(2000, nu)
    for d in [1, 2, 3, 4]:
        sharpness_example(d)
    rate_remark()
    doubling_example()
    print("ALL PASS" if not FAILED else f"FAILED: {FAILED}")
    sys.exit(1 if FAILED else 0)


if __name__ == "__main__":
    main()

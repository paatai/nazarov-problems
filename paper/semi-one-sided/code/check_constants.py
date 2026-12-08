"""Numerical checks of the explicit constants used in main.tex.

Single-threaded, standard library only. Run:  python3 check_constants.py
Each line prints the checked inequality, the computed value(s) and PASS/FAIL.
"""

import math

E = math.e
results = []


def check(label, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {label}  {detail}")


def main():
    c43e = math.exp(4 / (3 * E))
    s96 = 2 * math.sqrt(9.6)
    check("e^{4/(3e)} < 1.634", c43e < 1.634, f"{c43e:.6f}")

    # Lemma 2.2: weight bounds for x outside a countable set.
    worst1 = worst2 = 0.0
    for i in range(1, 400001):
        x = i / 1000.0 + 1e-7
        ms = [m for m in range(int(x / 2) + 1, int(x) + 1) if x / 2 < m < x]
        worst1 = max(worst1, sum(1.0 / m for m in ms))
        worst2 = max(worst2, x * sum(1.0 / m ** 2 for m in ms))
    check("Lemma 2.2: sum_{x/2<m<x} 1/m <= 1 (grid x <= 400)", worst1 <= 1 + 1e-6, f"max {worst1:.6f}")
    check("Lemma 2.2: x sum_{x/2<m<x} 1/m^2 <= 2 (grid x <= 400)", worst2 <= 2 + 1e-6, f"max {worst2:.6f}")
    check("Lemma 2.2(c): 3/8 + 2 = 2.375 < 2.4", 3 / 8 + 2 < 2.4)

    # Proposition 4.1 (near window).
    k41 = s96 * c43e * 2 ** (1 / 6) * (5 / 3) ** (1 / 12)
    check("Prop 4.1: 2 sqrt(9.6) e^{4/(3e)} 2^{1/6} (5/3)^{1/12} < 11.9", k41 < 11.9, f"{k41:.4f}")

    # Proposition 4.3: c(r) = 16 log(1/r) (1+r)/(1-r).
    def c(r):
        return 16 * math.log(1 / r) * (1 + r) / (1 - r)

    check("Prop 4.3: c(1/2) = 48 log 2", abs(c(0.5) - 48 * math.log(2)) < 1e-12, f"{c(0.5):.6f}")
    for r in (0.9, 0.99, 0.999):
        exp2 = 32 + 8 / 3 * (1 - r) ** 2
        check(f"Prop 4.3: c({r}) close to 32 + (8/3)(1-r)^2", abs(c(r) - exp2) < 3 * (1 - r) ** 3,
              f"c={c(r):.8f}, 32+(8/3)(1-r)^2={exp2:.8f}")

    # Lemma 5.1(ii): mu_N >= 2/e and the series identity for log(mu_N/2).
    coef_ok = all(1 / (j * (j + 1)) - 1 / (j * 2 ** j) >= 0 for j in range(2, 1001))
    check("Lemma 5.1(ii): series coefficients 1/(j(j+1)) - 1/(j 2^j) >= 0, 2 <= j <= 1000", coef_ok)
    worst = min(
        math.log1p(-1 / (N + 1)) + ((N + 1) / 2 - 1) * math.log1p(-2 / (N + 1)) + 1
        for N in range(2, 200001)
    )
    check("Lemma 5.1(ii): log(mu_N/2) + 1 >= -1e-12 for 2 <= N <= 2e5 (floating point)",
          worst >= -1e-12, f"min {worst:.3e}")
    for N in (2, 3, 10, 1000):
        t = 2 / (N + 1)
        lhs = math.log(1 - t / 2) + (1 / t - 1) * math.log(1 - t)
        rhs = -1 + sum(t ** j * (1 / (j * (j + 1)) - 1 / (j * 2 ** j)) for j in range(2, 400))
        mu = (2 * N / (N + 1)) * ((N - 1) / (N + 1)) ** ((N - 1) / 2)
        check(f"Lemma 5.1(ii): identity for log(mu_N/2), N={N}",
              abs(lhs - rhs) < 1e-10 and abs(lhs - math.log(mu / 2)) < 1e-10, f"{lhs:.10f}")
    check("Lemma 5.1(iii): 1 + 2/e < 2", 1 + 2 / E < 2)

    # Proposition 5.3.
    g = math.sqrt(2) * (5 / 3) ** 0.25
    check("Prop 5.3: sqrt2 (5/3)^{1/4} < 1.61", g < 1.61, f"{g:.5f}")
    check("Prop 5.3: 1.61 (1/20)^{1/4} <= 1", 1.61 * (1 / 20) ** 0.25 <= 1, f"{1.61 * 0.05 ** 0.25:.5f}")
    k53 = s96 * c43e * 1.61 ** (1 / 3)
    check("Prop 5.3: 2 sqrt(9.6) e^{4/(3e)} 1.61^{1/3} < 12", k53 < 12, f"{k53:.4f}")

    # Proposition 5.4: offset in ell_k^0.
    off = 0.5 * math.log(2) + 0.25 * math.log(5 / 3) + 0.25 * math.log(2)
    check("Prop 5.4: (1/2)log2 + (1/4)log(5/3) + (1/4)log2 < 1", off < 1, f"{off:.4f}")

    # Lemma 6.1.
    check("Lemma 6.1: 5 + 2/e <= 5.74", 5 + 2 / E <= 5.74, f"{5 + 2 / E:.5f}")
    k61 = 6 * c43e * 3 ** (1 / 6)
    check("Lemma 6.1: 6 e^{4/(3e)} 3^{1/6} < 11.8", k61 < 11.8, f"{k61:.4f}")
    check("Lemma 6.1: 5.74 < 16/e", 5.74 < 16 / E, f"16/e={16 / E:.4f}")
    check("Lemma 6.1: 4 sqrt3 < 7", 4 * math.sqrt(3) < 7, f"{4 * math.sqrt(3):.4f}")
    check("Lemma 6.1: -log(1-x) <= 2x on [0,1/2]",
          all(-math.log(1 - x) <= 2 * x + 1e-15 for x in [i / 10000 * 0.5 for i in range(10001)]))

    # Proposition 6.2.
    k62 = s96 * 23.6 * (5 / 3) ** (1 / 24)
    check("Prop 6.2: 2 sqrt(9.6) 23.6 (5/3)^{1/24} < 150", k62 < 150, f"{k62:.3f}")

    # Proposition 7.2 and Theorem D.
    k72 = c43e * 3 ** (1 / 6)
    check("Prop 7.2: e^{4/(3e)} 3^{1/6} < 2", k72 < 2, f"{k72:.4f}")
    check("Prop 7.2: 1 + 2/e <= 2", 1 + 2 / E <= 2)
    t = 3 * math.exp(0.01) / 100
    check("Prop 7.2: 3 e^{1/100}/100 <= 0.031 and 3 + it <= 3.05", t <= 0.031 and 3 + t <= 3.05, f"{t:.5f}")
    check("Prop 7.2: 1/6 - 0.031 > 1/8", 1 / 6 - 0.031 > 1 / 8)
    check("Prop 7.2: 1800 e < 4900", 1800 * E < 4900, f"{1800 * E:.1f}")
    check("Prop 7.2: 3 * 600 = 1800", 3 * 600 == 1800)
    kD = s96 * 2 * (5 / 3) ** (1 / 16)
    check("Theorem D: 2 sqrt(9.6) 2 (5/3)^{1/16} < 13", kD < 13, f"{kD:.4f}")
    check("Theorem D: 3.05 * 16 = 48.8 < 49", 3.05 * 16 < 49)
    check("Cor D.1: 98 * 16 = 1568 < 1600", 98 * 16 == 1568 < 1600)
    check("Cor D.2: 4900 * 4 = 19600", 4900 * 4 == 19600)

    # Dense heads: 2^n e^{4/(3e)} 2^{1/6} <= 4^n for n >= 1.
    check("Section 8: e^{4/(3e)} 2^{1/6} <= 2", c43e * 2 ** (1 / 6) <= 2, f"{c43e * 2 ** (1 / 6):.4f}")

    # Proposition 1.1 (Gaussian threshold): exact values via erfc.
    for b in (1.0, 2.0, 4.0, 8.0):
        a = 2 * b
        alpha = math.erfc(math.sqrt(math.pi / 2) * a) / math.sqrt(2)
        beta = math.erfc(math.sqrt(2 * math.pi) * b) / (2 * math.sqrt(2))
        bound = 3 / (4 * math.pi * b)
        val = math.exp(math.pi * a * b) * (alpha + beta)
        check(f"Prop 1.1: e^(pi ab)(alpha+beta) <= 3/(4 pi b) at b={b}", val <= bound, f"{val:.3e} <= {bound:.3e}")

    # Remark 8.3: ratio tends to 4/(pi e).
    for y in (10.0, 100.0, 1000.0):
        K = 0.5 * math.log(2 - math.exp(-2 * y))
        G = math.exp((K - y) / 2)
        h1 = 2 * G * (y + K) / math.pi
        h1b = 4 * G / math.pi * (math.log(1 / G) + K)
        ratio = h1 / (E * (1 + math.log(1 / G)) * G)
        check(f"Remark 8.3: |h'(0)| formula consistent, y={y}", abs(h1 - h1b) < 1e-12 * max(1, h1),
              f"ratio={ratio:.5f}, 4/(pi e)={4 / (math.pi * E):.5f}")

    # Thresholds in the theorems (printed for reference).
    print(f"INFO  48 log 2 = {48 * math.log(2):.4f}")
    print(f"INFO  384 log 192 = {384 * math.log(192):.1f} (Theorem C, eta=1, kappa=0)")
    print(f"INFO  784 log 19600 = {784 * math.log(19600):.1f} (Corollary D.2, q0=1, eta->1, kappa=0)")

    print(f"\n{sum(results)}/{len(results)} checks passed")
    return all(results)


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

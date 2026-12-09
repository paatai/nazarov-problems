r"""Hostile audit C: numerical check of the inequalities in the proof of Proposition C7 (constructor_C.md, Section 5.4).

Paper parameters: B = 2000, L(x) = log(12/x), n(x) = ceil(B L), L >= 2e (x <= x_*).  F(x) = Lam + C6' L^3.
(iii-i)  F(x) - F(psi'(x))  >= C6' * 2.9 L^2 * c log n/(2n) >= (1.4 c C6'/(2B)) L log L,   psi'(x)  = x(1 + c log n/n)
(iii-ii) F(x) - F(psi''(x)) >= C6' * 2.9 L^2 * c/(2n)                                      psi''(x) = x(1 + c/n)
(iv)     F(x) - F(2x)       >= 1.3 C6' L^2
Sup-argument facts (mixed per-set choice): psi', psi'' increasing; with q = 1 + c/n(x#/2), x > x#/q implies
psi'(x), psi''(x) >= q x.
Doubling induction (mixed per-set choice): cost per unit of log x is <= (2 B C''/c) L^2 for both alternatives.
Run: nice -n 10 timeout 600 python3 check_C7_recursion.py > check_C7_recursion_out.txt
"""
import numpy as np

B = 2000.0


def n_of_L(L):
    return np.ceil(B * L)


def cube_gap(L, d):
    """L^3 - (L - d)^3 without cancellation."""
    return d * (3 * L ** 2 - 3 * L * d + d ** 2)


def main():
    Ls = np.exp(np.linspace(np.log(2 * np.e), np.log(1e6), 4000))
    n = n_of_L(Ls)
    worst = {}
    for c in [1.0, 0.3, 0.1, 0.01]:
        d1 = np.log1p(c * np.log(n) / n)
        d2 = np.log1p(c / n)
        gain1 = cube_gap(Ls, d1)
        gain2 = cube_gap(Ls, d2)
        mid1 = 2.9 * Ls ** 2 * c * np.log(n) / (2 * n)
        low1 = 1.4 * c / (2 * B) * Ls * np.log(Ls)
        mid2 = 2.9 * Ls ** 2 * c / (2 * n)
        worst[c] = (np.min(gain1 / mid1), np.min(mid1 / low1), np.min(gain2 / mid2))
        print(f"c={c:5.2f}: min (iii-i) gain/claimed = {worst[c][0]:.4f}, min claimed/(1.4c/2B)LlogL = {worst[c][1]:.4f}, "
              f"min (iii-ii) gain/claimed = {worst[c][2]:.4f}")
    gain4 = cube_gap(Ls, np.log(2))
    print(f"(iv): min (L^3-(L-log2)^3)/(1.3 L^2) = {np.min(gain4 / (1.3 * Ls ** 2)):.4f}")

    # monotonicity of psi', psi'' in x, in log space: log psi(x) = log 12 - L + log1p(.) must decrease in L
    Lg = np.linspace(2 * np.e, 60, 200001)
    ng = n_of_L(Lg)
    for c in [1.0, 0.1]:
        lp1 = -Lg + np.log1p(c * np.log(ng) / ng)
        lp2 = -Lg + np.log1p(c / ng)
        inc1 = np.all(np.diff(lp1) < 0)
        inc2 = np.all(np.diff(lp2) < 0)
        rng = np.random.default_rng(7)
        bad = 0
        for _ in range(20000):
            xh = 12 * np.exp(-rng.uniform(2 * np.e + np.log(2), 60))
            q = 1 + c / np.ceil(B * np.log(24 / xh))
            x = xh / q * (1 + rng.uniform(0, 1) * (q - 1))
            nx = np.ceil(B * np.log(12 / x))
            if x * (1 + c * np.log(nx) / nx) < q * x * (1 - 1e-15) or x * (1 + c / nx) < q * x * (1 - 1e-15):
                bad += 1
        print(f"c={c}: psi' increasing {inc1}, psi'' increasing {inc2}, q-bound failures {bad}/20000")

    # per-unit-log(x) cost of both alternatives in the doubling induction, with log K' = C'' L log L, log K'' = C'' L
    for c in [1.0, 0.1]:
        r1 = (Ls * np.log(Ls)) / np.log1p(c * np.log(n) / n) / (2 * B / c * Ls ** 2)
        r2 = Ls / np.log1p(c / n) / (2 * B / c * Ls ** 2)
        print(f"c={c}: max cost per unit log x / ((2B/c) C'' L^2): (i) {np.max(r1):.4f}, (ii) {np.max(r2):.4f}")


if __name__ == "__main__":
    main()

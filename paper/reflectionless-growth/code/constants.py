"""Numerical evaluation (evidence only, not proof) for the paper
"Power growth of reflectionless measures for Riesz transforms", Section 13.2(h):
the constants A_s of Lemma 9.2, eta_*, C_* of Theorem 2, and lambda_0, a_0, b_0 of
Remark 10.10(b) and Corollary 11.2, for 1 < s < 2.
"""
import math


def A_s(s):
    b = 1.0 - s / 2.0
    return 1.0 + 2.0 ** (4 + s) / ((1 - 2.0 ** (-b)) * (1 - 2.0 ** (-b / 2)) ** 2)


def eta_star(s):
    a = A_s(s)
    return min(2.0 ** (-s) / 14.0, math.sqrt(2.0 ** (-2 - s) / (0.25 + 6 * 2.0 ** (-s) * a)))


def C_star(s):
    return s * (s + 1) * 2.0 ** (2 * s + 4)


def lambda_0(s):
    return s * (s + 2) * 2.0 ** (2 * s + 5)


def a_0(s):
    return math.log(1 + eta_star(s)) / math.log(lambda_0(s) / 2)


def b_0(s):
    return a_0(s) / (1 + s - a_0(s))


if __name__ == "__main__":
    print(f"{'s':>5} {'A_s':>10} {'eta_*':>10} {'C_*':>8} {'lambda_0':>9} {'a_0':>10} {'b_0':>10}")
    for s in [1.05, 1.25, 1.5, 1.75, 1.9, 1.99]:
        assert lambda_0(s) > C_star(s) and lambda_0(s) >= 16
        assert lambda_0(s) > (3 * s + 4) * s * 2 ** (2 * s + 3)
        print(f"{s:5.2f} {A_s(s):10.3e} {eta_star(s):10.3e} {C_star(s):8.1f} {lambda_0(s):9.1f} "
              f"{a_0(s):10.3e} {b_0(s):10.3e}")

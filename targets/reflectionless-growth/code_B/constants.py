"""Explicit constants of constructor_B.md (cut lemma, LAL for 1<s<2, growth exponents)."""
import math


def A_s(s):
    b = 1.0 - s / 2.0
    return 1.0 + 2.0 ** (4 + s) / ((1 - 2.0 ** (-b)) * (1 - 2.0 ** (-b / 2)) ** 2)


def eta0(s):
    a = A_s(s)
    return min(2.0 ** (-s) / 14.0, math.sqrt(2.0 ** (-2 - s) / (0.25 + 6 * 2.0 ** (-s) * a)))


def C_star(s):
    return s * (s + 1) * 2.0 ** (2 * s + 4)


def lam(s):
    return s * (s + 2) * 2.0 ** (2 * s + 5)


def a0(s):
    return math.log(1 + eta0(s)) / math.log(lam(s) / 2)


def a1(s):
    return a0(s) / (1 + s - a0(s))


if __name__ == "__main__":
    print(f"{'s':>5} {'A_s':>10} {'eta0':>10} {'C_*':>8} {'lambda':>8} {'a0':>10} {'a1':>10}")
    for s in [1.05, 1.25, 1.5, 1.75, 1.9, 1.99]:
        assert lam(s) > C_star(s) and lam(s) >= 16
        assert lam(s) > (3 * s + 4) * s * 2 ** (2 * s + 3)
        print(f"{s:5.2f} {A_s(s):10.3e} {eta0(s):10.3e} {C_star(s):8.1f} {lam(s):8.1f} "
              f"{a0(s):10.3e} {a1(s):10.3e}")

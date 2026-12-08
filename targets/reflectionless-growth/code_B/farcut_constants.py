"""Constants of constructor_B.md section 8 (far cut, slow profile).

Works with log10 of tau and lambda, since these are astronomically large.
"""
import math
from constants import A_s


def a_star(s):
    return min((s - 1) / 2, 1 / s)


def Q(s):
    return 13 * 2 ** (2 * s + 1) + 13 * 2 ** (s + 3)


def A_prime(s):
    g = s / 2 - 1
    return max(2 ** (s + 6), 2 ** (2 * s + 5) / ((1 - 2 ** (-g)) * (1 - 2 ** (-g / 2)) ** 2))


def log10_tau_small_s(s, a):
    """1 < s < 2: tau_{s,a} = max{2, (Q_s + 27*2^{s+1}A_s)^{1/(s-1-2a)}}."""
    return max(math.log10(2), math.log10(Q(s) + 27 * 2 ** (s + 1) * A_s(s)) / (s - 1 - 2 * a))


def log10_tau_bar_large_s(s, a):
    """s > 2: tau <= tau_bar (Lambda/D)^e, e = (s-2)/(1-a s)."""
    t1 = math.log10(Q(s)) / (s - 1 - 2 * a)
    t2 = math.log10(27 * 2 ** (s + 1) * A_prime(s)) * (s - 1) / (1 - a * s)
    return max(math.log10(2), t1, t2)


def log10_lam(s, a, log10_tau):
    base = (3 * s + 4) * s * 2 ** (2 * s + 3)
    return math.log10(base) + math.log10(7) + (2 + a) * log10_tau


def b_small_s(a, s):
    return a / (1 + s - a)


def q_large_s(s, a):
    e = (s - 2) / (1 - a * s)
    return 1 + (s - a) * (1 + (2 + a) * e)


def check_identity(s):
    assert abs((13 * 2 ** (s - 1) + 26) * 2 ** (2 + s) - Q(s)) < 1e-9 * Q(s)


if __name__ == "__main__":
    for s in (1.2, 1.5, 1.8, 1.95):
        check_identity(s)
        for frac in (0.5, 0.8, 0.95):
            a = frac * a_star(s)
            lt = log10_tau_small_s(s, a)
            print(f"s={s:5.2f} a={a:.4f} log10 tau={lt:10.1f} log10 lambda={log10_lam(s, a, lt):10.1f}"
                  f" b=a/(1+s-a)={b_small_s(a, s):.4f}  [limit (s-1)/(s+3)={(s - 1) / (s + 3):.4f}]")
    print("s = 2: b -> 1/5 (a -> 1/2), tau polylogarithmic in Lambda/D")
    for s in (2.5, 3.0, 4.0, 6.0):
        check_identity(s)
        best = max((a / q_large_s(s, a), a) for a in [k * a_star(s) / 1000 for k in range(1, 1000)])
        a = best[1]
        print(f"s={s:4.1f} a*={a_star(s):.4f} best a={a:.4f} q={q_large_s(s, a):8.3f} b=a/q={best[0]:.5f}"
              f" log10 tau_bar={log10_tau_bar_large_s(s, a):8.1f}")

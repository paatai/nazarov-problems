"""Numeric check of the constructor's parameter conditions (P1)-(P3) and of the summation in §3.7, with C_2 = 2000
(the constructor's C_2 = max(1/c_0 + 1, 2000); larger C_2 only helps (P2)). Evidence only; single-threaded.
"""
import math

C2 = 2000.0


def n_of(nu):
    return math.ceil(C2 * math.log(12.0 / nu))


def check_P2():
    worst = float("inf")
    nu = 0.9
    while nu > 1e-300:
        n = n_of(nu)
        worst = min(worst, n - 80 * math.e * math.log(n / (2 * nu)))
        nu *= 0.9
    print(f"(P2): min over nu in (1e-300, 0.9) of n(nu) - 80e log(n/(2nu)) = {worst:.1f} (must be >= 0)")


def recursion_sum(nu):
    mu, s, steps = nu, 0.0, 0
    while mu < 0.9:
        s += math.log(12.0 / mu) ** 2
        mu += mu / (4 * n_of(mu))
        steps += 1
    bound = 20 * C2 * math.log(12.0 / nu) ** 4
    return steps, s, bound


if __name__ == "__main__":
    check_P2()
    print(" nu        steps      sum log^2(12/mu_k)   20 C2 log^4(12/nu)   ratio   log^4(12/nu)")
    for nu in [1e-1, 1e-2, 1e-4, 1e-6, 1e-9]:
        steps, s, b = recursion_sum(nu)
        print(f"{nu:8.0e} {steps:10d} {s:18.4e} {b:20.4e} {s/b:8.4f} {math.log(12/nu)**4:12.4e}")

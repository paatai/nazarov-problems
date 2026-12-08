"""Numerical check of Theorem C (three-periodic configurations), Section 8.3(a).

nu_delta = sum_m ( a delta_{3m} + b delta_{3m+1+delta} + b delta_{3m-1-delta} ),  a = -A_2(delta), b = A_1(delta),
with the series A_1, A_2 of Theorem C.  Checks:
(1) A_1 > 0 > A_2 at sample points of (-1/4, 1/2), with direct partial sums plus integral tail and with the
    Hurwitz zeta form; a sample point delta = -0.26 < -1/4 where A_2 > 0 (Remark 4.1(a));
(2) the field differences between the three classes of atoms vanish, by method (B) of periodic_tools
    (absolutely convergent sums, no zeta function), and the fields E(q_j) of Corollary 3.7 computed with the
    Hurwitz kernel (method (A)) vanish;
(3) control: replacing a by 1.3 a gives nonzero differences;
(4) the ratios a/b quoted in Remark 4.1(c).
"""
import numpy as np
import mpmath as mp
from periodic_tools import delta_B, field_A

mp.mp.dps = 25


def A1_direct(delta, beta, N=400000):
    n = np.arange(N, dtype=float)
    s = np.sum((3 * n + 1 + delta) ** (-beta) - (3 * n + 2 - delta) ** (-beta))
    X = N - 0.5  # midpoint tail  int_X^inf [(3x+1+d)^-b - (3x+2-d)^-b] dx
    s += ((3 * X + 2 - delta) ** (1 - beta) - (3 * X + 1 + delta) ** (1 - beta)) / (3 * (1 - beta))
    return s


def A2_direct(delta, beta, N=400000):
    n = np.arange(N, dtype=float)
    s = np.sum((3 * n + 2 + 2 * delta) ** (-beta) - (3 * n + 1 - 2 * delta) ** (-beta))
    X = N - 0.5
    s += ((3 * X + 1 - 2 * delta) ** (1 - beta) - (3 * X + 2 + 2 * delta) ** (1 - beta)) / (3 * (1 - beta))
    return s


def A1_z(delta, beta):
    return 3 ** (-beta) * (mp.zeta(beta, (1 + delta) / 3) - mp.zeta(beta, (2 - delta) / 3))


def A2_z(delta, beta):
    return 3 ** (-beta) * (mp.zeta(beta, (2 + 2 * delta) / 3) - mp.zeta(beta, (1 - 2 * delta) / 3))


if __name__ == "__main__":
    print("(1) signs, and agreement of direct sums with the Hurwitz zeta form")
    worst = 0.0
    count = 0
    for beta in [0.05, 0.3, 0.5, 0.7, 0.95]:
        for delta in [-0.249, -0.2, -0.1, 0.05, 0.2, 0.35, 0.499]:
            a1, a2 = A1_direct(delta, beta), A2_direct(delta, beta)
            z1, z2 = float(A1_z(mp.mpf(delta), beta)), float(A2_z(mp.mpf(delta), beta))
            worst = max(worst, abs(a1 - z1), abs(a2 - z2))
            assert a1 > 0 > a2, (beta, delta, a1, a2)
            count += 1
    print(f"   A1>0>A2 at all {count} sampled points; max |direct - zeta| = {worst:.2e}")
    for beta in [0.5]:
        for delta in [-0.26, -0.3]:
            print(f"   outside (-1/4,1/2): beta={beta} delta={delta}: A1={A1_direct(delta, beta):+.4e} "
                  f"A2={A2_direct(delta, beta):+.4e}")

    print("(2)-(4) equilibrium equations: method B (no zeta) and method A (Hurwitz kernel); control; ratios")
    for beta, delta in [(0.3, 0.25), (0.5, -0.1), (0.7, 0.4), (0.2, -0.2), (0.9, 0.45)]:
        a, b = -A2_direct(delta, beta), A1_direct(delta, beta)
        atoms = [0.0, 1 + delta, 2 - delta]
        wts = [a, b, b]
        d10 = delta_B(atoms[1], atoms[0], atoms, wts, 3.0, beta)
        d20 = delta_B(atoms[2], atoms[0], atoms, wts, 3.0, beta)
        d30 = delta_B(3.0, atoms[0], atoms, wts, 3.0, beta)
        FA = [float(field_A(j, atoms, wts, 3, beta)) for j in range(3)]
        wrong = [1.3 * a, b, b]
        e10 = delta_B(atoms[1], atoms[0], atoms, wrong, 3.0, beta)
        print(f"   beta={beta} delta={delta:+.2f} a/b={a/b:.10f}  B: D(1+d,0)={d10:+.2e} D(2-d,0)={d20:+.2e} "
              f"D(3,0)={d30:+.1e} | A: E={FA[0]:+.1e},{FA[1]:+.1e},{FA[2]:+.1e} | a->1.3a: D(1+d,0)={e10:+.4f}")

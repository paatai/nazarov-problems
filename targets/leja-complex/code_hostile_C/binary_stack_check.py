"""Hostile audit C: Corollary 2.5, Theorems 3.1 and 4.1 of blind_reconstruction_B.md, on the binary stacks
Y = Y_{L,3}(beta^(2^p)) and Y_p = Y_{p,3}(beta^(2^p)).

(1) exact I_1(Y) by the dynamic program vs (L-1) log(2/3) + pL log 2, p, L <= 7, and Y_p for p <= 10 (q = 10240);
    the optimal switching sequence; brute force for q <= 16; 40-digit dynamic program for small cases.
(2) canonical pair (D*, Delta*) by direct computation vs D* = 1, Delta* = 3^{1-L} min{1, 2 sin(pi 2^-p)}, and the
    pair (1, 3^{1-L} 2^-p) of Corollary 2.5(i): admissible, D/Delta = 2^p 3^{L-1}; separation including y_q.
(3) I_tau(Y) >= I_1(Y) / tau for tau in {0.9, 0.5, 0.1}.
(4) Theorem 4.1(ii) chain along Y_p and the constant c = log 2 / (2 (log 6)^2).
(5) Theorem 3.1: for fixed (A, C) and L > A, log[I_1(Y) / (C (D/Delta)^A)] as a function of p.
(6) the real example attributed to [AN, Section 3]: x_0 = 0, x_j = (-Lambda)^{j-1}, Lambda = 1 + 1/tau,
    claimed I_tau = tau^{-1} (tau^{-1} + (tau + 1)^{-1})^{q-1}.
"""
import math
import numpy as np
import mpmath as mp
from itau_core import (log_itau, log_itau_brute, log_itau_mp, log_R, stack, binary_block, v_binary_mp)

L2, L3 = math.log(2.0), math.log(3.0)


def binary_stack(p, L):
    y, N = stack(binary_block(2 ** p), L, 3.0)
    return y, N


def exact_log(p, L):
    return (L - 1) * math.log(2 / 3) + p * L * L2


def canonical(y):
    q = len(y) - 1
    Dstar = float(np.max(np.abs(y[1:] - y[0])))
    z = y[:q]
    best = np.inf
    for i in range(q - 1):
        best = min(best, float(np.min(np.abs(z[i + 1:] - z[i]))))
    full = min(best, float(np.min(np.abs(y[:q] - y[q]))))
    return Dstar, best, full


if __name__ == "__main__":
    print("(1) exact I_1 of binary stacks")
    worst, worst_seq, nonstd = 0.0, 0.0, []
    for p in range(1, 8):
        for L in range(1, 8):
            y, N = binary_stack(p, L)
            val, seq = log_itau(y, 1.0, return_seq=True)
            worst = max(worst, abs(val - exact_log(p, L)))
            std = [0] + [k * N for k in range(1, L + 1)]
            worst_seq = max(worst_seq, abs(log_R(y, std) - exact_log(p, L)))
            if seq != std:
                nonstd.append((p, L, abs(log_R(y, seq) - val)))
    print("   p, L <= 7: max |log I_1 - [(L-1) log(2/3) + pL log 2]| = %.2e" % worst)
    print("   n = (0, t_1, ..., t_L) attains the value to %.2e" % worst_seq)
    print("   cases where the dynamic program returned another optimal sequence: %d (ties)" % len(nonstd))
    for p in range(8, 11):
        y, N = binary_stack(p, p)
        val = log_itau(y)
        print("   Y_p, p = %2d, q = %5d: log I_1 = %.10f ; p^2 log 2 - (p-1) log(3/2) = %.10f ; diff %.1e"
              % (p, len(y) - 1, val, exact_log(p, p), val - exact_log(p, p)))
    wb = 0.0
    cases = [(1, L) for L in range(1, 9)] + [(2, L) for L in range(1, 5)] + [(3, 1), (3, 2), (4, 1)]
    for p, L in cases:
        y, _ = binary_stack(p, L)
        wb = max(wb, abs(log_itau_brute(y) - exact_log(p, L)))
    print("   brute force over all switching sequences, %d cases with q <= 16: max diff %.2e" % (len(cases), wb))
    for p, L in [(1, 3), (2, 2), (2, 3), (3, 2), (2, 4)]:
        with mp.workdps(40):
            v = v_binary_mp(2 ** p, 40)
            ym = [mp.mpc(0)]
            for k in range(1, L + 1):
                r = mp.mpf(3) ** (k - L)
                ym += [r * t for t in v]
            lm = log_itau_mp(ym, 1, 40)
            ref = (L - 1) * mp.log(mp.mpf(2) / 3) + p * L * mp.log(2)
            print("   40-digit DP p=%d, L=%d (q=%2d): log I_1 - exact = %s" % (p, L, len(ym) - 1, mp.nstr(lm - ref, 3)))

    print("(2) canonical pair and admissible pair")
    wD, wd, wfull, wadm = 0.0, 0.0, np.inf, np.inf
    for p in range(1, 8):
        for L in range(1, 8):
            y, N = binary_stack(p, L)
            Dstar, dstar, full = canonical(y)
            formula = 3.0 ** (1 - L) * min(1.0, 2 * math.sin(math.pi * 2.0 ** -p))
            wD = max(wD, abs(Dstar - 1))
            wd = max(wd, abs(dstar / formula - 1))
            Delta = 3.0 ** (1 - L) * 2.0 ** -p
            wfull = min(wfull, full / Delta)
            wadm = min(wadm, dstar / Delta)
    print("   p, L <= 7: max |D* - 1| = %.1e ; max |Delta*/formula - 1| = %.1e" % (wD, wd))
    print("   min over cases of (min separation incl. y_q) / (3^{1-L} 2^-p) = %.4f ; of Delta*/(3^{1-L} 2^-p) = %.4f"
          % (wfull, wadm))

    print("(3) I_tau >= I_1 / tau on binary stacks")
    worst = np.inf
    for p in range(1, 6):
        for L in range(1, 6):
            y, _ = binary_stack(p, L)
            l1 = log_itau(y)
            for tau in (0.9, 0.5, 0.1):
                worst = min(worst, log_itau(y, tau) - (l1 + math.log(1 / tau)))
    print("   p, L <= 5: min log[I_tau tau / I_1] = %.2e (>= 0 required)" % worst)

    print("(4) Theorem 4.1(ii) chain along Y_p, c = log 2 / (2 (log 6)^2) = %.6f" % (L2 / (2 * math.log(6) ** 2)))
    c = L2 / (2 * math.log(6) ** 2)
    ok = True
    for p in range(1, 41):
        lI = exact_log(p, p)
        lr = p * L2 + (p - 1) * L3
        lrs = (p - 1) * L3 - math.log(min(1.0, 2 * math.sin(math.pi * 2.0 ** -p)))
        ok &= lI >= L2 / 2 * p * p >= c * lr * lr >= c * lrs * lrs >= 0 and lrs <= lr
    print("   p <= 40: log I_1 >= (log 2 / 2) p^2 >= c log^2(D/Delta) >= c log^2(D*/Delta*): %s" % ok)
    for p in (3, 5, 7, 9):
        lI = exact_log(p, p)
        lrs = (p - 1) * L3 - math.log(min(1.0, 2 * math.sin(math.pi * 2.0 ** -p)))
        print("   p = %d: log I_1 = %.4f ; log(D*/Delta*) = %.4f ; ratio %.2f" % (p, lI, lrs, lI / lrs ** 2))

    print("(5) Theorem 3.1: log[I_1 / (C (D/Delta)^A)] with D/Delta = 2^p 3^{L-1}")
    for A, C in [(1.0, 1.0), (3.0, 1.0), (3.0, 1e6), (10.0, 1.0)]:
        L = int(math.floor(A)) + 1
        row = []
        for p in (5, 10, 20, 40, 80, 160):
            row.append(exact_log(p, L) - math.log(C) - A * (p * L2 + (L - 1) * L3))
        print("   A = %g, C = %g, L = %d: p = 5, 10, 20, 40, 80, 160 -> %s"
              % (A, C, L, ", ".join("%.1f" % r for r in row)))

    print("(6) the real example x_0 = 0, x_j = (-Lambda)^{j-1}, Lambda = 1 + 1/tau")
    worst = 0.0
    for tau in (1.0, 0.7, 0.3):
        Lam = 1 + 1 / tau
        for q in range(1, 25):
            x = np.array([0.0] + [(-Lam) ** (j - 1) for j in range(1, q + 1)], dtype=complex)
            val = log_itau(x, tau)
            ref = math.log(1 / tau) + (q - 1) * math.log(1 / tau + 1 / (tau + 1))
            worst = max(worst, abs(val - ref))
    print("   tau in {1, 0.7, 0.3}, q <= 24: max |log I_tau - log[tau^-1 (tau^-1 + (tau+1)^-1)^{q-1}]| = %.2e" % worst)

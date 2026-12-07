"""L^1 norms of sawtooth sums, as numerical evidence for Section 8 of main.tex.  Output: norms.txt.

(A) golden ratio, lambda = F_k (Fibonacci numbers): Theorem 1.3 / Corollary 1.4(a).
(B) alpha = [0; 1 (9 times), 100000, 1, 1, ...], q_9 = 55: the main term of Theorem 1.3 inside [q_9, q_10).
(C) inhomogeneous sums f_{alpha,theta,N} for the golden ratio: Theorem 7.3.
(D) alpha_a = [0; 1,1,1,1,1, a, 1, 1, ...] against the golden ratio at the same lambda: Question 9.2.
Columns: I = Riemann sum on 32M points; acc = |I(32M points) - I(16M points)|.
"""
import math

import numpy as np

from common import MAX_ACC, TWO_OVER_PI3, big_convergent, convergents, sawtooth_l1

out = []


def log(s):
    print(s, flush=True)
    out.append(s)


GOLD = [0] + [1] * 90
Pg, Qg = big_convergent(GOLD)

log("(A) golden ratio, lambda = F_k; D = I - (2/pi^3) log^2 lambda")
log("%4s %10s %10s %8s %9s %9s %9s" % ("k", "lambda", "I", "acc", "D", "D/log", "I/log^2"))
fib = [1, 1]
while fib[-1] < 5 * 10 ** 6:
    fib.append(fib[-1] + fib[-2])
vals = []
for k, F in enumerate(fib, start=1):
    if F < 1000 or F > 4.2 * 10 ** 6:
        continue
    fine, coarse = sawtooth_l1(Pg, Qg, F)
    L = math.log(F)
    D = fine - TWO_OVER_PI3 * L * L
    vals.append(fine)
    log("%4d %10d %10.5f %8.1e %9.5f %9.5f %9.5f" % (k, F, fine, abs(fine - coarse), D, D / L, fine / L ** 2))
sd = np.diff(vals, 2)
log("    second differences of I in k: " + " ".join("%.4f" % x for x in sd))
log("    mean of the last 8: %.4f; (4/pi^3) log^2(golden ratio) = %.4f" % (sd[-8:].mean(), 2 * TWO_OVER_PI3 * math.log((1 + 5 ** 0.5) / 2) ** 2))

A_B = [0] + [1] * 9 + [100000] + [1] * 60
PB, QB = big_convergent(A_B)
cB = convergents(A_B)
log("")
log("(B) alpha = [0; 1 x 9, 100000, 1, 1, ...]: q_9 = %d, q_10 = %d" % (cB[9][1], cB[10][1]))
log("    T = (2/pi^3)(log^2 lambda - log^2(lambda/q_9)) is the main term of Theorem 1.3 for q_9 <= lambda < q_10")
log("%10s %10s %8s %9s %9s %9s %9s" % ("lambda", "I", "acc", "T", "I-T", "(I-T)/log", "2/pi^3L^2"))
q9 = cB[9][1]
for j in range(0, 11):
    lam = int(round(q9 * 10 ** (j / 2)))
    if lam >= cB[10][1]:
        lam = cB[10][1] - 1
    fine, coarse = sawtooth_l1(PB, QB, lam)
    L = math.log(lam)
    T = TWO_OVER_PI3 * (L * L - math.log(lam / q9) ** 2)
    log("%10d %10.5f %8.1e %9.5f %9.5f %9.5f %9.5f" % (lam, fine, abs(fine - coarse), T, fine - T, (fine - T) / L, TWO_OVER_PI3 * L * L))

log("")
log("(C) golden ratio, inhomogeneous sums f_{alpha,theta,N}: entries ||f||_1 - (2/pi^3) log^2 N")
thetas = [0.0, 0.1, 0.25, 0.5, 2 ** -0.5, 0.9]
log("%9s " % "N" + " ".join("%9s" % ("th=%.3f" % t) for t in thetas))
for N in (10 ** 4, 10 ** 5, 10 ** 6):
    row = []
    for th in thetas:
        fine, coarse = sawtooth_l1(Pg, Qg, N, th)
        row.append(fine - TWO_OVER_PI3 * math.log(N) ** 2)
    log("%9d " % N + " ".join("%9.5f" % x for x in row))


def c9_main(a, lam):
    """(2/pi^3)[log^2 lam - log^2(lam/q_n) - sum_{m<n} log^2(q_{m+1}/q_m)] with q_n <= lam < q_{n+1}."""
    qs = [q for (_, q) in convergents(a)]
    n = max(i for i, q in enumerate(qs) if q <= lam)
    s = sum(math.log(qs[m + 1] / qs[m]) ** 2 for m in range(n))
    L = math.log(lam)
    return TWO_OVER_PI3 * (L * L - math.log(lam / qs[n]) ** 2 - s)


log("")
log("(D) alpha_a = [0; 1,1,1,1,1, a, 1, 1, ...] (q_5 = 8, q_6 = 8a+5) against the golden ratio g at the same lambda")
log("    Delta = I(g) - I(alpha_a); Delta_9.2 = difference of the main terms of Question 9.2; Delta_1.3 = same for Theorem 1.3")
log("%6s %10s %10s %10s %9s %9s %9s" % ("a", "lambda", "I(g)", "I(alpha_a)", "Delta", "Delta_9.2", "Delta_1.3"))
lams = [2 ** 18 - 1, 2 ** 20 - 1, 2 ** 22 - 1]
Ig = {lam: sawtooth_l1(Pg, Qg, lam)[0] for lam in lams}


def main_term_thm13(a, lam):
    qs = [q for (_, q) in convergents(a)]
    n = max(i for i, q in enumerate(qs) if q <= lam)
    L = math.log(lam)
    return TWO_OVER_PI3 * (L * L - math.log(lam / qs[n]) ** 2)


for a in (30, 300, 3000):
    Aa = [0, 1, 1, 1, 1, 1, a] + [1] * 80
    Pa, Qa = big_convergent(Aa)
    for lam in lams:
        fine, coarse = sawtooth_l1(Pa, Qa, lam)
        d_meas = Ig[lam] - fine
        d_c9 = c9_main(GOLD, lam) - c9_main(Aa, lam)
        d_13 = main_term_thm13(GOLD, lam) - main_term_thm13(Aa, lam)
        log("%6d %10d %10.5f %10.5f %9.5f %9.5f %9.5f" % (a, lam, Ig[lam], fine, d_meas, d_c9, d_13))

log("")
log("largest |I(32M points) - I(16M points)| over all computations: %.1e" % MAX_ACC[0])

with open("norms.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")

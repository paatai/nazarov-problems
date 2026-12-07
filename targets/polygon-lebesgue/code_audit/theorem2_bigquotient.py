"""Hostile audit: Theorem 2 main term against direct computation for alpha with one huge partial quotient.

alpha = [0; 1^9, A, 1, 1, ...] with A = 10^5: q_9 = 55, q_10 = 55 A + 34 = 5 500 034, A_9 = 1.
For q_9 <= lam < q_10 Theorem 2 predicts
   I_lam(alpha) = T2 + O(log lam loglog lam),  T2 = (2/pi^3)[log^2 lam - log^2(lam/55)],
whereas the bounded-type value would be (2/pi^3) log^2 lam.  For comparison we also print the exact
large-lam asymptotics of the rational model: slope s_q = (4/pi^2)(w_0 + sum_{K_q} |w_k|) in log lam.
Usage: python3 theorem2_bigquotient.py
"""
import numpy as np
from l1tools import big_convergent, convergents, frac_exact, l1_norm

C0 = 2 / np.pi ** 3

if __name__ == "__main__":
    A = 100000
    a = [0] + [1] * 9 + [A] + [1] * 60
    cv = convergents(a)
    print("# partial quotients", a[:14], " denominators", [q for (_, q) in cv[:14]])
    P, Q = big_convergent(a)
    qn = 55
    k = np.arange(1, qn)
    w = 1.0 / (qn * np.abs(np.exp(2j * np.pi * k / qn) - 1))
    sumw = np.sum(w)  # sum over k=1..q-1 of |w_k| = sum over K_q
    s_q = 4 / np.pi ** 2 * ((qn - 1) / (2 * qn) + sumw)
    print("# q_n = 55: exact slope s_q = %.5f ; slope of T2 in log lam = 4/pi^3 log 55 = %.5f" % (s_q, 4 / np.pi ** 3 * np.log(55)))
    print("# %9s %10s %10s %10s %10s %10s" % ("lam", "I", "T2", "C0log^2", "I-T2", "(I-T2)/log"))
    lams = np.unique(np.round(np.exp(np.linspace(np.log(60), np.log(5.4e6), 30))).astype(int))
    prev = None
    for lam in lams:
        c = frac_exact(P, Q, 0, int(lam))
        I = l1_norm(c, R=8)
        L = np.log(lam)
        T2 = C0 * (L ** 2 - np.log(lam / qn) ** 2)
        print("%11d %10.4f %10.4f %10.4f %10.4f %10.4f" % (lam, I, T2, C0 * L ** 2, I - T2, (I - T2) / L), flush=True)

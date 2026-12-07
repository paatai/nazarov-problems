"""Test of the conjectural general formula (constructor_A.md Sec. 11, item 1) with two large partial quotients.

H''(lam) = (2/pi^3) [log^2 lam - log^2(lam/q_n) - sum_{m<n} log^2(q_{m+1}/q_m)],  q_n <= lam < q_{n+1}.
Prints I, the Theorem-2 main term T2 = (2/pi^3)[log^2 lam - log^2(lam/q_n)], H'', and the differences.
Evidence only.
"""
import sys
import numpy as np
import mpmath as mp
from ilam import l1_norm
from sweep2 import from_cf, denominators, frac_parts

mp.mp.dps = 60
C0 = 2 / np.pi ** 3

if __name__ == "__main__":
    a = [1, 1, 1, 1, 500, 1, 1, 200] + [1] * 50
    lam_max = int(float(sys.argv[1])) if len(sys.argv) > 1 else 8_000_000
    alpha = from_cf(a)
    qs = denominators(a)
    print("# pq", a[:12])
    print("# denominators", [q for q in qs if q < 10 * lam_max][:20])
    lams = np.unique(np.round(np.exp(np.linspace(np.log(50), np.log(lam_max), 48))).astype(int))
    print("#     lam        I       T2       H''     I-T2    I-H''")
    for lam in lams:
        I = l1_norm(frac_parts(alpha, lam), 8)
        L = np.log(lam)
        n = max(i for i, q in enumerate(qs) if q <= lam)
        qn = qs[n]
        T2 = C0 * (L ** 2 - np.log(lam / qn) ** 2)
        H = T2 - C0 * sum(np.log(qs[m + 1] / qs[m]) ** 2 for m in range(n))
        print("%9d  %8.4f  %8.4f  %8.4f  %7.4f  %7.4f" % (lam, I, T2, H, I - T2, I - H))
        sys.stdout.flush()

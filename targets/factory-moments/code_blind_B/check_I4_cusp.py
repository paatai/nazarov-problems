"""I4, evidence only: e(f;1/2;2^{-j/2}) for the even and odd cusps.

At x0 = 1/2, x_v - 1/2 = tanh(v/2)/2, so F(v) = c (tanh(|v|/2)/2)^{2 alpha} (even) or times sign(v) (odd).
I4's proof: even cusp  e(sigma) >= F(sigma)/2;  odd cusp  e(sigma) >= |F(2 sigma) - 2 F(sigma)|/9,
both >= c' sigma^{2 alpha} for small sigma (odd: needs 2 alpha != 1).  Hence 2^{j alpha} e_j stays
bounded below, sum_j 2^{j alpha} e_j = infinity, and by I3 every factory has E_{1/2} N^alpha = infinity.
"""
import numpy as np
from elog import e_from_F


def cusp(alpha, c, odd):
    def F(v):
        v = np.asarray(v, dtype=float)
        base = c * (np.tanh(np.abs(v) / 2) / 2) ** (2 * alpha)
        return np.sign(v) * base if odd else base
    return F


def main():
    for odd in (False, True):
        print("odd cusp" if odd else "even cusp")
        for alpha in [0.2, 0.4, 0.5, 0.7, 0.9]:
            c = 0.9 * 2 ** (2 * alpha - 1)
            F = cusp(alpha, c, odd)
            vals, lbs = [], []
            for j in [0, 4, 10, 20, 40, 60, 80]:
                s = 2.0 ** (-j / 2)
                e = e_from_F(F, s)
                if odd:
                    lb = abs(F(np.array([2 * s]))[0] - 2 * F(np.array([s]))[0]) / 9
                else:
                    lb = F(np.array([s]))[0] / 2
                vals.append(2 ** (j * alpha) * e)
                lbs.append(2 ** (j * alpha) * lb)
                assert e >= lb * (1 - 1e-9), (alpha, j, e, lb)
            js = "j=0,4,10,20,40,60,80"
            print(f"  alpha={alpha}: 2^(j a) e_j [{js}] = " + " ".join(f"{x:.4g}" for x in vals))
            print(f"  {'':10s} 2^(j a) lower bound           = " + " ".join(f"{x:.4g}" for x in lbs))


if __name__ == "__main__":
    main()

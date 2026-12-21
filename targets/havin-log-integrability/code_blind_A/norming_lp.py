"""Lemma 2 (polynomial inequality on a block): numerical size of

    M(p, n) = max over |x| <= N/2 of  sup{ |P(x)| : deg P <= n, |P| <= 1 on Lambda(p) },

by linear programming in the Chebyshev basis (real polynomials; for complex P rotate P(x) to be real).
Comparison: the same quantity at x = 0 for a two-sided block with a hole around 0
(only |lambda| >= N/3 kept), where exponential growth in n is expected.
Evidence only, not part of the proof.
"""
import numpy as np
from scipy.optimize import linprog
from check_arithmetic import block


def sup_at(x, pts, n):
    V = np.polynomial.chebyshev.chebvander(pts, n)
    c = -np.polynomial.chebyshev.chebvander(np.array([x]), n)[0]
    A = np.vstack([V, -V])
    b = np.ones(2 * len(pts))
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * (n + 1), method="highs")
    return -r.fun if r.status == 0 else np.inf


def main():
    print("  p    n   n/p    M(p,n) on |x|<=N/2     sup at 0 with a hole |lambda|<N/3 removed")
    for s in (2, 3):
        print(f"s = {s}")
        for p in (31, 61, 101):
            lam = np.array(block(p, s), dtype=float)
            Q = 8 * s * p
            N = s * Q ** (s - 1) * p / 2
            pts = lam / N
            hole = pts[np.abs(pts) >= 1 / 3]
            for frac in (0.1, 0.2, 0.3, 0.45):
                n = int(frac * p)
                M = max(sup_at(x, pts, n) for x in np.linspace(-0.5, 0.5, 21))
                H = sup_at(0.0, hole, n)
                print(f"{p:4d} {n:4d}  {n/p:4.2f}   {M:10.4f}              {H:12.4e}")


if __name__ == "__main__":
    main()

"""Rigorous constants for Theorem 6.1(iii) (no zero other than a in D(a, 0.29 sqrt(n))) and Remark 6.2.

For |u| = r < c sqrt(n) and rho = (n-1)/r the proof gives
    |phi(u) e^{-ium} - 1| <= B_n (e^H - 1),
    B_n = (n-1)! (n-1)^(1-n) I_0(n-1) <= (pi/2) e^{1/(12(n-1))}       (Robbins + I_0(x) <= e^x sqrt(pi/(8x))),
    H   = n r^2 / (2 (n-1)^2 (1 - 2r/(n-1))) < c^2 (n/(n-1))^2 / (2 (1 - 2c sqrt(n)/(n-1))),
valid when 2c sqrt(n)/(n-1) < 1.  F(n, c) := (pi/2) e^{1/(12(n-1))} (e^{Hbar} - 1) with Hbar the last bound
is decreasing in n (n/(n-1) and sqrt(n)/(n-1) decrease), so F(n0, c) < 1 certifies all n >= n0.
Interval arithmetic: mpmath.iv.  The exact values of B_n (last lines) are computed in ordinary multiprecision,
for information only.
"""
from mpmath import iv, mp, mpf, besseli, factorial

iv.dps = 30
mp.dps = 30


def F(n, c):
    n = iv.mpf(n)
    q = 2 * c * iv.sqrt(n) / (n - 1)
    assert q.b < 1
    Hbar = c ** 2 * (n / (n - 1)) ** 2 / (2 * (1 - q))
    Bbar = iv.pi / 2 * iv.exp(1 / (12 * (n - 1)))
    return q, Hbar, Bbar, Bbar * (iv.exp(Hbar) - 1)


if __name__ == "__main__":
    print(__doc__)
    c = iv.mpf("0.29")
    for n in (64, 3):
        q, Hbar, Bbar, val = F(n, c)
        print("n = %d, c = 0.29: 2c sqrt(n)/(n-1) <= %s, H <= %s, e^H - 1 <= %s, B_n <= %s, F(n,c) <= %s < 1: %s"
              % (n, mp.nstr(mpf(q.b), 8), mp.nstr(mpf(Hbar.b), 8), mp.nstr(mpf((iv.exp(Hbar) - 1).b), 8),
                 mp.nstr(mpf(Bbar.b), 8), mp.nstr(mpf(val.b), 8), val.b < 1))
        assert val.b < 1
    print("monotonicity spot check (F decreasing in n):",
          all(F(n + 1, c)[3].b < F(n, c)[3].a for n in range(3, 200)))
    for n in (3, 64, 1000):
        Bn = factorial(n - 1) * mpf(n - 1) ** (1 - n) * besseli(0, n - 1)
        print("for information: exact B_%d = %s" % (n, mp.nstr(Bn, 8)))

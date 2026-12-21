"""Hostile audit A: Lemma 7.4 of constructor_A.md without Monte Carlo.  [numerical, exact formulas] evidence only.

Curated by Paata Ivanisvili.

With alpha = cos(delta/2), beta = sin(delta/2), a = alpha^2, b = beta^2 and P, Q i.i.d. standard complex Gaussians,
  I_n(delta) := int |phi_x||phi_y| dgamma = E|alpha^2 P^2 - beta^2 Q^2|^n / n!.
For n = 2p even, averaging over the (uniform, independent) phase of P^2 conj(Q^2) gives the closed form
  I_{2p} = sum_k binom(p,k)^2 a^{2k} b^{2p-2k} (2k)! (2p-2k)! / (2p)!,
which is compared with the constructor's majorant S_n = sum_{j=0}^n a^j b^{n-j} (claim I_n <= S_n) and S_n with
3 exp(-n delta^2/(2 pi^2)) (claim S_n <= 3 exp(...)), on fine grids, in exact rational / high-precision arithmetic.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_lemma74_exact.py
"""
import math
import mpmath as mp

mp.mp.dps = 40


def I_even(p, a, b):
    s = mp.mpf(0)
    for k in range(p + 1):
        s += mp.binomial(p, k) ** 2 * a ** (2 * k) * b ** (2 * p - 2 * k) * mp.factorial(2 * k) * mp.factorial(2 * p - 2 * k)
    return s / mp.factorial(2 * p)


def S(n, a, b):
    if abs(a - b) < mp.mpf(10) ** (-30):
        return (n + 1) * a ** n
    return (a ** (n + 1) - b ** (n + 1)) / (a - b)


def main():
    worst_I = mp.mpf(0)
    for p in list(range(1, 60)) + [100, 200, 400]:
        for i in range(1, 91):
            delta = mp.pi / 2 * i / 90
            a, b = mp.cos(delta / 2) ** 2, mp.sin(delta / 2) ** 2
            worst_I = max(worst_I, I_even(p, a, b) / S(2 * p, a, b))
    print(f"max over even n <= 800, delta in (0, pi/2] of I_n / S_n = {mp.nstr(worst_I, 8)}  (claim <= 1)")
    worst_S = mp.mpf(0)
    arg = None
    for n in list(range(1, 400)) + [500, 1000, 2000, 5000, 10000]:
        for i in range(1, 361):
            delta = mp.pi / 2 * i / 360
            a, b = mp.cos(delta / 2) ** 2, mp.sin(delta / 2) ** 2
            ratio = S(n, a, b) / (3 * mp.e ** (-n * delta ** 2 / (2 * mp.pi ** 2)))
            if ratio > worst_S:
                worst_S, arg = ratio, (n, float(delta))
    print(f"max over n <= 10^4, delta in (0, pi/2] of S_n / (3 exp(-n delta^2/(2 pi^2))) = {mp.nstr(worst_S, 8)} at (n, delta) = {arg}"
          "  (claim <= 1)")
    # delta = 0 limit: I_n(0) = 1 = S_n(0) (a=1, b=0), and Var G_r <= 1 trivially
    print(f"delta -> 0: I_n = S_n = 1 (a=1, b=0), e.g. I_10 = {mp.nstr(I_even(5, mp.mpf(1), mp.mpf(0)), 6)}")


if __name__ == "__main__":
    main()

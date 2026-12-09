"""Floating-point cross-check (not a proof) of the column-norm identity behind C0 <= g(alpha), Theorem 1(b).

For |w|^2 = x and s = sqrt(x), Phi(x) = (1-x)^alpha * int_D |2(1 - z s)^(-2-alpha) - 1| dA(z)/pi; Theorem 1(b) needs
sup_x Phi(x) <= 2 G(1), G(x) = 2F1(1-alpha/2, 1-alpha/2; 2; x), and the proof uses
  (I)  Phi(x) <= B(x) (weighted Cauchy-Schwarz, weight |1 - z s|^beta) on [0, 0.95],
  (II) Phi(x) <= 2G(x) + (1-x)^alpha <= 2G(1) on [0.95, 1).
This script (1) computes Phi by direct quadrature in polar coordinates centred at z = 1 (logarithmic radial variable) for
x up to 0.9999, (2) evaluates B with mpmath on a grid of 2001 points of [0, 0.95], (3) evaluates 2G(x) + (1-x)^alpha on a
grid of [0.95, 1). The rigorous certificate is r3_c0_exact_kernel.py (Arb).
Run:  nice -n 10 python3 c0_column_norm_check.py > c0_column_norm_check.txt
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 20


def phi_quad(al, x, nt=1200, nu=1600):
    s = np.sqrt(x)
    d = 1 - s
    th, wth = np.polynomial.legendre.leggauss(nt)
    th = 0.5 * np.pi * th
    wth = 0.5 * np.pi * wth
    total = 0.0
    u_lo = np.log(1e-9)
    gu, gw = np.polynomial.legendre.leggauss(nu)
    for t, wt in zip(th, wth):
        rmax = 2 * np.cos(t)
        u_hi = np.log(rmax / d)
        uu = 0.5 * (u_hi - u_lo) * gu + 0.5 * (u_hi + u_lo)
        wu = 0.5 * (u_hi - u_lo) * gw
        rho = d * np.exp(uu)
        z = 1 - rho * np.exp(1j * t)
        val = np.abs(2 * (1 - z * s) ** (-2 - al) - 1)
        total += wt * np.sum(wu * val * rho ** 2)
    return (1 - x) ** al * total / np.pi


def G(al, x):
    a = 1 - mp.mpf(al) / 2
    return mp.hyp2f1(a, a, 2, x)


def G1(al):
    al = mp.mpf(al)
    return mp.gamma(al) / mp.gamma(1 + al / 2) ** 2


def B(al, be, x):
    al, be, x = mp.mpf(al), mp.mpf(be), mp.mpf(x)
    F = lambda p, q: mp.hyp2f1(p, q, 2, x)
    c = 2 + al - be / 2
    return (1 - x) ** al * mp.sqrt(F(be / 2, be / 2) * (4 * F(c, c) - 4 * F(c, -be / 2) + F(-be / 2, -be / 2)))


def main():
    for al, be in [(1.14, 3.1), (1.0, 2.9)]:
        target = 2 * G1(al)
        print(f"alpha = {al}, beta = {be}: 2G(1) = {mp.nstr(target, 12)}, g(alpha) = (1+alpha) 2G(1) = {mp.nstr((1 + al) * target, 12)}")
        print("  x        Phi (quadrature)   B(x)            2G(x)+(1-x)^alpha")
        for x in [0.0, 0.5, 0.9, 0.95, 0.99, 0.999, 0.9999]:
            ph = phi_quad(al, x) if x > 0 else 1.0
            bx = B(al, be, x) if x <= 0.99 else mp.nan
            hx = 2 * G(al, x) + (1 - mp.mpf(x)) ** al
            print(f"  {x:<8} {ph:.8f}         {mp.nstr(bx, 9):15s} {mp.nstr(hx, 9)}")
        xs = np.linspace(0.0, 0.95, 2001)
        bmax = max(B(al, be, x) for x in xs)
        print(f"  max of B on a 2001-point grid of [0, 0.95]: {mp.nstr(bmax, 10)}  (< 2G(1): {bmax < target})")
        ys = 1 - np.logspace(np.log10(0.05), -12, 1001)
        hmax = max(2 * G(al, y) + (1 - mp.mpf(y)) ** al for y in ys)
        print(f"  max of 2G(x)+(1-x)^alpha on a 1001-point grid of [0.95, 1 - 1e-12]: {mp.nstr(hmax, 10)}  (<= 2G(1): {hmax <= target})")


if __name__ == "__main__":
    main()

"""Numerical check of the auditor's half-plane inequality behind the remark on Theorem A (evidence only).

For ||f||_2 = 1, |E| <= a, delta = delta_E + tau(Lambda) <= 1/2, F = f e^{2 pi i Lambda x}, F_+ = analytic part of F
(Fourier support (0, inf)), Jensen's inequality in the upper half-plane gives, for every x0 and y > 0,
    |F_+(x0 + i y)|^2 <= (2 / (pi y)) (2 delta)^{w0},   w0 = (2/pi) arctan(2y/a).
Test: f = 2^{1/4} e^{-pi x^2}, E = [-a/2, a/2]; F_+(x0+iy) = int_0^inf fhat(xi - Lambda) e^{2 pi i xi (x0 + i y)} dxi.
"""
import mpmath as mp

mp.mp.dps = 30
fhat = lambda x: mp.mpf(2) ** 0.25 * mp.e ** (-mp.pi * x * x)


def Fplus(x0, y, Lam):
    g = lambda xi: fhat(xi - Lam) * mp.e ** (2j * mp.pi * xi * (x0 + 1j * y))
    return mp.quad(g, [0, Lam, Lam + 6, mp.inf])


worst = -mp.inf
for a in [1.0, 2.0, 3.0]:
    for Lam in [0.5, 1.0, 1.5]:
        dE = mp.erfc(mp.sqrt(2 * mp.pi) * a / 2)
        tau = mp.erfc(mp.sqrt(2 * mp.pi) * Lam) / 2
        delta = dE + tau
        if 2 * delta > 1:
            continue
        for y in [0.05, 0.2, 0.5, 1.0, 2.0]:
            w0 = 2 / mp.pi * mp.atan(2 * y / a)
            rhs = 2 / (mp.pi * y) * (2 * delta) ** w0
            for x0 in [0, 0.3, 1.0, 3.0]:
                lhs = abs(Fplus(x0, y, Lam)) ** 2
                worst = max(worst, mp.log(lhs / rhs))
        print(f"a={a} Lambda={Lam} delta={mp.nstr(delta, 4)}: running max log(lhs/rhs) = {mp.nstr(worst, 5)}")
print("max over all tested cases of log(|F_+|^2 / bound) =", mp.nstr(worst, 6), "(must be <= 0)")

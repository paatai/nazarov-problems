"""Hostile audit B: check h(z) = int_0^inf u^{z-1} k(u-1) du (continued to beta < Re z < 1+beta) against the closed form
C Gamma(z) Gamma(beta-z) sin(pi(z-beta/2)), C = 2 cos(pi beta/2) Gamma(1-beta)/pi, at complex z.
Continuation: h(z) = int_0^1 u^{z-1} k(u-1) du + int_1^inf u^{z-1}[(u-1)^{-beta} - u^{-beta}] du + 1/(beta - z).
Middle integral in u = e^v: integrand e^{v(z-beta)} expm1(-beta log1p(-e^{-v})) (no cancellation) on [0, V],
tail int_V^inf = sum_{n>=1} c_n e^{-V(n+beta-z)}/(n+beta-z), c_n = (beta)_n/n!.
Analytically the continuation is B(beta-z,1-beta) - B(z,1-beta), which equals the closed form by the reflection formula.
"""
import mpmath as mp

mp.mp.dps = 30


def h_closed(z, b):
    C = 2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) / mp.pi
    return C * mp.gamma(z) * mp.gamma(b - z) * mp.sin(mp.pi * (z - b / 2))


def h_quad(z, b, V=40):
    I1 = -mp.quad(lambda u: u ** (z - 1) * (1 - u) ** (-b), [0, mp.mpf(1) / 2, 1])
    f = lambda v: mp.exp(v * (z - b)) * mp.expm1(-b * mp.log1p(-mp.exp(-v)))
    I2 = mp.quad(f, mp.linspace(0, V, 4 * V + 1))
    tail = mp.nsum(lambda n: mp.rf(b, n) / mp.factorial(n) * mp.exp(-V * (n + b - z)) / (n + b - z), [1, mp.inf])
    return I1 + I2 + tail + 1 / (b - z)


if __name__ == "__main__":
    for b in ["0.3", "0.5", "0.8"]:
        b = mp.mpf(b)
        for z in [b + mp.mpf("0.1") + 1j, 1 + b / 4 + 3j, 1 + b / 2 + b / 4 + mp.mpf("0.5") * 1j, 1 + 3 * b / 4,
                  1 + b / 2 + mp.mpf("0.01") * 1j]:
            hc, hq = h_closed(z, b), h_quad(z, b)
            print(f"beta={b} z={mp.nstr(z, 6)}: closed={mp.nstr(hc, 14)} quad={mp.nstr(hq, 14)} |diff|={mp.nstr(abs(hc - hq), 3)}")

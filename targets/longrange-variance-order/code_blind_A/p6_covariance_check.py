"""Evidence for P6 (d = 3): K = q * q~ with q(x) = (1 + |x|^2)^(-beta/2), 3/2 < beta < 5/2, satisfies
K(x) |x|^(2 beta - 3) -> c_{3,beta} = int |e + w|^(-beta) |w|^(-beta) dw.

Radial reduction in d = 3: for radial f, g,
  int f(|y|) g(|y - x|) dy = 2 pi int_0^oo s^2 f(s) int_{-1}^{1} g(sqrt(s^2 + r^2 - 2 s r t)) dt ds,  r = |x|,
and for g(u) = (1 + u^2)^(-beta/2) or u^(-beta) the t-integral is explicit (substitute v = s^2 + r^2 - 2 s r t).
The constant is compared with the Riesz composition formula
  c_{d,beta} = pi^(d/2) Gamma((d - beta)/2)^2 Gamma(beta - d/2) / (Gamma(beta/2)^2 Gamma(d - beta)).
Run: nice -n 10 python3 -B p6_covariance_check.py
"""
import mpmath as mp

mp.mp.dps = 30
D = 3


def c_closed(beta):
    b = mp.mpf(beta)
    return mp.pi ** (D / 2) * mp.gamma((D - b) / 2) ** 2 * mp.gamma(b - D / 2) / (mp.gamma(b / 2) ** 2 * mp.gamma(D - b))


def c_direct(beta):
    b = mp.mpf(beta)
    e = 2 - b
    f = lambda s: s ** (1 - b) * ((s + 1) ** e - abs(s - 1) ** e)
    return mp.pi / (1 - b / 2) * mp.quad(f, [0, 1, 2, mp.inf])


def K(r, beta):
    b = mp.mpf(beta)
    r = mp.mpf(r)
    e = 1 - b / 2
    f = lambda s: s * (1 + s * s) ** (-b / 2) * ((1 + (s + r) ** 2) ** e - (1 + (s - r) ** 2) ** e)
    return mp.pi / (r * e) * mp.quad(f, [0, r / 2, r, 2 * r, 10 * r, mp.inf])


def K0(beta):
    b = mp.mpf(beta)
    return 4 * mp.pi * mp.quad(lambda s: s * s * (1 + s * s) ** (-b), [0, 1, mp.inf])


if __name__ == "__main__":
    for beta in (1.6, 1.8, 2.2, 2.4):
        cc, cd = c_closed(beta), c_direct(beta)
        print(f"beta={beta}  alpha=2beta-3={2*beta-3:.1f}  c_closed={mp.nstr(cc, 12)}  c_direct={mp.nstr(cd, 12)}  K(0)={mp.nstr(K0(beta), 8)}")
        for r in (10, 100, 1000, 10000):
            ratio = K(r, beta) * mp.mpf(r) ** (2 * beta - D) / cc
            print(f"    r={r:>6}  K(r) r^(2beta-3) / c = {mp.nstr(ratio, 10)}")

"""Constants of Section 9 and Proposition 1.10 (version 2 of the paper), with numerical checks (evidence only).

Single-threaded; runs in a few seconds:  python3 constants_v2.py

Notation of Section 9: for 1/2 < alpha <= 1,
  p(x) = int_0^x (1+t^2)^(-alpha) dt,  q(x) = int_0^x p,  m = p(oo) = (sqrt(pi)/2) Gamma(alpha-1/2)/Gamma(alpha),
  Upsilon(x) = (1+x^2)^alpha - 1,  b(x) = 2 m^2/(p(x)^2 x),  A1 = 1/(2 q(1)),
  sigma = alpha 2^alpha A1 + int_1^oo Upsilon''(x) b(x) dx   (finite for alpha < 1),
  C(alpha) = 2 m sqrt(2 sigma)  (uniform constant),  C(alpha)/2 = m sqrt(2 sigma)  (non-uniform constant).
"""
import mpmath as mp
import numpy as np
from scipy.special import betainc, beta as Beta

mp.mp.dps = 30
half = mp.mpf(1) / 2


def consts(a, check=False):
    a = mp.mpf(a)
    m = mp.sqrt(mp.pi) / 2 * mp.gamma(a - half) / mp.gamma(a)
    # p(x) = m * I_u(1/2, a-1/2), u = x^2/(1+x^2) (substitution u = t^2/(1+t^2)); complementary form for large x
    p = lambda x: m * (1 - mp.betainc(a - half, half, 0, 1 / (1 + x * x), regularized=True))
    q1 = mp.quad(lambda t: (1 - t) * (1 + t * t) ** (-a), [0, 1])      # q(1) = int_0^1 (1-t) p'(t) dt
    A1 = 1 / (2 * q1)
    b = lambda x: 2 * m ** 2 / (p(x) ** 2 * x)
    Ups2 = lambda x: 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)
    integral = mp.quad(lambda y: Ups2(mp.e ** y) * b(mp.e ** y) * mp.e ** y, [0, 1, 3, 10, 30, 100, 300])
    # tail beyond X = e^300: Upsilon'' <= 2a x^(2a-2), b <= 2 m^2/(p(X)^2 x) -> int_X^oo <= 2a (2m^2/p(X)^2) X^(2a-2)/(2-2a)
    X = mp.e ** 300
    tail = 2 * a * (2 * m ** 2 / p(X) ** 2) * X ** (2 * a - 2) / (2 - 2 * a)
    sigma = a * 2 ** a * A1 + integral
    out = dict(m=m, p1=p(1), q1=q1, A1=A1, B1=b(mp.mpf(1)), integral=integral, tail=tail, sigma=sigma,
               s_opt=mp.sqrt(2 * sigma), C=2 * m * mp.sqrt(2 * sigma), nonunif=m * mp.sqrt(2 * sigma))
    if check:   # cross-checks: p by plain quadrature, m by the Beta function
        out["p1_quad"] = mp.quad(lambda t: (1 + t * t) ** (-a), [0, 1])
        out["m_beta"] = half * mp.beta(half, a - half)
    return out


def sigma_upper(a=0.75):
    """Upper bound for sigma and C at alpha = a by monotone Riemann sums (float64 with explicit margins)."""
    m = 0.5 * Beta(0.5, a - 0.5)
    p = lambda x: m * (1 - betainc(a - 0.5, 0.5, 1 / (1 + x * x)))     # complementary form, no cancellation
    N = 2_000_000
    t = np.linspace(0, 1, N + 1)
    f = (1 - t) * (1 + t * t) ** (-a)                                   # decreasing on [0, 1]
    assert np.all(np.diff(f) <= 0)
    q1_low = np.sum(f[1:]) / N * (1 - 1e-12)                            # right sum: lower bound for q(1)
    A1_up = 1 / (2 * q1_low)
    X, K = 1e16, 4_000_000
    x = np.geomspace(1.0, X, K + 1)
    h = 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x) * 2 * m * m / ((p(x) * (1 - 1e-9)) ** 2 * x)
    assert np.all(np.diff(h) <= 1e-15 * h[:-1])                         # Upsilon'' b decreasing: left sum is an upper bound
    I_up = np.sum(h[:-1] * np.diff(x))
    tail = (2 * m * m / (p(X) * (1 - 1e-9)) ** 2) * 2 * a * X ** (2 * a - 2) / (2 - 2 * a)
    s_up = a * 2 ** a * A1_up + I_up + tail
    return s_up, 2 * m * np.sqrt(2 * s_up)


def main():
    print("Section 9, Route 1 (functional Phi_{alpha,s}, phi'' = (1+r^2/s^2)^(-alpha)):")
    d = consts(mp.mpf(3) / 4, check=True)
    for k in ["m", "m_beta", "p1", "p1_quad", "q1", "A1", "B1", "integral", "tail", "sigma", "s_opt", "C", "nonunif"]:
        print(f"  alpha=3/4  {k:9s} = {mp.nstr(d[k], 15)}")
    s_up, C_up = sigma_upper(0.75)
    print(f"  alpha=3/4  monotone Riemann sums: sigma <= {s_up:.9f}, C <= {C_up:.6f}, C/2 <= {C_up/2:.6f}")
    f = lambda al: consts(al)["C"]
    mp.mp.dps = 15
    lo, hi = mp.mpf("0.80"), mp.mpf("0.88")
    for _ in range(25):
        x1, x2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(x1) < f(x2):
            hi = x2
        else:
            lo = x1
    ao = (lo + hi) / 2
    print(f"  optimum alpha = {mp.nstr(ao, 8)}, C = {mp.nstr(f(ao), 10)};  alpha = 0.8407: C = {mp.nstr(f('0.8407'), 10)}")
    s_up2, C_up2 = sigma_upper(0.8407)
    print(f"  alpha=0.8407  monotone Riemann sums: sigma <= {s_up2:.9f}, C <= {C_up2:.6f}, C/2 <= {C_up2/2:.6f}")
    assert C_up2 < 24.19 and C_up2 / 2 < 12.091
    mp.mp.dps = 30
    m1 = mp.sqrt(mp.pi) / 2 * mp.gamma(half) / mp.gamma(1)
    print(f"  alpha = 1: m = {mp.nstr(m1, 12)} (= pi/2 = {mp.nstr(mp.pi/2, 12)})")
    assert d["C"] < mp.mpf("27.09") and d["nonunif"] < mp.mpf("13.543") and C_up < 27.09
    assert d["B1"] > d["A1"]

    print("\nSection 9, Route 2 (functional of Section 3) and Remark 10.3:")
    c1 = mp.pi / 4 - mp.log(2) / 2
    c2 = 1 / (2 * c1)
    print(f"  pi sqrt6 = {mp.nstr(mp.pi*mp.sqrt(6), 10)}, pi sqrt6/2 = {mp.nstr(mp.pi*mp.sqrt(6)/2, 10)}, "
          f"2 sqrt6 = {mp.nstr(2*mp.sqrt(6), 10)}")
    print(f"  crude L2 bound 8 + c2 = {mp.nstr(8 + c2, 10)};  S = 16 + 2 c2 = {mp.nstr(16 + 2*c2, 10)};  "
          f"(pi/2)(17 + 2 c2) = {mp.nstr(mp.pi/2*(17 + 2*c2), 10)};  7 pi/2 = {mp.nstr(7*mp.pi/2, 10)}")
    # Lemma 9.10 (pointwise inequality r^2 <= 2 phi(r) + (4/pi^2)(r arctan r)^2): gamma(r) > 0 for r > 0
    gam = lambda r: (mp.atan(r) - r) + 4 / mp.pi ** 2 * r * mp.atan(r) * (mp.atan(r) + r / (1 + r * r))
    rs = [mp.mpf(10) ** (k / 50) for k in range(-200, 301)]
    print(f"  min gamma(r)/min(r^3, 1) over r in [1e-4, 1e6] (grid) = "
          f"{mp.nstr(min(gam(r)/min(r**3, 1) for r in rs), 8)}")
    print(f"  sqrt(1+1.43^2) = {mp.nstr(mp.sqrt(1 + mp.mpf('1.43')**2), 8)} < 1/(pi/2-1) = {mp.nstr(1/(mp.pi/2-1), 8)}")
    dl = 1 / mp.mpf("1.43")
    G = mp.pi / 2 - dl - 2 / mp.pi * (1 + dl ** 2 / (1 + dl ** 2))
    print(f"  G(1/1.43) = {mp.nstr(G, 8)} > 0")
    phi = lambda r: r * mp.atan(r) - mp.log(1 + r * r) / 2
    Fmin = min(2 * phi(r) + 4 / mp.pi ** 2 * (r * mp.atan(r)) ** 2 - r * r for r in rs)
    print(f"  min over the grid of 2 phi(r) + (4/pi^2)(r arctan r)^2 - r^2 = {mp.nstr(Fmin, 6)} (>= 0)")

    print("\nRemark 10.2: the configuration u = H 1_E, ell phi(H) = 1/2, versus int (u arctan u)^2 <= pi^2/2:")
    for ell in [mp.mpf(1) / 25, mp.mpf("0.03"), mp.mpf("0.01"), mp.mpf("0.001")]:
        H = mp.findroot(lambda h: ell * phi(h) - half, 1 / (mp.pi * ell) + 1)
        lowb = mp.atan(1 / (mp.pi * ell)) ** 2 / (mp.pi ** 2 * ell)
        print(f"  ell = {mp.nstr(ell, 4):6s}: H = {mp.nstr(H, 6):9s} int v^2 = {mp.nstr(ell*H**2*mp.atan(H)**2, 6):9s} "
              f">= {mp.nstr(lowb, 6)} > pi^2/2 = {mp.nstr(mp.pi**2/2, 6)}: {lowb > mp.pi**2/2}")
    eps = mp.findroot(lambda e: e * mp.log(1 / e) - mp.mpf(1) / 25, (mp.mpf("0.001"), mp.mpf("0.02")),
                      solver="bisect")
    print(f"  ell = eps log(1/eps) <= 1/25 for eps <= {mp.nstr(eps, 6)}")

    print("\nProposition 1.10: n = floor(3/(2 beta^2)), rho_min = 1/(sqrt2 sin(pi/(2n))):")
    print(f"  3/(sqrt2 pi) = {mp.nstr(3/(mp.sqrt(2)*mp.pi), 10)}, sqrt2/pi = {mp.nstr(mp.sqrt(2)/mp.pi, 10)}")
    worst = mp.inf
    for k in range(1, 4001):
        beta = mp.sqrt(3) / 2 * k / 4000
        n = int(mp.floor(3 / (2 * beta ** 2)))
        rho = 1 / (mp.sqrt(2) * mp.sin(mp.pi / (2 * n)))
        worst = min(worst, rho - (mp.mpf("0.675") / beta ** 2 - mp.mpf("0.451")))
        # dual norm of psi_j: (2/n)^(1/2) max_x (x|cos a| + (1-x^2)|sin a|) >= (3/(2n))^(1/2)
    print(f"  min over a beta-grid of rho_min - (0.675 beta^-2 - 0.451) = {mp.nstr(worst, 6)} (>= 0)")
    xs = np.linspace(0, 1, 20001)[:, None]
    als = np.linspace(0, np.pi, 7201)[None, :]
    amin = np.min(np.max(xs * np.abs(np.cos(als)) + (1 - xs * xs) * np.abs(np.sin(als)), axis=0))
    print(f"  min_alpha max_x (x|cos alpha| + (1-x^2)|sin alpha|) on grids = {amin:.8f} (sqrt3/2 = "
          f"{np.sqrt(3)/2:.8f})")
    print("all checks passed")


if __name__ == "__main__":
    main()

"""Paper audit 1 (version 2): independent recomputation of the constants of Section 9 and of the numbers in
Lemma 9.10, Theorem 1.9, Proposition 1.10 and Remarks 10.2, 10.3, 10.6.  Evidence for the audit only.

Single-threaded:  OMP_NUM_THREADS=1 python3 constants_audit1_v2.py      (output: constants_audit1_v2_output.txt)

Route (deliberately different from code/constants_v2.py, which uses the incomplete beta function):
  * p_alpha(x) = int_0^x (1+t^2)^(-alpha) dt is computed WITHOUT special functions: p(1) by Gauss-Legendre, and for x >= 1
    by cumulative Gauss-Legendre (10 nodes per cell) in the variable y = log x on the same grid that is used for sigma;
  * sigma_alpha = alpha 2^alpha A_alpha + int_1^oo Psi''(x) b(x) dx is written as int_0^oo g(y) dy with
    g(y) = Psi''(e^y) * 2 m^2 / p(e^y)^2 = (Psi'' b)(x) * x, which is DECREASING in y (Psi'' and 1/p^2 are decreasing), so the
    LEFT Riemann sum in y is an upper bound; p is shrunk by a relative 1e-11 and q(1) by 1e-12 as margins for rounding;
  * the tail x > X is bounded by Psi''(x) <= 2 alpha x^(2alpha-2) and b(x) <= 2 m^2/(p(X)^2 x), as in the paper;
  * high-precision reference values with mpmath (p by direct quadrature, not by betainc).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import math
import numpy as np
import mpmath as mp

GL_X, GL_W = np.polynomial.legendre.leggauss(10)


def m_alpha(a):
    return math.sqrt(math.pi) * math.exp(math.lgamma(a - 0.5) - math.lgamma(a)) / 2


def gl_integral(f, lo, hi, n=2000):
    """Composite 10-point Gauss-Legendre on [lo, hi] with n cells (float64)."""
    e = np.linspace(lo, hi, n + 1)
    c, h = (e[:-1] + e[1:]) / 2, (e[1:] - e[:-1]) / 2
    pts = c[:, None] + h[:, None] * GL_X[None, :]
    return float(np.sum(h[:, None] * GL_W[None, :] * f(pts)))


def sigma_upper(a, Y=40.0, N=4_000_000):
    """Rigorous-in-spirit (float64 with margins) upper bound for sigma_alpha; also a trapezoid estimate."""
    m = m_alpha(a)
    p1 = gl_integral(lambda t: (1 + t * t) ** (-a), 0.0, 1.0)
    q1 = gl_integral(lambda t: (1 - t) * (1 + t * t) ** (-a), 0.0, 1.0)
    A_up = 1 / (2 * q1 * (1 - 1e-12))
    y = np.linspace(0.0, Y, N + 1)
    dy = Y / N
    # cumulative p on the y-grid: increments int_{y_i}^{y_{i+1}} (1+e^{2z})^{-a} e^z dz by 10-point Gauss-Legendre
    inc = np.empty(N)
    for s in range(0, N, 250_000):
        c = (y[s:min(s + 250_000, N)] + y[s + 1:min(s + 250_000, N) + 1]) / 2
        z = c[:, None] + (dy / 2) * GL_X[None, :]
        inc[s:s + len(c)] = (dy / 2) * np.sum(GL_W[None, :] * np.exp(z) * (1 + np.exp(2 * z)) ** (-a), axis=1)
    p = np.concatenate([[p1], p1 + np.cumsum(inc)])
    p_low = p * (1 - 1e-11)
    x = np.exp(y)
    psi2 = 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)
    g = psi2 * 2 * m * m / p_low ** 2
    dec = bool(np.all(np.diff(g) <= 0))
    left = float(np.sum(g[:-1]) * dy)
    trap = float((np.sum(g) - (g[0] + g[-1]) / 2) * dy)
    X = math.exp(Y)
    tail = (2 * m * m / p_low[-1] ** 2) * 2 * a * X ** (2 * a - 2) / (2 - 2 * a)
    base = a * 2 ** a * A_up
    s_up = base + left + tail
    s_est = a * 2 ** a / (2 * q1) + trap + tail
    pinf_err = abs(p[-1] + quad_tail(a, X) - m)          # consistency: p(X) + int_X^oo = m
    return dict(m=m, p1=p1, q1=q1, dec=dec, left=left, trap=trap, tail=tail, s_up=s_up, s_est=s_est,
                C_up=2 * m * math.sqrt(2 * s_up), C_est=2 * m * math.sqrt(2 * s_est), pinf_err=pinf_err)


def quad_tail(a, X):
    """int_X^oo (1+t^2)^(-a) dt by the convergent binomial series (X large)."""
    s, k, coef = 0.0, 0, 1.0
    while True:
        term = coef * X ** (1 - 2 * a - 2 * k) / (2 * a + 2 * k - 1)
        s += term
        if abs(term) < 1e-30:
            return s
        coef *= -(a + k) / (k + 1)
        k += 1


def mp_constants(a):
    a = mp.mpf(a)
    m = mp.sqrt(mp.pi) / 2 * mp.gamma(a - mp.mpf(1) / 2) / mp.gamma(a)
    p = lambda x: mp.quad(lambda t: (1 + t * t) ** (-a), [0, 1, x]) if x > 1 else mp.quad(lambda t: (1 + t * t) ** (-a), [0, x])
    q1 = mp.quad(lambda t: (1 - t) * (1 + t * t) ** (-a), [0, 1])
    A = 1 / (2 * q1)
    # tail of p for large x by the binomial series, to avoid long quadratures
    def p_big(x):
        s, k, coef = mp.mpf(0), 0, mp.mpf(1)
        while True:
            term = coef * x ** (1 - 2 * a - 2 * k) / (2 * a + 2 * k - 1)
            s += term
            if abs(term) < mp.mpf(10) ** (-40):
                return m - s
            coef *= -(a + k) / (k + 1)
            k += 1
    pp = lambda x: p(x) if x < 4 else p_big(x)
    psi2 = lambda x: 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)
    g = lambda yy: psi2(mp.e ** yy) * 2 * m ** 2 / pp(mp.e ** yy) ** 2
    integral = mp.quad(g, [0, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, mp.inf])
    sigma = a * 2 ** a * A + integral
    return dict(m=m, p1=pp(mp.mpf(1)), q1=q1, A=A, integral=integral, sigma=sigma,
                C=2 * m * mp.sqrt(2 * sigma), half=m * mp.sqrt(2 * sigma))


def main():
    mp.mp.dps = 25
    print("== Section 9.3: high-precision values (mpmath; p by direct quadrature and binomial series) ==")
    ref = {}
    for a in ["0.75", "0.8407"]:
        d = mp_constants(a)
        ref[a] = d
        print(f"alpha={a}: m={mp.nstr(d['m'], 12)} p(1)={mp.nstr(d['p1'], 12)} q(1)={mp.nstr(d['q1'], 12)} "
              f"A={mp.nstr(d['A'], 12)} int={mp.nstr(d['integral'], 12)} sigma={mp.nstr(d['sigma'], 12)} "
              f"2m(2sigma)^1/2={mp.nstr(d['C'], 12)} m(2sigma)^1/2={mp.nstr(d['half'], 12)}")
    print("\n== Section 9.3: upper bounds by left Riemann sums in y = log x (float64, margins), Y = 40, N = 4e6 ==")
    for a in [0.75, 0.8407]:
        r = sigma_upper(a)
        print(f"alpha={a}: g decreasing on grid: {r['dec']}; p(X)+tail-m = {r['pinf_err']:.2e}; tail = {r['tail']:.2e}")
        print(f"   sigma_up = {r['s_up']:.9f} (trapezoid estimate {r['s_est']:.9f});  C_up = {r['C_up']:.7f}, "
              f"C_up/2 = {r['C_up']/2:.7f}  (trapezoid C = {r['C_est']:.7f})")
    print("   targets: alpha=3/4: sigma < 13.3377, C < 27.085, C/2 < 13.543;  alpha=0.8407: C < 24.1815 (< 24.19), C/2 < 12.091")

    print("\n== Optimal alpha (golden section on the mpmath value, 12 digits) ==")
    mp.mp.dps = 15
    f = lambda al: mp_constants(al)["C"]
    lo, hi = mp.mpf("0.82"), mp.mpf("0.86")
    gr = (mp.sqrt(5) - 1) / 2
    x1, x2 = hi - gr * (hi - lo), lo + gr * (hi - lo)
    f1, f2 = f(x1), f(x2)
    for _ in range(20):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - gr * (hi - lo)
            f1 = f(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + gr * (hi - lo)
            f2 = f(x2)
    print(f"   alpha_opt ~ {mp.nstr((lo+hi)/2, 8)}, C_min ~ {mp.nstr(min(f1, f2), 10)}")
    mp.mp.dps = 30

    print("\n== Theorem 1.9 / Lemma 9.10 / Corollary 9.11 ==")
    print(f"   pi sqrt6 = {mp.nstr(mp.pi*mp.sqrt(6), 12)} (< 7.70);  pi sqrt6/2 = {mp.nstr(mp.pi*mp.sqrt(6)/2, 12)} (< 3.848)")
    print(f"   min_c (pi/2)(c + 6/c) at c = sqrt6: {mp.nstr(mp.pi/2*(2*mp.sqrt(6)), 12)}")
    q = mp.sqrt(1 + mp.mpf("1.43") ** 2)
    print(f"   sqrt(1+1.43^2) = {mp.nstr(q, 10)} <= 1.745 < 1/(pi/2-1) = {mp.nstr(1/(mp.pi/2-1), 10)}")
    dl = 1 / mp.mpf("1.43")
    Gd = lambda d: mp.pi / 2 - d - 2 / mp.pi * (1 + d * d / (1 + d * d))
    print(f"   G(1/1.43) = {mp.nstr(Gd(dl), 10)};  G'(d) = -1 - (4/pi) d/(1+d^2)^2 < 0")
    # gamma(r) > 0 and E(r) >= 0 on a dense grid with 30 digits (the analytic proof covers all r > 0)
    gam = lambda r: (mp.atan(r) - r) + 4 / mp.pi ** 2 * r * mp.atan(r) * (mp.atan(r) + r / (1 + r * r))
    E = lambda r: 2 * (r * mp.atan(r) - mp.log(1 + r * r) / 2) + 4 / mp.pi ** 2 * (r * mp.atan(r)) ** 2 - r * r
    rs = [mp.mpf(10) ** (mp.mpf(k) / 200) for k in range(-1200, 1601)]
    print(f"   min gamma(r)/min(r^3,1) on 2801 log-spaced r in [1e-6, 1e8] = {mp.nstr(min(gam(r)/min(r**3, 1) for r in rs), 8)}")
    print(f"   min E(r)/min(r^4,r^2) on the same grid = {mp.nstr(min(E(r)/min(r**4, r**2) for r in rs), 8)}"
          f"  (E(r) ~ (4/pi^2 - 1/6) r^4 = {mp.nstr(4/mp.pi**2 - mp.mpf(1)/6, 6)} r^4 as r -> 0)")
    # case (i) bound: factor (4/pi^2)(1+1/q)^2 - 1 at q = 1.745
    print(f"   case (i) factor (4/pi^2)(1+1/1.745)^2 - 1 = {mp.nstr(4/mp.pi**2*(1+1/mp.mpf('1.745'))**2 - 1, 8)} > 0")
    # case (ii) algebra: gamma at a = pi/2 - d equals the displayed expression
    for d in [mp.mpf("0.1"), mp.mpf("0.5"), dl]:
        r = 1 / d
        A_ = mp.pi / 2 - d
        lhs = (A_ - r) + 4 / mp.pi ** 2 * r * A_ * (A_ + r / (1 + r * r))
        rhs = mp.pi / 2 - d - 2 / mp.pi * (1 + d * d / (1 + d * d)) + 4 / mp.pi ** 2 * d ** 3 / (1 + d * d)
        print(f"   case (ii) algebra at delta={mp.nstr(d, 6)}: difference {mp.nstr(lhs - rhs, 3)}")

    print("\n== Remark 10.2 (new sentences) ==")
    phi = lambda r: r * mp.atan(r) - mp.log(1 + r * r) / 2
    ell = mp.mpf(1) / 25
    lowb = mp.atan(1 / (mp.pi * ell)) ** 2 / (mp.pi ** 2 * ell)
    H = mp.findroot(lambda h: ell * phi(h) - mp.mpf(1) / 2, 10)
    print(f"   ell=1/25: arctan^2(1/(pi ell))/(pi^2 ell) = {mp.nstr(lowb, 8)} (> 5.29 > pi^2/2 = {mp.nstr(mp.pi**2/2, 6)});"
          f" exact ell(H arctan H)^2 = {mp.nstr(ell*(H*mp.atan(H))**2, 8)}, H = {mp.nstr(H, 8)} >= 1/(pi ell) = {mp.nstr(1/(mp.pi*ell), 8)}")
    for e in [mp.mpf("0.008"), mp.mpf("0.0001")]:
        print(f"   eps={mp.nstr(e, 4)}: ell = eps log(1/eps) = {mp.nstr(e*mp.log(1/e), 8)} (<= 1/25 = 0.04)")
    # monotonicity of the lower bound in ell
    vals = [mp.atan(1 / (mp.pi * l)) ** 2 / (mp.pi ** 2 * l) for l in [mp.mpf(k) / 1000 for k in range(1, 41)]]
    print(f"   lower bound decreasing in ell on [0.001, 0.04]: {all(vals[i] > vals[i+1] for i in range(len(vals)-1))}")

    print("\n== Remark 10.3 ==")
    c1 = mp.pi / 4 - mp.log(2) / 2
    c2 = 1 / (2 * c1)
    print(f"   c2 = {mp.nstr(c2, 10)}; 8 + c2 = {mp.nstr(8 + c2, 10)}; S = 16 + 2c2 = {mp.nstr(16 + 2*c2, 10)}; "
          f"(pi/2)(17 + 2c2) = {mp.nstr(mp.pi/2*(17 + 2*c2), 10)} (< 30.3); 7pi/2 = {mp.nstr(7*mp.pi/2, 10)} (< 11)")

    print("\n== Proposition 1.10 and Remark 10.6 ==")
    print(f"   3/(sqrt2 pi) = {mp.nstr(3/(mp.sqrt(2)*mp.pi), 10)} (> 0.675);  sqrt2/pi = {mp.nstr(mp.sqrt(2)/mp.pi, 10)} (< 0.451);"
          f"  2/sqrt5 = {mp.nstr(2/mp.sqrt(5), 8)} > sqrt3/2 = {mp.nstr(mp.sqrt(3)/2, 8)}")
    worst_low, worst_frame, worst_dual, worst_l2 = mp.inf, 0.0, mp.inf, mp.inf
    for k in range(1, 3001):
        beta = mp.sqrt(3) / 2 * k / 3000
        n = int(mp.floor(3 / (2 * beta ** 2)))
        worst_low = min(worst_low, mp.sqrt(2) * n / mp.pi - (mp.mpf("0.675") / beta ** 2 - mp.mpf("0.451")))
        worst_l2 = min(worst_l2, 4 * beta ** 2 / (3 - 2 * beta ** 2) - mp.mpf(2) / n)
    for n in [2, 3, 4, 5, 6, 10, 37, 100]:
        al = np.pi * np.arange(1, n + 1) / n
        U = np.stack([np.cos(al), np.sin(al)])
        worst_frame = max(worst_frame, float(np.max(np.abs(U @ U.T - n / 2 * np.eye(2)))))
        # exact dual norm of c0 + c1 z with real c: sup_{0<=x<=1} (|c0| x + |c1| (1 - x^2))
        xs = np.linspace(0, 1, 200001)
        for j in range(n):
            u, v = abs(np.cos(al[j])), abs(np.sin(al[j]))
            dual = np.sqrt(2 / n) * np.max(u * xs + v * (1 - xs * xs))
            worst_dual = min(worst_dual, dual - np.sqrt(3 / (2 * n)))
    print(f"   min over beta-grid of sqrt2 n/pi - (0.675 beta^-2 - 0.451) = {mp.nstr(worst_low, 6)} (>= 0)")
    print(f"   frame operator: max |U U^T - (n/2) I| over n in {{2,...,100}} = {worst_frame:.1e}")
    print(f"   min over n, j of (dual norm of psi_j) - (3/(2n))^(1/2) = {worst_dual:.2e} (>= 0 up to grid error)")
    print(f"   min over beta-grid of 4 beta^2/(3 - 2 beta^2) - 2/n = {mp.nstr(worst_l2, 6)} (> 0)")
    # Moebius test function: coefficients of sigma1 (xi + c z)/(1 + xi c z), c = sigma1 sigma2
    xi, s1, s2 = mp.mpf("0.37"), -1, 1
    c = s1 * s2
    h = lambda z: s1 * (xi + c * z) / (1 + xi * c * z)
    print(f"   Moebius check: h(0) = {mp.nstr(h(0), 8)} (sigma1 xi = {mp.nstr(s1*xi, 8)}), h'(0) = {mp.nstr(mp.diff(h, 0), 8)}"
          f" (sigma2(1-xi^2) = {mp.nstr(s2*(1-xi**2), 8)})")


if __name__ == "__main__":
    main()

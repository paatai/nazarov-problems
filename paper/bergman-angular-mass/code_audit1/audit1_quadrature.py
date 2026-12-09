"""Paper audit 1: floating-point checks (evidence only, not part of any proof).

(a) Phi_alpha(x) = (1-x)^alpha int_D |2(1 - z s)^(-2-alpha) - 1| dsigma(z), s = sqrt(x), by polar quadrature centred at
    z = 0 (Gauss-Legendre in r, periodic trapezoid in theta), a different scheme from code/c0_column_norm_check.py
    (centred at z = 1).  Compared with the values printed in Section 2.4 of main.tex.
(b) The four Cauchy-Schwarz integrals of Lemma 2.8 by the same quadrature, against the 2F1 closed forms
    (checks the cross term F(c, -beta/2) and the exponents).
(c) The degree-16 C00 witness of code/c00_lower_deg16_coeffs.txt:  ||p||_1 / ||Re p||_1, where the theta-integral of
    |Re p| is computed exactly for each r (zeros of the trigonometric polynomial by companion-matrix roots, then the
    antiderivative between consecutive zeros), and ||p||_1 by a periodic trapezoid rule; two radial rules.
Run:  python3 audit1_quadrature.py > audit1_quadrature.txt
"""
import numpy as np
import mpmath as mp


def phi_quad(alpha, x, nr=1200, nt=8192, f=None):
    s = np.sqrt(x)
    u, w = np.polynomial.legendre.leggauss(nr)
    r = 0.5 * (u + 1)
    wr = 0.5 * w
    th = (np.arange(nt) + 0.5) * 2 * np.pi / nt
    tot = 0.0
    for ri, wi in zip(r, wr):
        z = ri * np.exp(1j * th)
        val = f(z, s) if f is not None else np.abs(2 * (1 - z * s) ** (-2 - alpha) - 1)
        tot += wi * ri * val.mean() * 2 * np.pi
    return tot / np.pi


print("(a) Phi_alpha by polar quadrature centred at 0")
alpha = 1.14
paper = {0.5: 2.05809, 0.9: 2.29057, 0.95: 2.31772}
for x, pv in paper.items():
    v1 = (1 - x) ** alpha * phi_quad(alpha, x, 800, 4096)
    v2 = (1 - x) ** alpha * phi_quad(alpha, x, 1600, 16384)
    print("  alpha=1.14 x=%.2f: Phi = %.7f (grid 1) %.7f (grid 2); paper %.5f" % (x, v1, v2, pv))

print("(b) Cauchy-Schwarz integrals at x = 0.5, alpha = 1.14, beta = 3.1")
beta = 3.1
x = 0.5
c = 2 + alpha - beta / 2
h = beta / 2
F = lambda p, q: float(mp.hyp2f1(p, q, 2, x))
I1 = phi_quad(alpha, x, 800, 4096, f=lambda z, s: np.abs(2 * (1 - z * s) ** (-2 - alpha) - 1) ** 2 * np.abs(1 - z * s) ** beta)
I2 = phi_quad(alpha, x, 800, 4096, f=lambda z, s: np.abs(1 - z * s) ** (-beta))
print("  int |2K-1|^2 |1-zeta|^beta dsigma = %.10f ; 4F(c,c)-4F(c,-b/2)+F(-b/2,-b/2) = %.10f" %
      (I1, 4 * F(c, c) - 4 * F(c, -h) + F(-h, -h)))
print("  int |1-zeta|^-beta dsigma = %.10f ; F(b/2,b/2) = %.10f" % (I2, F(h, h)))
Ic = phi_quad(alpha, x, 800, 4096, f=lambda z, s: ((1 - z * s) ** (-2 - alpha) * np.abs(1 - z * s) ** beta).real)
print("  Re int (1-zeta)^(-2-alpha)|1-zeta|^beta dsigma = %.10f ; F(c,-b/2) = %.10f" % (Ic, F(c, -h)))

print("(c) C00 witness, degree 16")
co = np.loadtxt("../code/c00_lower_deg16_coeffs.txt", comments="#")
k = co[:, 0].astype(int)
cf = co[:, 1] + 1j * co[:, 2]
deg = k.max()
cvec = np.zeros(deg + 1, complex)
cvec[k] = cf
print("  coefficients read:", len(k), "degree", deg, " c_0 =", cvec[0])


def re_abs_theta_integral(r):
    """int_0^{2pi} |Re p(r e^{it})| dt exactly (up to root-finding accuracy)."""
    a = (cvec * r ** np.arange(deg + 1))
    # Re p = sum_k Re(a_k e^{ikt}) = (1/2) sum_k (a_k e^{ikt} + conj(a_k) e^{-ikt}); multiply by e^{i deg t}: polynomial in e^{it}
    poly = np.zeros(2 * deg + 1, complex)  # coefficient of w^(j) for j = 0..2deg, w = e^{it}
    for kk in range(deg + 1):
        poly[deg + kk] += a[kk] / 2
        poly[deg - kk] += np.conj(a[kk]) / 2
    roots = np.roots(poly[::-1])
    ts = np.sort(np.mod(np.angle(roots[np.abs(np.abs(roots) - 1) < 1e-7]), 2 * np.pi))
    kk = np.arange(1, deg + 1)

    def P(t):  # antiderivative of Re p(r e^{it}) (the constant term is 0)
        return np.sum((a[1:] * np.exp(1j * kk * t) / (1j * kk)).real)

    def val(t):
        return np.sum((a * np.exp(1j * np.arange(deg + 1) * t)).real)

    if len(ts) == 0:
        return abs(P(2 * np.pi) - P(0))
    pts = np.concatenate([ts, [ts[0] + 2 * np.pi]])
    tot = 0.0
    for t0, t1 in zip(pts[:-1], pts[1:]):
        tot += abs(P(t1) - P(t0))
    return tot


def abs_theta_integral(r, nt=1 << 14):
    t = (np.arange(nt) + 0.5) * 2 * np.pi / nt
    z = r * np.exp(1j * t)
    return np.abs(np.polyval(cvec[::-1], z)).mean() * 2 * np.pi


for nr in (400, 1200):
    u, w = np.polynomial.legendre.leggauss(nr)
    r = 0.5 * (u + 1)
    wr = 0.5 * w
    num = sum(wi * ri * abs_theta_integral(ri) for ri, wi in zip(r, wr))
    den = sum(wi * ri * re_abs_theta_integral(ri) for ri, wi in zip(r, wr))
    print("  nr=%d: ||p||_1 = %.10f, ||Re p||_1 = %.10f, ratio = %.7f" % (nr, num, den, num / den))

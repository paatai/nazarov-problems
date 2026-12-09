"""Non-rigorous quadrature of the exact column norm of the C0 kernel 2K_alpha - 1 (evidence only):
    Phi(x) = (1-x)^alpha int_D |2(1 - z s)^{-2-alpha} - 1| dA(z)/pi,   s = sqrt(x),
compared with the crude majorant h(x) = 2G(x) + (1-x)^alpha, the Cauchy-Schwarz majorant B(x) (beta = 3.1)
used in r3_c0_exact_kernel.py, and the limit 2G(1) = 2 Gamma(alpha)/Gamma(1+alpha/2)^2.
Run:  OMP_NUM_THREADS=2 nice -n 10 python3 phi_quadrature_check.py > phi_quadrature_check.out
"""
import numpy as np
from scipy.special import hyp2f1, gamma


def phi(a, x, nr=800, nt=1600):
    s = np.sqrt(x)
    t, wt = np.polynomial.legendre.leggauss(nr)
    t = 0.5 * (t + 1); wt = 0.5 * wt
    r = 1 - (1 - t) ** 3; wr = wt * 3 * (1 - t) ** 2          # grading towards r = 1
    u, wu = np.polynomial.legendre.leggauss(nt)
    u = 0.5 * (u + 1); wu = 0.5 * wu
    th = np.pi * u ** 2; wth = wu * 2 * np.pi * u             # grading towards theta = 0, symmetric in theta
    R, TH = np.meshgrid(r, th, indexing="ij")
    Z = R * np.exp(1j * TH)
    val = 2 * np.sum(np.abs(2 * (1 - Z * s) ** (-2 - a) - 1) * R * wr[:, None] * wth[None, :]) / np.pi
    return (1 - x) ** a * val


def B(a, b, x):
    c = 2 + a - b / 2
    A = hyp2f1(b / 2, b / 2, 2, x)
    T = 4 * hyp2f1(c, c, 2, x) - 4 * hyp2f1(c, -b / 2, 2, x) + hyp2f1(-b / 2, -b / 2, 2, x)
    return (1 - x) ** a * np.sqrt(A * T)


for a in [1.0, 1.14]:
    lim = 2 * gamma(a) / gamma(1 + a / 2) ** 2
    print("alpha = %.2f   2G(1) = %.6f" % (a, lim))
    for x in [0.0, 0.2, 0.4, 0.6, 0.8, 0.9, 0.95, 0.98]:
        h = 2 * hyp2f1(1 - a / 2, 1 - a / 2, 2, x) + (1 - x) ** a
        print("  x=%.2f  Phi=%.5f  B(beta=3.1)=%.5f  crude h=%.5f" % (x, phi(a, x), B(a, 3.1, x), h))

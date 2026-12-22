# Consistency check of Fact 3 (vi) for m = 2: field with uniform spectral density on the unit disc, F and F^t with correlation t, tau^2 = 1 - t^2.
# Printed: tau * integral over |u| <= 1 of hat I_t(u) du,
#   hat I_t(u) = density of (F(0), grad F(0), F^t(u), grad F^t(u)) at (l,0,l,0) * E[ |det D^2 F(0)| |det D^2 F^t(u)| | this condition ].
# If this stays bounded as tau -> 0, then the integral over t in (0,1) is finite, because 1/tau is integrable in t.
# The conditional mean is a Monte Carlo mean (20000 samples for each of the 70 values of |u|).
import numpy as np
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(1)
nr, na = 40, 64                      # quadrature on the disc
xr, wr = leggauss(nr)
r_ = (xr + 1) / 2
wr = wr / 2
th = 2 * np.pi * (np.arange(na) + .5) / na
W = np.array([(a * np.cos(t), a * np.sin(t)) for a in r_ for t in th])
wt = np.array([wa * a * 2 * np.pi / na for a, wa in zip(r_, wr) for t in th]) / np.pi


def vec(x):                          # F, F1, F2, F11, F12, F22 at x
    e = np.exp(1j * (W @ x))
    w1, w2 = W.T
    return np.array([e, 1j * w1 * e, 1j * w2 * e, -w1 * w1 * e, -w1 * w2 * e, -w2 * w2 * e])


def cov(x, y):
    return np.real((vec(x) * wt) @ vec(y).conj().T)


def integrand(delta, tau, l, n=20000):
    t = np.sqrt(1 - tau * tau)
    x = np.zeros(2)
    y = np.array([delta, 0.])
    C = np.block([[cov(x, x), t * cov(x, y)], [t * cov(y, x), cov(y, y)]])
    c = [0, 1, 2, 6, 7, 8]
    h = [3, 4, 5, 9, 10, 11]
    u = np.array([l, 0, 0, l, 0, 0.])
    Cc, Ch, Cx = C[np.ix_(c, c)], C[np.ix_(h, h)], C[np.ix_(h, c)]
    s, ld = np.linalg.slogdet(Cc)
    sol = np.linalg.solve(Cc, u)
    p = np.exp(-ld / 2 - u @ sol / 2) / (2 * np.pi) ** 3
    S = Ch - Cx @ np.linalg.solve(Cc, Cx.T)
    e, V = np.linalg.eigh((S + S.T) / 2)
    Z = Cx @ sol + rng.standard_normal((n, 6)) @ (V * np.sqrt(np.maximum(e, 0))).T
    return p * np.mean(np.abs(Z[:, 0] * Z[:, 2] - Z[:, 1] ** 2) * np.abs(Z[:, 3] * Z[:, 5] - Z[:, 4] ** 2))


for l in (0., 1.):
    for tau in (.3, .1, .03, .01, .003):
        t = np.linspace(np.log(tau / 30), 0, 70)
        d = np.exp(t)
        v = np.array([integrand(a, tau, l) for a in d])
        I = np.trapezoid(v * d * d, t) * 2 * np.pi
        print('level %g  tau %-6g  tau*integral %.4f   max of integrand*(|u|+tau)^3 %.3f' % (l, tau, tau * I, np.max(v * (d + tau) ** 3)), flush=True)

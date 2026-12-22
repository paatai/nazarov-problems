# Curated by Paata Ivanisvili
# Independent check of the multiplier of the lowered kernel by quadrature on the cylinder.
#   M(t,c) = 2R^{1-H} sinh(Ht) - 2 sinh t - kappa[-2 sinh t + 2R^{2-H} sinh((H-1)t) - 2R^{1-H} sinh((H-2)t)],
#   R = 2cosh t - 2c, kappa = (d-2s+2)/d, beta = dM/dt (closed form below).
#   claim: beta^_l(tau) = 2 tau pi^{d/2} Z Im(conj(G_0) G_{H-1}),  Z = c(H)(d-s+1)(X+(s-2)^2)/(2d).
import numpy as np, math, mpmath as mp
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma, eval_gegenbauer
xg, wg = leggauss(80)
def beta(t, c, s, d):
    H = (s + 1) / 2; k = (d - 2 * s + 2) / d
    R = 2 * np.cosh(t) - 2 * c; Rp = 2 * np.sinh(t)
    def term(e, a):   # d/dt [2 R^e sinh(a t)]
        return 2 * (e * R ** (e - 1) * Rp * np.sinh(a * t) + a * R ** e * np.cosh(a * t))
    return term(1 - H, H) - 2 * np.cosh(t) - k * (-2 * np.cosh(t) + term(2 - H, H - 1) - term(1 - H, H - 2))
def Gl(l, c, d):
    lam = (d - 2) / 2
    return eval_gegenbauer(l, lam, c) / eval_gegenbauer(l, lam, 1.0)
def quad(f, edges):
    tot = 0
    for a, b in zip(edges[:-1], edges[1:]):
        x = (b - a) / 2 * xg + (a + b) / 2; tot += np.sum(wg * f(x)) * (b - a) / 2
    return tot
def beta_l(t, l, s, d):
    Sd2 = 2 * math.pi ** ((d - 1) / 2) / gamma((d - 1) / 2)
    f = lambda ph: beta(t, np.cos(ph), s, d) * Gl(l, np.cos(ph), d) * np.sin(ph) ** (d - 2)
    a = min(abs(t), 1.0)
    ed = np.concatenate([a * np.array([0, .02, .1, .3, .6, 1.0]), np.linspace(a, math.pi, 9)[1:]])
    return Sd2 * quad(f, ed)
def hat(l, tau, s, d, T=40.0):
    ted = np.concatenate([[1e-9], np.geomspace(1e-4, 0.3, 12), np.linspace(0.3, 6, 20)[1:], np.linspace(6, T, 30)[1:]])
    return 2 * quad(lambda ts: np.array([beta_l(t, l, s, d) for t in ts]) * np.cos(tau * ts), ted)
def claim(l, tau, s, d):
    H = mp.mpf(s + 1) / 2; x = mp.mpf(l - 1) / 2; y = mp.mpf(l + d + 1) / 2; eta = mp.mpf(tau) / 2
    G = lambda u: mp.gamma(x + u + 1j * eta) / mp.gamma(y - u - 1j * eta)
    cH = mp.gamma(mp.mpf(d + 2) / 2 - H) / mp.gamma(H - 1)
    X = l * (l + d - 2) + tau ** 2
    Z = cH * (d - s + 1) * (X + (s - 2) ** 2) / (2 * d)
    return float(2 * tau * mp.pi ** (mp.mpf(d) / 2) * Z * mp.im(mp.conj(G(0)) * G(H - 1)))
if __name__ == "__main__":
    for (s, d, l, tau) in [(6.0, 12, 0, 0.5), (6.0, 12, 1, 1.5), (4.5, 9, 2, 0.8), (7.3, 16, 0, 1.2), (5.0, 11, 3, 2.0)]:
        a = hat(l, tau, s, d); b = claim(l, tau, s, d)
        print('s=%.2f d=%d l=%d tau=%.2f quadrature=%.6e closed form=%.6e ratio=%.6f' % (s, d, l, tau, a, b, a / b), flush=True)

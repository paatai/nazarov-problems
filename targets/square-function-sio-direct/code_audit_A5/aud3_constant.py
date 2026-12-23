# Curated by Paata Ivanisvili
# Hostile audit A5, evidence only: the constant in (1.1) for s near an integer n.
# Quotient Q = (Wolff energy) / (int S_nu^2 dnu + Lambda^2 nu(R^d)) for
#  (a) nu = length on the segment [0,1] (n = 1), s = 1 - eps, in R^d with any d >= 2 (all quantities depend on the segment only);
#  (b) nu = normalized Lebesgue measure on [0,1] in R (n = 0), s = eps;
#  (c) nu = normalized Lebesgue measure on [0,1] x [0,r] in R^2, r = exp(-1/eps), s = 1 + eps.
# Expected: eps * Q stays between two positive constants, so C(d,s,phi) >= c/dist(s,Z).
import numpy as np
from numpy.polynomial.legendre import leggauss
print('Curated by Paata Ivanisvili')
def f0(x): return np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-9)), 0.0)
def phi(r): return f0(2 - r) / (f0(2 - r) + f0(r - 1))
u = np.linspace(0, 2, 40001); g = u * phi(u); F1 = np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(u))])     # F1(a) = int_0^a u phi(u) du
f = phi(u); F0 = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(u))])
def G1(a): return np.interp(np.minimum(np.abs(a), 2), u, F1)
def G0(a): return np.interp(np.minimum(np.abs(a), 2), u, F0)
xg, wg = leggauss(80)
def pts01(K=40):                                   # nodes on (0,1/2), graded to 0
    P, Q = [], []
    for k in range(K):
        a, b = .5 * 2.0 ** (-k - 1), .5 * 2.0 ** (-k); P.append((a + b) / 2 + (b - a) / 2 * xg[::4]); Q.append((b - a) / 2 * wg[::4] / wg[::4].sum() * 2)
    return np.concatenate(P), np.concatenate(Q)
X, WX = pts01()
def interval(s):   # nu = Lebesgue measure on [0,1], order s < 1
    lt = np.linspace(-40, 40 / max(s, .05) * .2 + 6, 6001); h = lt[1] - lt[0]; t = np.exp(lt)
    wolff = S = 0.0
    for x, wx in zip(X, WX):
        th = (np.minimum(t, x) + np.minimum(t, 1 - x)) / t ** s
        wolff += wx * h * (th ** 2).sum()
        # tails: t < e^-40 : th = 2 t^(1-s); t > t_max: th = t^-s
        wolff += wx * (4 * t[0] ** (2 - 2 * s) / (2 - 2 * s) + t[-1] ** (-2 * s) / (2 * s))
        Rt = t ** (1 - s) * (G1(x / t) - G1((1 - x) / t)); S += wx * h * (Rt ** 2).sum()
    lam = max(((np.minimum(t, x) + np.minimum(t, 1 - x)) / t ** s).max() for x in (.5, .25, .01))
    return 2 * wolff, 2 * S, lam                   # symmetric: x in (0,1/2) counted twice
print('(a) segment, s = 1-eps:   eps    Wolff      int S^2    Lambda   eps*Q')
for e in (.4, .2, .1, .05, .025, .0125):
    w, S, L = interval(1 - e); print('                        %.4f  %9.4f  %8.4f  %7.4f  %7.4f' % (e, w, S, L, e * w / (S + L ** 2)))
print('(b) interval, s = eps:')
for e in (.4, .2, .1, .05, .025, .0125):
    w, S, L = interval(e); print('                        %.4f  %9.4f  %8.4f  %7.4f  %7.4f' % (e, w, S, L, e * w / (S + L ** 2)))
def strip(eps):    # normalized measure on [0,1]x[0,r]; product structure is lost for the radial phi, so integrate over the slices y_2
    s = 1 + eps; r = np.exp(-1 / eps); lt = np.linspace(np.log(r) - 8, 6, 500); h = lt[1] - lt[0]; t = np.exp(lt)
    y2, wy = (xg[::2] + 1) / 2 * r, wg[::2] / wg[::2].sum()
    ug, uw = (xg + 1), wg                          # variable for |y_1-x_1|/t in (0,2)
    wolff = S = 0.0; lam = 0.0
    kk = 26
    x1 = np.concatenate([.5 * np.exp(np.linspace(np.log(r) - 3, 0, kk))]); w1 = np.gradient(np.log(x1)) * x1; w1 = w1 / w1.sum() * .5
    x2 = (xg[::8] + 1) / 2 * r; w2 = wg[::8] / wg[::8].sum()
    for a, wa in zip(x1, w1):
        for b, wb in zip(x2, w2):
            d2 = (y2[None, :] - b) / t[:, None]    # (t, y2)
            m = np.zeros(len(t)); R1 = np.zeros(len(t)); R2 = np.zeros(len(t))
            for sg, len1 in ((-1, a), (1, 1 - a)):
                top = np.minimum(2, len1 / t)      # u1 in (0,top)
                U = top[:, None] * ug[None, :] / 2; dU = top[:, None] * uw[None, :] / 2
                rho = np.sqrt(U[:, :, None] ** 2 + d2[:, None, :] ** 2); ph = phi(rho) * dU[:, :, None] * wy[None, None, :]
                R1 += -sg * (U[:, :, None] * ph).sum((1, 2)); R2 += -(d2[:, None, :] * ph).sum((1, 2))
                half = np.sqrt(np.maximum(1 - d2 ** 2, 0)); m += (np.minimum(half, (len1 / t)[:, None]) * wy[None, :]).sum(1)
            th = m * t ** (1 - s); lam = max(lam, th.max()); wolff += 2 * wa * wb * h * (th ** 2).sum(); S += 2 * wa * wb * h * ((R1 ** 2 + R2 ** 2) * t ** (2 - 2 * s)).sum()
    return wolff, S, lam
print('(c) thin rectangle, s = 1+eps, r = exp(-1/eps):')
for e in (.4, .2, .1, .05):
    w, S, L = strip(e); print('                        %.4f  %9.4f  %8.4f  %7.4f  %7.4f' % (e, w, S, L, e * w / (S + L ** 2)))

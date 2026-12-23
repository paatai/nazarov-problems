# Curated by Paata Ivanisvili
# Test (evidence only) of claim (5.2) and of the size of F_1 in Section 5 of constructor_A.md.
# (1) sup over the strip S^+ of |zeta (bracket - 1)| against kappa/2; bracket - 1 = -Phi(zeta-l) - Phi(-l_1-zeta).
# (2) sup over C of |F_1|_flat (1+d)^{-1} e^{d^2/4} against 2, d = dist(zeta,[-l_1,l]); logarithms are used throughout.
import numpy as np
from scipy.special import wofz
def logPhi(w):                       # log|Phi(w)|, complex w
    w = np.asarray(w, complex)
    neg = w.real <= 0
    out = np.empty(w.shape)
    a = np.where(neg, w, -w)         # Phi(a), Re a <= 0:  Phi(a) = exp(-a^2/2) wofz(-i a/sqrt2)/2
    la = (-a * a / 2).real; fac = wofz(-1j * a / np.sqrt(2)) / 2
    out[neg] = (la + np.log(abs(fac)))[neg]
    val = 1 - np.exp(np.clip(-a * a / 2, -700, 700)) * fac
    out[~neg] = np.log(abs(val))[~neg]
    return out
def bracket(z, l, l1):               # Phi(l-z) - Phi(-l1-z), as a pair (value for moderate arguments)
    def Phi(w):
        neg = w.real <= 0; a = np.where(neg, w, -w)
        v = np.exp(-a * a / 2) * wofz(-1j * a / np.sqrt(2)) / 2
        return np.where(neg, v, 1 - v)
    return Phi(l - z) - Phi(-l1 - z)
print('    R        T         g      sup|zeta(bracket-1)|/(kappa/2)    max of |F_1|/(2(1+d)e^{-d^2/4})')
for R in (7., 10., 20., 50.):
    for T in (1., R ** .8, R, 10 * R, R ** 2 / np.log(R)):
        T = min(T, R ** 2 / np.log(R)); g = 10 * R / T; l = 21 * R; l1 = 3 * g + 3 / g + 3; kap = 1e-3 * min(g, 1 / g)
        x = np.concatenate([np.linspace(-.5, 5, 60), np.linspace(5, 20 * R + .5, 400)]); y = np.linspace(-1.5, 1.5, 31)
        z = (x[None, :] + 1j * y[:, None]).ravel()
        r = np.log(abs(z) + 1e-300) + np.logaddexp(logPhi(z - l), logPhi(-l1 - z))
        s1 = np.exp(r.max()) / (kap / 2)
        # size of F_1 near and off the segment
        X = np.concatenate([np.linspace(-l1 - 12, 12, 160), np.linspace(12, l - 12, 60), np.linspace(l - 12, l + 12, 160)]); Y = np.linspace(-6, 6, 61)
        Z = (X[None, :] + 1j * Y[:, None]).ravel(); d = np.hypot(np.maximum(np.maximum(-l1 - Z.real, Z.real - l), 0), Z.imag)
        b = abs(bracket(Z, l, l1)); lb = np.log(np.where(b > 0, b, 1e-300))
        lF = -(g * l + g * g) - np.log(l + l1) + np.log(abs(Z) + 1e-300) + g * Z.real - Z.imag ** 2 + lb
        s2 = np.exp((lF - np.log(2 * (1 + d)) + d * d / 4).max())
        print('%6.0f %9.2f %9.3f %20.3e %36.3e' % (R, T, g, s1, s2))

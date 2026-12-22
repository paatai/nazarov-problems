# Curated by Paata Ivanisvili
# Multipliers of the kernels |y|^{-s-k} * (functional in lambda of |z-lambda y|^{-(s-k)}) + (y<->z)
# marked vertex x=0.  See constructor_A.md for the definitions.
import numpy as np
from scipy.special import loggamma, gammaln, gammasgn, gamma, eval_gegenbauer
import math


def C_gamma(g, d):
    """pi^{d/2} Gamma((d-g)/2)/Gamma(g/2)"""
    return np.pi ** (d / 2) * gamma((d - g) / 2) / gamma(g / 2)


def Mk(l, tau, k, s, d, const=True):
    """M_l^{(k)}(tau) = C_{s-k} G((l+s-i tau)/2) G((l-k+i tau)/2) / [G((l+d-s+i tau)/2) G((l+d+k-i tau)/2)]"""
    tau = np.asarray(tau, dtype=float)
    z = (loggamma((l + s - 1j * tau) / 2) + loggamma((l - k + 1j * tau) / 2)
         - loggamma((l + d - s + 1j * tau) / 2) - loggamma((l + d + k - 1j * tau) / 2))
    r = np.exp(z)
    if const:
        r = r * C_gamma(s - k, d)
    return r


def mult(l, tau, k, Q, s, d):
    """2 Re[ Q(k-i tau) M_l^{(k)}(tau) ]"""
    om = k - 1j * np.asarray(tau, dtype=float)
    return 2 * np.real(Q(om) * Mk(l, tau, k, s, d))


def b0(l, tau, s, d):
    return mult(l, tau, 1.0, lambda w: 1 - w, s, d)


def Qk23(k):
    """polynomial functional for 2<k<3 with Q(k)=0 and Re Q(k-i tau)=tau^2/2"""
    q2 = -1.0
    q0 = q2 * k * (k - 1) / (k - 2)
    return lambda w: q0 * (1 - w / 2) + q2 * w * (w - 1) / 2


def P_l(l, c, d):
    if d == 2:
        return np.cos(l * np.arccos(np.clip(c, -1, 1)))
    lam = (d - 2) / 2
    return eval_gegenbauer(l, lam, c) / eval_gegenbauer(l, lam, 1.0)

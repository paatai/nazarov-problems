"""Residual of s x_t + x - g in original variables at intrinsic times tau (t = t'(1-e^{-mu tau})).
Also checks the energy identity d/dt <Ax,x> = -2|x|^2 + 2<g,x> numerically."""
import numpy as np

gamma, eps = 0.25, 0.1
delta = gamma / 16
mu = delta ** 2
lam0 = np.exp(-1.0)
tp = lam0 / mu
b0 = eps / np.sqrt(delta)

def psi(w):
    return np.where(np.abs(w) <= 1, np.cos(np.pi * w / 2) ** 2, 0.0)

def dpsi(w):
    return np.where(np.abs(w) <= 1, -(np.pi / 2) * np.sin(np.pi * w), 0.0)

def x_of(t, s):
    lam = lam0 * (1 - t / tp)
    w = np.log(s / lam) / delta
    return b0 * s ** -0.5 * (1 - t / tp) ** (1 / mu) * psi(w)

def g_of(t, s):
    lam = lam0 * (1 - t / tp)
    w = np.log(s / lam) / delta
    q = s / lam
    return b0 * s ** -0.5 * (1 - t / tp) ** (1 / mu) * ((1 - q) * psi(w) + (mu / delta) * q * dpsi(w))

for tau in [0.5, 3.0, 20.0, 200.0, 600.0]:
    t = tp * (1 - np.exp(-mu * tau))
    lam = lam0 * (1 - t / tp)
    # local grid around the bump: s in lam*[e^{-1.2 delta}, e^{1.2 delta}]
    s = lam * np.exp(np.linspace(-1.2 * delta, 1.2 * delta, 400001))
    ht = 1e-5 * lam * delta
    dxdt = (x_of(t + ht, s) - x_of(t - ht, s)) / (2 * ht)
    xg, gg = x_of(t, s), g_of(t, s)
    res = s * dxdt + xg - gg
    nx = np.sqrt(np.trapezoid(xg ** 2, s))
    ng = np.sqrt(np.trapezoid(gg ** 2, s))
    nr = np.sqrt(np.trapezoid(res ** 2, s))
    # energy identity
    E = lambda tt: np.trapezoid(s * x_of(tt, s) ** 2, s)
    dE = (E(t + ht) - E(t - ht)) / (2 * ht)
    rhs = -2 * nx ** 2 + 2 * np.trapezoid(gg * xg, s)
    print(f"tau={tau:6.1f} t/t'={t / tp:.5f} lam={lam:.3e} |x|={nx:.3e} |g|/|x|={ng / nx:.5f} "
          f"rel.residual={nr / ng:.2e} energy-identity rel.err={abs(dE - rhs) / abs(rhs):.2e}")

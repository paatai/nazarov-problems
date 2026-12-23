# Curated by Paata Ivanisvili
# Evidence only; no proof depends on this file.  Section 7 of the report: an independent proof of the import (I3).
# (1) beta(t,c) = 2 d/dt [ sinh(k t) w(t,c) - sinh t ],  k = (sigma+1)/2, w = (2cosh t - 2c)^((1-sigma)/2), against the definition of B^(sigma).
# (2) hat beta_l(tau) = 2 C tau Im Lambda_l,  C = pi^(d/2) Gamma((d+1-sigma)/2)/Gamma((sigma-1)/2),
#     Lambda_l = Gamma((l+sigma+i tau)/2) Gamma((l-1-i tau)/2) / ( Gamma((l+d+1+i tau)/2) Gamma((l+d-sigma-i tau)/2) ),  against quadrature.
# (3) 0 < S_1 - S_2 < pi for the argument of Lambda_l on random (d,sigma,l,tau), 1 < sigma <= 3; and the behaviour for tau -> 0 and tau -> infinity.
import io, contextlib, importlib.util, os
import numpy as np
from math import pi, gamma as G
from scipy.special import gamma, loggamma
print('Curated by Paata Ivanisvili')
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m', os.path.join(here, 'check_multipliers.py')); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
rng = np.random.default_rng(4)
def B0(p, q, c, sg):
    r = np.sqrt(p * p + q * q - 2 * p * q * c); kk = (p ** (-sg - 1) * r ** (-sg - 1)) * (p * p - p * q * c) + (q ** (-sg - 1) * r ** (-sg - 1)) * (q * q - p * q * c)
    return p ** (-sg - 1) * (r ** (1 - sg) - q ** (1 - sg)) + q ** (-sg - 1) * (r ** (1 - sg) - p ** (1 - sg)) + (sg - 1) * kk
err = 0
for _ in range(2000):
    sg, t, c = rng.uniform(1.05, 6), rng.uniform(-3, 3), rng.uniform(-1, .95); k = (sg + 1) / 2; h = 1e-5
    F = lambda t: np.sinh(k * t) * (2 * np.cosh(t) - 2 * c) ** ((1 - sg) / 2) - np.sinh(t)
    v = B0(np.exp(t / 2), np.exp(-t / 2), c, sg); err = max(err, abs(2 * (F(t + h) - F(t - h)) / (2 * h) - v) / (1 + abs(v)))
print('(1) largest error with difference quotients: %.1e' % err)
def lam(d, sg, l, tau):
    return np.exp(loggamma((l + sg + 1j * tau) / 2) + loggamma((l - 1 - 1j * tau) / 2) - loggamma((l + d + 1 + 1j * tau) / 2) - loggamma((l + d - sg - 1j * tau) / 2))
def hatb(d, sg, l, tau): return 2 * pi ** (d / 2) * G((d + 1 - sg) / 2) / G((sg - 1) / 2) * tau * lam(d, sg, l, tau).imag
print('(2) quadrature / formula: largest relative error over tau = 0.3, 1, 3, 8 for l = 0,...,5')
for d, sg in [(4, 2.0), (6, 3.0), (9, 3.0), (9, 1.4), (5, 4.5), (12, 5.0)]:
    be = m.beta(sg); out = []
    for l in range(6):
        out.append(max(abs(m.hat(be, l, t, d) / hatb(d, sg, l, t) - 1) for t in (.3, 1, 3, 8)))
    print('   d=%d sigma=%.1f   ' % (d, sg) + ' '.join('%.0e' % o for o in out))
lo, hi, bad = 9, 0, 0
n = np.arange(200000)
for _ in range(400):
    d = rng.integers(2, 60); sg = rng.uniform(1.0001, min(3, d - .001)); l = rng.integers(0, 40); tau = 10 ** rng.uniform(-2, 2)
    D = lambda u: np.arctan((2 * n + u + sg + 1) / tau) - np.arctan((2 * n + u) / tau)
    a = (D(l - 1) - D(l + d - sg)).sum(); z = lam(d, sg, l, tau); lo = min(lo, a); hi = max(hi, a)
    bad += abs(np.exp(1j * a) - z / abs(z)) > 1e-3 or not 0 < a < pi
print('(3) argument S_1-S_2: min %.1e, max %.6f (< pi = %.6f); failures (range, or disagreement with Lambda_l): %d of 400' % (lo, hi, pi, bad))
for l in (0, 1, 2, 3):
    d, sg = 7, 2.6; print('   d=7 sigma=2.6 l=%d   hat beta/tau^2 at 0.01, 0.001: %.4f %.4f   hat beta(0.001): %.4f   hat beta*tau^(d+1-sigma) at 30, 60: %.4f %.4f' % (l, hatb(d, sg, l, .01) / 1e-4, hatb(d, sg, l, .001) / 1e-6, hatb(d, sg, l, .001), hatb(d, sg, l, 30.) * 30 ** (d + 1 - sg), hatb(d, sg, l, 60.) * 60 ** (d + 1 - sg)))

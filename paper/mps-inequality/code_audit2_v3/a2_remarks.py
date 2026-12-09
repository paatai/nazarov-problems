"""Auditor 2 (v3): Remark 7.7 (audited proof's constants and threshold) and Remark 7.10 (numerical facts).

Remark 7.7 (constructor C, Section 3-4, as audited):
  beta' = sqrt2*kM*eta + eps/sqrt2, rho0' = 4*sqrt2*beta' + kappa*(7 + 2log2 + 12L + 4L^2), L = log(1/eps), eps <= e^-1/2
  1/c_G' = E_eta/(1-rho0'),  C_H' = (E_eta + 2Lup + 2(0.8420 + 2kM beta'))/(1-rho0')
Remark 7.10: F(x) = (2 pi x/(1-exp(-2 pi x)))^(1/2); zero of F''; tau = 1 minimum of F(g)+F(1-g); value at g = 1/2.
"""
import mpmath as mp
from mpmath import iv

mp.mp.dps = 30
iv.dps = 30


def crude_iv(kappa, eta, eps):
    kappa, eta, eps = iv.mpf(kappa), iv.mpf(eta), iv.mpf(eps)
    kM = 2 + iv.sqrt(2)
    b = iv.sqrt(2) * kM * eta + eps / iv.sqrt(2)
    L = iv.log(1 / eps)
    rho = 4 * iv.sqrt(2) * b + kappa * (7 + 2 * iv.log(2) + 12 * L + 4 * L**2)
    E = 1 / (1 - iv.exp(-eta))
    Lup = (1 / iv.pi) * (1 / eps**2 + 2 * L + iv.mpf('2.47'))
    Ld = iv.mpf('0.8420') + 2 * kM * b
    return rho, E / (1 - rho), (E + 2 * Lup + 2 * Ld) / (1 - rho)


def fmt(x):
    return f"[{mp.nstr(mp.mpf(x.a), 10)}, {mp.nstr(mp.mpf(x.b), 10)}]"


r, G, H = crude_iv('0.001', '0.0148', '0.0119')
print("Remark 7.7, G at constructor's (eta, eps) = (0.0148, 0.0119): rho0' in", fmt(r), " 1/c_G' in", fmt(G),
      " <= 166.82:", G.b <= 166.82)
r, G, H = crude_iv('0.001', '0.0079', '0.0845')
print("Remark 7.7, H at constructor's (eta, eps) = (0.0079, 0.0845): rho0' in", fmt(r), " C_H' in", fmt(H),
      " <= 583.66:", H.b <= 583.66)

# optimum of the crude formulas (floating point), to see whether "gives 1/166.82, 583.66" is the method's optimum
from scipy.optimize import minimize
import numpy as np


def crude_f(p, kappa, which):
    eta, eps = p
    if not (0 < eta <= 1 and 0 < eps <= np.exp(-0.5)):
        return 1e9
    kM = 2 + np.sqrt(2)
    b = np.sqrt(2) * kM * eta + eps / np.sqrt(2)
    L = np.log(1 / eps)
    rho = 4 * np.sqrt(2) * b + kappa * (7 + 2 * np.log(2) + 12 * L + 4 * L**2)
    if rho >= 1:
        return 1e9
    E = 1 / (1 - np.exp(-eta))
    if which == 'G':
        return E / (1 - rho)
    Lup = (1 / np.pi) * (1 / eps**2 + 2 * L + 2.47)
    return (E + 2 * Lup + 2 * (0.8420 + 2 * kM * b)) / (1 - rho)


for which, x0 in [('G', (0.0148, 0.0119)), ('H', (0.0079, 0.0845))]:
    best = min((minimize(crude_f, [x0[0] * s, x0[1] * t], args=(1e-3, which), method='Nelder-Mead',
                         options=dict(xatol=1e-11, fatol=1e-12, maxiter=40000))
                for s in (0.5, 1, 2) for t in (0.5, 1, 2)), key=lambda r: r.fun)
    print(f"crude optimum {which} at kappa=1e-3: {best.fun:.4f} at eta={best.x[0]:.5f}, eps={best.x[1]:.5f}")


def crude_inf(kappa):
    kappa = mp.mpf(kappa)
    f = lambda e: 4 * e + kappa * (7 + 2 * mp.log(2) + 12 * mp.log(1 / e) + 4 * mp.log(1 / e)**2)
    # minimise over 0 < eps <= e^-1/2: f' = 4 - kappa*(12 + 8 log(1/e))/e is increasing in e, so bisect for its zero
    lo, hi = mp.mpf('1e-12'), mp.e**-0.5
    d = lambda e: 4 - kappa * (12 + 8 * mp.log(1 / e)) / e
    if d(hi) <= 0:
        return f(hi), hi
    for _ in range(200):
        mid = (lo + hi) / 2
        if d(mid) > 0:
            hi = mid
        else:
            lo = mid
    return f(hi), hi


lo, hi = mp.mpf('0.0100'), mp.mpf('0.0110')
for _ in range(100):
    mid = (lo + hi) / 2
    if crude_inf(mid)[0] < 1:
        lo = mid
    else:
        hi = mid
kmax = lo
print("crude threshold kappa_max (inf rho0' = 1):", mp.nstr(kmax, 12), " eps* =", mp.nstr(crude_inf(kmax)[1], 8))
print("   is 0.0106 < kappa_max ?", mp.mpf('0.0106') < kmax, "; inf rho0' at kappa = 0.0106:", mp.nstr(crude_inf(mp.mpf('0.0106'))[0], 10))
print()

F = lambda x: mp.sqrt(2 * mp.pi * x / (1 - mp.exp(-2 * mp.pi * x))) if x != 0 else mp.mpf(1)
F2 = lambda x: mp.diff(F, x, 2)
z = mp.findroot(F2, 0.2)
print("Remark 7.10: zero of F'' at x =", mp.nstr(z, 10), "; 2x =", mp.nstr(2 * z, 10))
print("   sign of F'' at sample points:", [(float(x), int(mp.sign(F2(x)))) for x in [-20, -5, -1, 0.1, 0.2, 0.22, 0.5, 2, 10, 60]])
g = lambda gam: F(gam) + F(1 - gam)
m1 = mp.findroot(lambda gm: mp.diff(g, gm), -0.37)
print("   tau=1: local min at gamma =", mp.nstr(m1, 6), " value", mp.nstr(g(m1), 8), "; symmetric point", mp.nstr(1 - m1, 6),
      "; value at 1/2:", mp.nstr(g(mp.mpf(0.5)), 8))
grid = [g(mp.mpf(k) / 100) for k in range(-500, 600)]
print("   tau=1: min over gamma in [-5,6] step 0.01:", mp.nstr(min(grid), 8))
print("   (iii) check F(x)+F(-x) = sqrt(2 pi x coth(pi x/2)) at x=0.7:", mp.nstr(F(0.7) + F(-0.7), 15), mp.nstr(mp.sqrt(2 * mp.pi * 0.7 * mp.coth(mp.pi * 0.35)), 15))
print("   (ii) F(x)F(-x) = pi x/sinh(pi x) at x=1.3:", mp.nstr(F(1.3) * F(-1.3), 15), mp.nstr(mp.pi * 1.3 / mp.sinh(mp.pi * 1.3), 15))
gm, w = mp.mpf('0.8'), mp.mpf('0.3')
for ww in (w, -w):
    Aval = mp.quad(lambda l: l**(1j * gm) * mp.exp(-2 * mp.pi * l * (mp.mpf('1e-30') + 1j * ww)), [0, mp.inf]) if False else None
    exact = mp.gamma(1 + 1j * gm) * (2 * mp.pi * 1j * ww)**(-1 - 1j * gm)
    print(f"   |A_gamma(w)| for gamma=0.8, w={float(ww)}: {mp.nstr(abs(exact), 12)} vs F(+-gamma)/(2 pi |w|) = "
          f"{mp.nstr((F(gm) if ww > 0 else F(-gm)) / (2 * mp.pi * abs(ww)), 12)}")
# Laplace transform check at sigma > 0 small, by numerical quadrature
sig = mp.mpf('0.05')
for ww in (w, -w):
    p = 2 * mp.pi * (sig + 1j * ww)
    num = mp.quad(lambda l: l**(1j * gm) * mp.exp(-p * l), [0, 1, 10, 100, mp.inf])
    print(f"   Laplace check sigma=0.05, w={float(ww)}: quad {mp.nstr(num, 10)} vs Gamma(s)p^-s {mp.nstr(mp.gamma(1 + 1j * gm) * p**(-1 - 1j * gm), 10)}")

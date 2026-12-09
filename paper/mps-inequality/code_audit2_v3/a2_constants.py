"""Auditor 2 (v3): independent recomputation of the constants of Section 7.

Formulas re-derived from the statements of Lemma 7.3, Lemma 7.4 and Proposition 7.5:
  A      = 2^(pi*kappa/2)                    (Lemma 7.2 with delta = kappa*log2/2)
  kM     = 2 + sqrt 2
  beta   = A*kM*eta + eps/sqrt2
  E_eta  = 1/(1-exp(-eta))
  S(eps) = 2 + 3 log2 + pi^2/12 + (1+eps^2)(1+L) + L^2/2,  L = log(1+eps^-2)
  rho0   = 4*A*beta + kappa*S(eps)
  c_G    = (1-rho0)/E_eta
  Lup    = (1/pi)(eps^-2 + 2 log(1/eps) + 2.47)
  Ldown' = 0.8420 + 2*kM*beta
  C_H    = (E_eta + 2 Lup + 2 Ldown')/(1-rho0)
Interval arithmetic (mpmath.iv) at the parameters stated in the paper;
floating-point optimisation over (eta, eps) to test "minimise to the digits shown".
"""
import mpmath as mp
from mpmath import iv
from scipy.optimize import minimize, brentq
import numpy as np

iv.dps = 40
mp.mp.dps = 30


def consts_iv(kappa, eta, eps):
    kappa = iv.mpf(kappa); eta = iv.mpf(eta); eps = iv.mpf(eps)
    A = iv.power(2, iv.pi * kappa / 2)
    kM = 2 + iv.sqrt(2)
    beta = A * kM * eta + eps / iv.sqrt(2)
    E = 1 / (1 - iv.exp(-eta))
    L = iv.log(1 + 1 / eps**2)
    S = 2 + 3 * iv.log(2) + iv.pi**2 / 12 + (1 + eps**2) * (1 + L) + L**2 / 2
    rho0 = 4 * A * beta + kappa * S
    Lup = (1 / iv.pi) * (1 / eps**2 + 2 * iv.log(1 / eps) + iv.mpf('2.47'))
    Ldn = iv.mpf('0.8420') + 2 * kM * beta
    G = E / (1 - rho0)
    H = (E + 2 * Lup + 2 * Ldn) / (1 - rho0)
    return dict(A=A, beta=beta, E=E, S=S, kS=kappa * S, fourAb=4 * A * beta,
                rho0=rho0, Lup=Lup, Ldn=Ldn, G=G, H=H)


def f_float(kappa, eta, eps):
    A = 2 ** (np.pi * kappa / 2)
    kM = 2 + np.sqrt(2)
    beta = A * kM * eta + eps / np.sqrt(2)
    E = 1 / (1 - np.exp(-eta))
    L = np.log1p(1 / eps**2)
    S = 2 + 3 * np.log(2) + np.pi**2 / 12 + (1 + eps**2) * (1 + L) + L**2 / 2
    rho0 = 4 * A * beta + kappa * S
    Lup = (1 / np.pi) * (1 / eps**2 + 2 * np.log(1 / eps) + 2.47)
    Ldn = 0.8420 + 2 * kM * beta
    return A, beta, E, S, rho0, Lup, Ldn


def CG(p, kappa):
    eta, eps = p
    if not (0 < eta <= 1 and 0 < eps <= 0.5):
        return 1e9
    A, beta, E, S, rho0, Lup, Ldn = f_float(kappa, eta, eps)
    return E / (1 - rho0) if rho0 < 1 else 1e9


def CH(p, kappa):
    eta, eps = p
    if not (0 < eta <= 1 and 0 < eps <= 0.5):
        return 1e9
    A, beta, E, S, rho0, Lup, Ldn = f_float(kappa, eta, eps)
    return (E + 2 * Lup + 2 * Ldn) / (1 - rho0) if rho0 < 1 else 1e9


def opt(fun, kappa, x0):
    best = None
    for e0 in [x0[0] * s for s in (0.5, 1, 2)]:
        for p0 in [x0[1] * s for s in (0.5, 1, 2)]:
            r = minimize(fun, [e0, p0], args=(kappa,), method='Nelder-Mead',
                         options=dict(xatol=1e-10, fatol=1e-12, maxiter=20000))
            if best is None or r.fun < best.fun:
                best = r
    return best


def show(label, d, keys):
    print(label)
    for k in keys:
        print(f"   {k:7s} in [{mp.nstr(d[k].a, 12)}, {mp.nstr(d[k].b, 12)}]")


print("=== Stated parameters, interval arithmetic ===")
d = consts_iv('0.001', '0.0332', '0.0076')
show("Theorem G, kappa=1e-3, eta=0.0332, eps=0.0076", d,
     ['A', 'E', 'beta', 'S', 'fourAb', 'kS', 'rho0', 'G'])
print("   claim: 1/c_G <= 66.46 :", d['G'].b <= 66.46)
d = consts_iv('0.005', '0.0262', '0.0285')
show("Theorem G, kappa=5e-3, eta=0.0262, eps=0.0285", d, ['E', 'rho0', 'G'])
print("   claim: 1/c_G <= 105.81 :", d['G'].b <= 105.81)
d = consts_iv('0.001', '0.0163', '0.1194')
show("Theorem H, kappa=1e-3, eta=0.0163, eps=0.1194", d,
     ['E', 'beta', 'S', 'kS', 'rho0', 'Lup', 'Ldn', 'H'])
print("   claim: C_H <= 272.68 :", d['H'].b <= 272.68)
d = consts_iv('0.005', '0.0146', '0.1166')
show("Theorem H, kappa=5e-3, eta=0.0146, eps=0.1166", d, ['rho0', 'H'])
print("   claim: C_H <= 335.09 :", d['H'].b <= 335.09)

print()
print("=== Floating-point optimisation over (eta, eps) ===")
for kappa, g0, h0 in [(1e-3, (0.0332, 0.0076), (0.0163, 0.1194)),
                      (5e-3, (0.0262, 0.0285), (0.0146, 0.1166)),
                      (1e-2, (0.02, 0.04), (0.013, 0.11)),
                      (1e-6, (0.036, 0.0005), (0.0167, 0.12)),
                      (1e-9, (0.036, 0.00002), (0.0167, 0.12))]:
    rg = opt(CG, kappa, g0)
    rh = opt(CH, kappa, h0)
    print(f"kappa={kappa:g}: min 1/c_G = {rg.fun:.5f} at eta={rg.x[0]:.5f}, eps={rg.x[1]:.5f};"
          f"  min C_H = {rh.fun:.4f} at eta={rh.x[0]:.5f}, eps={rh.x[1]:.5f}")

# kappa -> 0 limits
gl = minimize(lambda p: 1 / ((1 - np.exp(-p[0])) * (1 - 4 * (2 + np.sqrt(2)) * p[0])),
              [0.036], method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14))
print(f"kappa->0 limit for G (integer MPS dual, no cutoffs): {gl.fun:.5f} at eta={gl.x[0]:.5f}")


def rho_inf(kappa):
    """inf over eta>0, 0<eps<=1/2 of rho0 (attained as eta->0)."""
    A = 2 ** (np.pi * kappa / 2)
    def g(eps):
        L = np.log1p(1 / eps**2)
        S = 2 + 3 * np.log(2) + np.pi**2 / 12 + (1 + eps**2) * (1 + L) + L**2 / 2
        return 2 * np.sqrt(2) * A * eps + kappa * S
    from scipy.optimize import minimize_scalar
    r = minimize_scalar(g, bounds=(1e-8, 0.5), method='bounded', options=dict(xatol=1e-14))
    return r.fun, r.x


k0 = brentq(lambda k: rho_inf(k)[0] - 1, 1e-3, 0.2, xtol=1e-14)
print(f"kappa_0 (inf rho0 = 1): {k0:.7f}, minimising eps there = {rho_inf(k0)[1]:.5f}")

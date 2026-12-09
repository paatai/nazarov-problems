"""Explicit constants of constructor_B.md, Theorems B, C, D and A (optimised over eta, eps).

E(eta)  = 1/(1-exp(-eta))                         sup-norm of the MPS dual (telescoping)
rel     = 4(kappa*eta + eps/sqrt 2), kappa = 1/(1-2^{-1/2})   relative error on the own block
L_up    = (1/pi)(1/eps^2 + 2 log(1/eps) + 2.47)    l^1 leakage upwards (Lemma R + cutoffs)
L_down  = (1 + pi^2/6)/pi + 2(kappa^2 eta + eps/(sqrt 2 (1-2^{-1/2})))   l^1 leakage downwards
C = (E + 2 L)/(1 - rel)   (Ingham: max|a| <= 2 int_I |f|)
"""
import numpy as np
from scipy.optimize import minimize

kappa = 1 / (1 - 2 ** -0.5)
E = lambda eta: 1 / (1 - np.exp(-eta))
L_up = lambda eps: (1 / eps ** 2 + 2 * np.log(1 / eps) + 2.47) / np.pi
L_T0 = (1 + np.pi ** 2 / 6) / np.pi
L_D = lambda eta, eps: 2 * (kappa ** 2 * eta + kappa * eps / np.sqrt(2))
rel = lambda eta, eps: 4 * (kappa * eta + eps / np.sqrt(2))


def CB(x):
    eta, eps = x
    r = rel(eta, eps)
    return np.inf if r >= 1 or eta <= 0 or eps <= 0 else (E(eta) + 2 * L_up(eps)) / (1 - r)


def CC(x):
    eta = x[0]
    r = rel(eta, 0)
    return np.inf if r >= 1 or eta <= 0 else (E(eta) + 2 * (L_T0 + L_D(eta, 0))) / (1 - r)


def CD(x):
    eta, eps = x
    r = rel(eta, eps)
    return np.inf if r >= 1 or eta <= 0 or eps <= 0 else (E(eta) + 2 * (L_up(eps) + L_T0 + L_D(eta, eps))) / (1 - r)


if __name__ == "__main__":
    print(f"kappa={kappa:.5f} 4kappa={4*kappa:.4f} 2sqrt2={2*np.sqrt(2):.4f} 2kappa^2={2*kappa**2:.4f} "
          f"sqrt2 kappa={np.sqrt(2)*kappa:.4f} L_T0={L_T0:.5f}")
    res = {}
    for name, F, x0 in (("B (bottom lattice run)", CB, [0.015, 0.12]), ("C (top lattice run)", CC, [0.03]),
                        ("D (lattice run in the middle)", CD, [0.015, 0.12])):
        r = minimize(F, x0, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-7))
        res[name] = r.fun
        print(f"C_{name}: {r.fun:.2f} at {np.round(r.x, 4)}")
    cA = 1 / (res["B (bottom lattice run)"] + res["C (top lattice run)"])
    print(f"Theorem A: int_I|f| >= W/{1/cA:.1f}  (c >= {cA:.5f})")
    print(f"k runs (k>=2): int_I|f| >= W/(C_B + C_C + (k-2) C_D) >= W/({res['D (lattice run in the middle)']:.1f} k)")

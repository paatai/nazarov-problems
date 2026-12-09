"""Constants of Theorems G and H of constructor_C.md (slowly twisted sets / segments).

rho0(eta, eps, kappa) = 8*kM*eta + 4*eps + kappa*(c0 + 12 L + 4 L^2),  L = log(1/eps),  c0 = 7 + 2 log 2,
Theorem G:  c_G(kappa) = max (1 - rho0) / E_eta,                         E_eta = 1/(1 - exp(-eta)),
Theorem H:  C_H(kappa) = min (E_eta + 2 Lup(eps) + 2 Ldown(eta, eps)) / (1 - rho0),
            Lup(eps) = (1/pi)(eps^-2 + 2 log(1/eps) + 2.47),  Ldown = 0.8420 + 2 kM (sqrt2 kM eta + eps/sqrt2).
"""
import numpy as np
from scipy.optimize import minimize

kM = 2 + np.sqrt(2)
c0 = 7 + 2 * np.log(2)


def rho0(eta, eps, kap):
    L = np.log(1 / eps)
    return 8 * kM * eta + 4 * eps + kap * (c0 + 12 * L + 4 * L * L)


def E(eta):
    return 1 / (1 - np.exp(-eta))


def Lup(eps):
    return (1 / eps ** 2 + 2 * np.log(1 / eps) + 2.47) / np.pi


def Ldown(eta, eps):
    return 0.8420 + 2 * kM * (np.sqrt(2) * kM * eta + eps / np.sqrt(2))


def opt(fun, x0):
    best = None
    for e0 in [1e-3, 3e-3, 1e-2, 3e-2]:
        for t0 in [1e-3, 1e-2, 5e-2, 0.12]:
            r = minimize(lambda p: fun(np.exp(p[0]), np.exp(p[1])), [np.log(e0), np.log(t0)], method="Nelder-Mead",
                         options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
            if best is None or r.fun < best.fun:
                best = r
    return np.exp(best.x), best.fun


if __name__ == "__main__":
    print("kappa      | Thm G: eta      eps      rho0     1/c_G    | Thm H: eta      eps      rho0     C_H")
    for kap in [0.0, 1e-4, 5e-4, 1e-3, 2e-3, 5e-3, 1e-2]:
        def fG(eta, eps):
            r = rho0(eta, eps, kap)
            return 1e9 if r >= 1 or eps > 1 else E(eta) / (1 - r)

        def fH(eta, eps):
            r = rho0(eta, eps, kap)
            return 1e9 if r >= 1 or eps > 1 else (E(eta) + 2 * Lup(eps) + 2 * Ldown(eta, eps)) / (1 - r)

        (eG, sG), vG = opt(fG, None)
        (eH, sH), vH = opt(fH, None)
        if kap == 0.0:
            sG = 1e-12
            from scipy.optimize import minimize_scalar
            rr = minimize_scalar(lambda t: E(t) / (1 - 8 * kM * t), bounds=(1e-4, 1 / (8 * kM) - 1e-6), method="bounded")
            eG, vG = rr.x, rr.fun
        print("%-10.0e | %.5f  %.5f  %.4f   %8.2f | %.5f  %.5f  %.4f   %8.2f" %
              (kap, eG, sG, rho0(eG, max(sG, 1e-300), kap) if kap > 0 else 8 * kM * eG, vG,
               eH, sH, rho0(eH, sH, kap), vH))
    # the values quoted in the text
    for kap, eta, eps in [(1e-3, 0.0148, 0.0119), (5e-3, 0.0073, 0.0458)]:
        r = rho0(eta, eps, kap)
        print("check G: kappa=%.0e eta=%.4f eps=%.4f rho0=%.5f  1/c_G=%.3f" % (kap, eta, eps, r, E(eta) / (1 - r)))
    for kap, eta, eps in [(1e-3, 0.0079, 0.0845), (5e-3, 0.0051, 0.0782)]:
        r = rho0(eta, eps, kap)
        print("check H: kappa=%.0e eta=%.4f eps=%.4f rho0=%.5f  C_H=%.3f  (E=%.3f Lup=%.3f Ldown=%.3f)" %
              (kap, eta, eps, r, (E(eta) + 2 * Lup(eps) + 2 * Ldown(eta, eps)) / (1 - r), E(eta), Lup(eps), Ldown(eta, eps)))

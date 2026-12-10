"""Paper audit 1: independent recomputation of a sample of the Conjecture S cases of Section 5.4 (bodies of revolution).

Psi_bar(K) = vol(K) vol(K^o) / vol(B)^2 = <rho^n> <h^{-n}>, and the same for IK, with rho_IK = A (section function).
Independent of the paper's code: radial functions are evaluated in closed form; the support function is a global grid
search over the whole meridian curve followed by bounded Brent refinement; the section function uses
  A(alpha) ~ int_{-1}^{1} rho(arccos(t sin alpha))^{n-1} (1-t^2)^{(n-4)/2} dt
with the midpoint rule in t = cos(phi) (n = 3) or Gauss-Legendre (n = 4); sphere averages use Gauss-Jacobi in cos(alpha).
Each case is computed at two resolutions to show the discretisation error.
Compared with ../code/lyapunov_test.json.
Run:  python3 -B conjS_sample_check.py  >  conjS_sample_check.txt
"""
import json
import os

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import roots_jacobi, roots_legendre

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")


def band(eps, w):
    return lambda b: 1 + eps * np.exp(-(np.cos(b) / w) ** 2)


def superellipse(p):
    return lambda b: (np.abs(np.sin(b)) ** p + np.abs(np.cos(b)) ** p) ** (-1.0 / p)


def bumpy(eps, k):
    return lambda b: 1 + eps * np.cos(2 * k * b)


def section_rule(n, m):
    if n == 3:
        ph = (np.arange(m) + 0.5) * np.pi / m
        return np.cos(ph), np.full(m, 1.0 / m)
    t, w = roots_legendre(m)
    w = w * (1 - t ** 2) ** ((n - 4) / 2)
    return t, w / w.sum()


def sphere_rule(n, m):
    a = (n - 3) / 2
    x, w = roots_jacobi(m, a, a)
    return np.arccos(x), w / w.sum()


def support(rho_fun, alphas, ngrid):
    """h(alpha) = max over beta in [0, pi] of rho(beta) cos(beta - alpha); grid search + Brent refinement."""
    beta = np.linspace(0, np.pi, ngrid)
    rb = rho_fun(beta)
    d = beta[1] - beta[0]
    out = np.empty(len(alphas))
    for i, a in enumerate(alphas):
        j = int(np.argmax(rb * np.cos(beta - a)))
        lo, hi = beta[max(j - 1, 0)] - (d if j == 0 else 0), beta[min(j + 1, ngrid - 1)] + (d if j == ngrid - 1 else 0)
        r = minimize_scalar(lambda b: -float(rho_fun(np.array([b]))[0]) * np.cos(b - a), bounds=(lo, hi),
                            method="bounded", options={"xatol": 1e-11})
        out[i] = max(-r.fun, rb[j] * np.cos(beta[j] - a))
    return out


def psibar(rho_fun, n, srule, ngrid):
    al, w = srule
    return float((w @ rho_fun(al) ** n) * (w @ support(rho_fun, al, ngrid) ** (-n)))


def case(rho, n, ms, mt, ngrid):
    t, wt = section_rule(n, mt)

    def rho_IK(beta):
        beta = np.atleast_1d(beta)
        z = np.outer(np.sin(beta), t)
        return (rho(np.arccos(np.clip(z, -1, 1))) ** (n - 1)) @ wt

    srule = sphere_rule(n, ms)
    return psibar(rho, n, srule, ngrid), psibar(rho_IK, n, srule, ngrid)


if __name__ == "__main__":
    ly = json.load(open(os.path.join(CODE, "lyapunov_test.json")))
    sample = [("band_eps2e-4_w0.08", band(2e-4, 0.08)), ("band_eps1e-3_w0.15", band(1e-3, 0.15)),
              ("superellipse_p3", superellipse(3)), ("superellipse_p8", superellipse(8)),
              ("bumpy_eps0.05_k2", bumpy(0.05, 2))]
    print(f"{'case':28s} {'res':>4} {'Psi(K) mine':>16} {'Psi(IK) mine':>16} {'margin mine':>12} | "
          f"{'Psi(K) paper':>14} {'Psi(IK) paper':>14} {'margin paper':>12}")
    for n in (3, 4):
        for name, rho in sample:
            ref = ly[f"n={float(n)} {name}"]
            for lab, (ms, mt, ng) in (("lo", (600, 400, 4001)), ("hi", (1200, 800, 8001))):
                pk, pik = case(rho, n, ms, mt, ng)
                print(f"n={n} {name:24s} {lab:>4} {pk:16.12f} {pik:16.12f} {pik - pk:12.4e} | "
                      f"{ref['Psi_K']:14.10f} {ref['Psi_IK']:14.10f} {ref['Psi_IK'] - ref['Psi_K']:12.4e}", flush=True)

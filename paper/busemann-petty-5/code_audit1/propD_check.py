"""Paper audit 1: independent numerical check of Proposition D (second-order coefficients of the volume product).

For zonal even perturbations rho_eps = 1 + eps*phi of the ball in R^n we compute, without the paper's code,
    F(eps) = Psi(K_eps)/Psi(B),   G(eps) = Psi(I K_eps)/Psi(B),   Psi(K) = vol(K) vol(K^o),
and extract the eps^2 coefficients by symmetric differences and Richardson extrapolation.  Prediction (Prop. D):
    F = 1 - eps^2 sum_k q_k ||phi_k||^2,   G = 1 - eps^2 sum_k q_k (n-1)^2 lambda_k^2 ||phi_k||^2,
    q_k = (n/2)(k(k+n-2) - 2n),  lambda_k = P_k^{(n)}(0),  ||P_k^{(n)}(cos psi)||^2 = 1/dim H_k  (normalized measure).
Method:
  * radial functions are evaluated exactly (library Gegenbauer polynomials), not interpolated;
  * vol(K)/vol(B) = <rho^n>, vol(K^o)/vol(B) = <h^{-n}>, averages over S^{n-1} by Gauss-Jacobi in x = cos(alpha);
  * h(alpha) = max_beta rho(beta) cos(beta - alpha) by bounded Brent minimisation (xatol 1e-10) on [alpha-0.3, alpha+0.3];
  * the section function A(alpha) = vol_{n-1}(K cap theta^perp) (up to a constant) is
        int_{-1}^{1} rho(arccos(t sin alpha))^{n-1} (1-t^2)^{(n-4)/2} dt,
    computed by Gauss-Legendre (n even) or the trapezoidal rule in t = cos(phi) (n odd); both are exact here because
    rho is a polynomial in cos(psi);  rho_{IK} = A, and Psi is dilation invariant, so constants do not matter.
Also: the closed form of lambda_k against library Gegenbauer values for n <= 10, even k <= 40.
Run:  python3 -B propD_check.py  >  propD_check.txt
"""
from math import comb, factorial

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import eval_gegenbauer, roots_jacobi, roots_legendre


def P(k, n, x):
    """Legendre polynomial of degree k in dimension n, normalized by P(1) = 1."""
    if n == 2:
        return np.cos(k * np.arccos(np.clip(x, -1, 1)))
    lam = (n - 2) / 2
    return eval_gegenbauer(k, lam, x) / eval_gegenbauer(k, lam, 1.0)


def dimH(n, k):
    return comb(k + n - 1, n - 1) - (comb(k + n - 3, n - 1) if k >= 2 else 0)


def lam_closed(n, k):
    num = np.prod(np.arange(1, k, 2, dtype=float))
    den = np.prod(np.arange(n - 1, n + k - 2, 2, dtype=float))
    return (-1) ** (k // 2) * num / den


class Zonal:
    def __init__(self, n, coeffs, eps):
        self.n, self.coeffs, self.eps = n, coeffs, eps

    def rho(self, beta):
        x = np.cos(beta)
        return 1 + self.eps * sum(a * P(k, self.n, x) for k, a in self.coeffs.items())


def sphere_rule(n, m=160):
    a = (n - 3) / 2
    x, w = roots_jacobi(m, a, a)
    return np.arccos(x), w / w.sum()


def section_rule(n, m=96):
    if n % 2 == 0:
        t, w = roots_legendre(m)
        w = w * (1 - t ** 2) ** ((n - 4) / 2)
    else:
        ph = (np.arange(m) + 0.5) * np.pi / m
        t, w = np.cos(ph), np.sin(ph) ** (n - 3) * np.pi / m
    return t, w / w.sum()


def support(rho_fun, alpha):
    out = np.empty_like(alpha)
    for i, a in enumerate(alpha):
        r = minimize_scalar(lambda b: -rho_fun(b) * np.cos(b - a), bounds=(a - 0.3, a + 0.3), method="bounded",
                            options={"xatol": 1e-10})
        out[i] = -r.fun
    return out


def psi_ratio(rho_fun, n, srule):
    al, w = srule
    vol = w @ rho_fun(al) ** n
    volo = w @ support(rho_fun, al) ** (-n)
    return vol * volo


def F_and_G(n, coeffs, eps, srule, trule):
    body = Zonal(n, coeffs, eps)
    t, wt = trule

    def rho_IK(beta):
        beta = np.atleast_1d(beta)
        z = np.outer(np.sin(beta), t)
        return (body.rho(np.arccos(np.clip(z, -1, 1))) ** (n - 1)) @ wt

    F = psi_ratio(body.rho, n, srule)
    G = psi_ratio(lambda b: float(rho_IK(b)[0]) if np.ndim(b) == 0 else rho_IK(b), n, srule)
    return F, G


def second_order(n, coeffs, eps0=0.02):
    srule, trule = sphere_rule(n), section_rule(n)
    F0, G0 = F_and_G(n, coeffs, 0.0, srule, trule)
    cF, cG = [], []
    for e in (eps0, eps0 / 2):
        Fp, Gp = F_and_G(n, coeffs, e, srule, trule)
        Fm, Gm = F_and_G(n, coeffs, -e, srule, trule)
        cF.append((Fp + Fm - 2 * F0) / (2 * e * e))
        cG.append((Gp + Gm - 2 * G0) / (2 * e * e))
    return (4 * cF[1] - cF[0]) / 3, (4 * cG[1] - cG[0]) / 3, F0, G0


def predicted(n, coeffs):
    pF = pG = 0.0
    for k, a in coeffs.items():
        if k == 0:
            continue
        q = n / 2 * (k * (k + n - 2) - 2 * n)
        nrm = a * a / dimH(n, k)
        pF -= q * nrm
        pG -= q * (n - 1) ** 2 * lam_closed(n, k) ** 2 * nrm
    return pF, pG


if __name__ == "__main__":
    print("Funk-Hecke multipliers: max |lambda_k(closed form) - P_k^(n)(0)| over 3 <= n <= 10, even 2 <= k <= 40:",
          f"{max(abs(lam_closed(n, k) - P(k, n, 0.0)) for n in range(3, 11) for k in range(2, 41, 2)):.2e}")
    print("max over n=3..10, even k=4..40 of (n-1)|lambda_k| / (3/(n+1)):",
          f"{max((n - 1) * abs(lam_closed(n, k)) / (3 / (n + 1)) for n in range(3, 11) for k in range(4, 41, 2)):.6f}")
    print("dim H_k check (n=3): ", [dimH(3, k) for k in (2, 4, 6)], " (expected 5, 9, 13)")
    print()
    print(f"{'n':>2} {'phi':28s} {'F2 computed':>13} {'F2 predicted':>13} {'G2 computed':>13} {'G2 predicted':>13}"
          f" {'max rel err':>11}  F(0)-1, G(0)-1")
    cases = [(n, {k: 1.0}) for n in (3, 4, 5, 6) for k in (4, 6, 8)]
    cases += [(3, {2: 1.0, 4: 1.0, 6: 0.5}), (4, {2: 1.0, 4: 1.0, 6: 0.5}), (5, {0: 0.3, 2: -0.7, 4: 0.4, 8: 0.2})]
    worst = 0.0
    for n, coeffs in cases:
        F2, G2, F0, G0 = second_order(n, coeffs)
        pF, pG = predicted(n, coeffs)
        rel = max(abs(F2 - pF) / abs(pF), abs(G2 - pG) / abs(pG))
        worst = max(worst, rel)
        label = " + ".join(f"{a:g}*P{k}" for k, a in coeffs.items())
        print(f"{n:2d} {label:28s} {F2:13.6f} {pF:13.6f} {G2:13.6f} {pG:13.6f} {rel:11.2e}  {F0 - 1:.1e}, {G0 - 1:.1e}",
              flush=True)
    print(f"\nworst relative error over all cases: {worst:.2e}")
    print("Paper (Section 5.6), n=3: k=4: -21/9 = -2.333333, -21/16 = -1.312500;  k=6: -54/13 = -4.153846, -1.622596")

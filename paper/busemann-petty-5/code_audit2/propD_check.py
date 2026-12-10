"""Independent check of Proposition D (second-order expansion of Psi(IK_eps) - Psi(K_eps)).

Method (different from the paper's, which uses the formal harmonic expansion): for zonal even phi = sum_k a_k P_k^{(n)}
(P_k^{(n)} the Legendre polynomial of dimension n with P_k(1) = 1, a normalized Gegenbauer polynomial) and
rho_K(psi) = 1 + eps phi(cos psi), the actual volumes are computed:
  vol K / vol B      = < rho^n >,                 <f> = int_{-1}^1 f(t) (1-t^2)^((n-3)/2) dt / int (1-t^2)^((n-3)/2) dt
  vol K^o / vol B    = < h_K^{-n} >,              h_K(alpha) = max_psi rho(psi) cos(psi - alpha) (Newton, meridian plane)
  rho_IK(alpha)      ~ int_{-1}^1 rho(arccos(s sin alpha))^{n-1} (1-s^2)^((n-4)/2) ds     (up to a constant factor)
  and the same two volume integrals for IK.  All rules are Gauss-Jacobi (exact for the polynomial integrands).
The eps^2 coefficients of Psi(K)/Psi(B) and Psi(IK)/Psi(B) are fitted from eps = +-0.002 ... +-0.012 and compared with
  -sum_{k>=2} q_k ||phi_k||^2  and  -sum_k q_k (n-1)^2 lambda_k^2 ||phi_k||^2,   q_k = (n/2)(k(k+n-2) - 2n),
  ||P_k||^2 = 1/N(n,k) (normalized measure), lambda_k = P_k^{(n)}(0).
Also checked: the closed form of lambda_k, the bound (n-1)|lambda_k| <= 3/(n+1) (k >= 4 even), positivity of q_k.
Run: python3 propD_check.py > propD_check.txt
"""
import numpy as np
from math import comb
from scipy.special import roots_jacobi, eval_gegenbauer

out = []


def say(s=""):
    print(s, flush=True)
    out.append(s)


def P(k, n, t):
    """Legendre polynomial of degree k in dimension n, P(1) = 1."""
    lam = (n - 2) / 2
    return eval_gegenbauer(k, lam, t) / eval_gegenbauer(k, lam, 1.0)


def dP(k, n, t, h=1e-6):
    # exact derivative via the Gegenbauer identity d/dt C_k^lam = 2 lam C_{k-1}^{lam+1}
    lam = (n - 2) / 2
    if k == 0:
        return np.zeros_like(t)
    return 2 * lam * eval_gegenbauer(k - 1, lam + 1, t) / eval_gegenbauer(k, lam, 1.0)


def Ndim(n, k):
    """Dimension of the space of spherical harmonics of degree k on S^{n-1}."""
    return (2 * k + n - 2) * comb(k + n - 3, k) / (n - 2)


def lam_closed(n, k):
    num = np.prod(np.arange(1, k, 2, dtype=float)) if k >= 2 else 1.0
    den = np.prod(np.arange(n - 1, n + k - 2, 2, dtype=float)) if k >= 2 else 1.0
    return (-1) ** (k // 2) * num / den


def jac(m, a):
    x, w = roots_jacobi(m, a, a)
    return x, w / w.sum()


class Zonal:
    def __init__(self, coeffs, n, eps):
        self.c, self.n, self.eps = coeffs, n, eps

    def R(self, t):
        return 1 + self.eps * sum(a * P(k, self.n, t) for k, a in self.c.items())

    def dR(self, t):
        return self.eps * sum(a * dP(k, self.n, t) for k, a in self.c.items())


def support(rfun, drfun, alpha):
    """h(alpha) = max_psi rho(psi) cos(psi - alpha), rho(psi) = rfun(psi), Newton on the stationarity condition."""
    psi = alpha.copy()
    for _ in range(60):
        r, dr = rfun(psi), drfun(psi)
        f = dr * np.cos(psi - alpha) - r * np.sin(psi - alpha)
        hh = 1e-6
        f2 = (drfun(psi + hh) * np.cos(psi + hh - alpha) - rfun(psi + hh) * np.sin(psi + hh - alpha)
              - drfun(psi - hh) * np.cos(psi - hh - alpha) + rfun(psi - hh) * np.sin(psi - hh - alpha)) / (2 * hh)
        step = f / f2
        psi = psi - step
        if np.max(np.abs(step)) < 1e-15:
            break
    return rfun(psi) * np.cos(psi - alpha)


def psi_bar(n, coeffs, eps, m=160):
    Z = Zonal(coeffs, n, eps)
    tv, tw = jac(m, (n - 3) / 2)          # volume rule in t = cos(angle)
    sv, sw = jac(m, (n - 4) / 2)          # section rule
    rho = lambda psi: Z.R(np.cos(psi))
    drho = lambda psi: -Z.dR(np.cos(psi)) * np.sin(psi)
    ang = np.arccos(tv)
    volK = np.sum(tw * Z.R(tv) ** n)
    volKo = np.sum(tw * support(rho, drho, ang) ** (-n))

    def rIK(a):
        a = np.atleast_1d(a)
        z = np.outer(np.sin(a), sv)
        return (Z.R(z) ** (n - 1)) @ sw

    def drIK(a):
        a = np.atleast_1d(a)
        z = np.outer(np.sin(a), sv)
        return ((n - 1) * Z.R(z) ** (n - 2) * Z.dR(z) * np.outer(np.cos(a), sv)) @ sw

    volI = np.sum(tw * rIK(ang) ** n)
    volIo = np.sum(tw * support(rIK, drIK, ang) ** (-n))
    return volK * volKo, volI * volIo


def eps2_coeff(n, coeffs):
    es = np.array([0.002, 0.004, 0.006, 0.008, 0.010, 0.012])
    F, G = [], []
    for e in es:
        a1, b1 = psi_bar(n, coeffs, e)
        a2, b2 = psi_bar(n, coeffs, -e)
        F.append((a1 + a2) / 2 - 1)
        G.append((b1 + b2) / 2 - 1)
    V = np.stack([es ** 2, es ** 4, es ** 6], 1)
    cF = np.linalg.lstsq(V, np.array(F), rcond=None)[0][0]
    cG = np.linalg.lstsq(V, np.array(G), rcond=None)[0][0]
    return cF, cG


def predicted(n, coeffs):
    pf = pg = 0.0
    for k, a in coeffs.items():
        if k < 2:
            continue
        qk = n / 2 * (k * (k + n - 2) - 2 * n)
        nrm = a ** 2 / Ndim(n, k)
        lk = P(k, n, 0.0)
        pf -= qk * nrm
        pg -= qk * (n - 1) ** 2 * lk ** 2 * nrm
    return pf, pg


say("Multipliers: closed form of lambda_k = P_k^{(n)}(0) vs Gegenbauer values, n = 3..30, even k <= 200")
worst = 0.0
bound_ok = True
q_ok = True
for n in range(3, 31):
    for k in range(0, 201, 2):
        g = P(k, n, 0.0)
        worst = max(worst, abs(g - lam_closed(n, k)) / max(abs(g), 1e-300))
        if k >= 4:
            bound_ok &= (n - 1) * abs(g) <= 3 / (n + 1) * (1 + 1e-12)
            q_ok &= (k * (k + n - 2) - 2 * n) > 0
    assert abs((n - 1) * P(4, n, 0.0) - 3 / (n + 1)) < 1e-12 and abs((n - 1) * P(2, n, 0.0) + 1) < 1e-12
say(f"  max relative difference {worst:.1e}; (n-1)|lambda_k| <= 3/(n+1) for all even k >= 4: {bound_ok}; "
    f"q_k > 0 for even k >= 4: {q_ok}; (n-1) lambda_2 = -1 and (n-1) lambda_4 = 3/(n+1): True")
say()
say("Second-order coefficients of Psi(K)/Psi(B) and Psi(IK)/Psi(B): fitted from actual volumes vs Proposition D")
cases = [({4: 1.0}, "P4"), ({6: 1.0}, "P6"), ({8: 1.0}, "P8"),
         ({0: 0.7, 2: 0.5, 4: 1.0, 6: -0.6}, "0.7 + 0.5 P2 + P4 - 0.6 P6")]
worst_rel = 0.0
for n in (3, 4, 5, 6):
    for coeffs, name in cases:
        cF, cG = eps2_coeff(n, coeffs)
        pF, pG = predicted(n, coeffs)
        relF, relG = abs(cF - pF) / abs(pF), abs(cG - pG) / abs(pG)
        worst_rel = max(worst_rel, relF, relG)
        say(f"  n={n} phi={name:26s} Psi(K): fit {cF:+.8f} pred {pF:+.8f} | Psi(IK): fit {cG:+.8f} pred {pG:+.8f} | "
            f"difference coefficient fit {cG - cF:+.8f} pred {pG - pF:+.8f}")
say(f"  largest relative deviation of a fitted coefficient from Proposition D: {worst_rel:.1e}")
say()
say("Paper's quoted values (n = 3): k = 4: -21/9 = -2.33333, -21/16 = -1.31250; k = 6: -54/13 = -4.15385, "
    f"-(54/13)(25/64) = {-(54 / 13) * 25 / 64:.5f}")
open("propD_check.txt", "w").write("\n".join(out) + "\n")

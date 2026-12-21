"""Numerical evidence (not proof) for the low-frequency hypothesis (LF) of constructor_A.md, d = 3.

Radial Fourier formulas in R^3 (convention f^(xi) = int f(x) e^{-i x.xi} dx):
  sigma_T^2      = (2 pi)^{-3} 4 pi int_0^oo psi^(T r)^2 K^(r) r^2 dr
  (K*psi_T)(x)   = (2 pi)^{-3} 4 pi int_0^oo psi^(T r)   K^(r) sinc(r|x|) r^2 dr
  m_T(x)         = (K*psi_T)(x) / sigma_T^2
psi^ = j^4 with j(u) = 3(sin u - u cos u)/u^3, i.e. psi = (1_B*1_B)*(1_B*1_B)/vol^4:
radial, nonnegative, nonincreasing, supported in |x| <= 4, integral 1.

Kernels:
  ex(beta): q = (1+|x|^2)^{-beta/2}, q^(r) = (2pi)^{3/2} 2^{1-beta/2}/Gamma(beta/2) r^{(beta-3)/2} K_{(3-beta)/2}(r),
            K^ = q^^2; alpha = 2 beta - 3.  beta = 2: q^ = 2 pi^2 e^{-r}/r, K(x) = 2 pi^2 arctan(|x|/2)/|x|.
  gauss:    K(x) = exp(-|x|^2/2), K^(r) = (2pi)^{3/2} exp(-r^2/2)   (negative control: short range).
"""
import numpy as np
from scipy import integrate, special

TWO_PI3 = (2 * np.pi) ** 3


def j(u):
    u = np.asarray(u, dtype=float)
    out = np.empty_like(u)
    small = np.abs(u) < 1e-3
    us = u[small]
    out[small] = 1 - us**2 / 10 + us**4 / 280
    ul = u[~small]
    out[~small] = 3 * (np.sin(ul) - ul * np.cos(ul)) / ul**3
    return out


def psihat(u):
    return j(u) ** 4


def qhat_ex(r, beta):
    nu = (3 - beta) / 2
    c = (2 * np.pi) ** 1.5 * 2 ** (1 - beta / 2) / special.gamma(beta / 2)
    return c * r ** ((beta - 3) / 2) * special.kv(nu, r)


def Khat(r, kind, beta=None):
    if kind == "gauss":
        return (2 * np.pi) ** 1.5 * np.exp(-r**2 / 2)
    if kind == "ex" and beta == 2.0:
        return (2 * np.pi**2 * np.exp(-r) / r) ** 2
    return qhat_ex(r, beta) ** 2


def radial_int(f, T):
    """int_0^oo f(r) dr, split at the scales 1/T and 1 for accuracy (f is smooth on (0, oo))."""
    pts = sorted({1e-12, min(1.0, 1.0 / T), max(1.0, 1.0 / T), 10.0 / T + 10.0, 60.0 / T + 60.0})
    tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        tot += integrate.quad(f, a, b, limit=800, epsabs=0, epsrel=1e-10)[0]
    tot += integrate.quad(f, pts[-1], np.inf, limit=800, epsabs=0, epsrel=1e-10)[0]
    return tot


def sigma2(T, kind, beta=None):
    f = lambda r: psihat(T * r) ** 2 * Khat(r, kind, beta) * r**2
    return 4 * np.pi / TWO_PI3 * radial_int(f, T)


def Kpsi(T, x, kind, beta=None):
    f = lambda r: psihat(T * r) * Khat(r, kind, beta) * np.sinc(r * x / np.pi) * r**2
    return 4 * np.pi / TWO_PI3 * radial_int(f, T)


def K_direct_beta2(r):
    return 2 * np.pi**2 * np.arctan(r / 2) / r if r > 0 else np.pi**2


def K_from_fourier(r, kind, beta=None):
    if r == 0:
        f = lambda s: Khat(s, kind, beta) * s**2
        return 4 * np.pi / TWO_PI3 * radial_int(f, 1.0)
    f = lambda s: Khat(s, kind, beta) * s * np.sin(s * r) / r
    return 4 * np.pi / TWO_PI3 * radial_int(f, max(r, 1.0))


def main():
    print("== 1. Remark 1.3 kernel formula, d=3, beta=2: K(x) = 2 pi^2 arctan(|x|/2)/|x|, K(0) = pi^2")
    for r in [0.0, 0.5, 2.0, 10.0, 50.0]:
        print(f"  r={r:6.1f}  Fourier quadrature {K_from_fourier(r, 'ex', 2.0):.8f}   closed form {K_direct_beta2(r):.8f}")
    print("  r*K(r) increases to c_{3,2} = pi^3 =", np.pi**3, ":",
          [round(r * K_direct_beta2(r), 4) for r in [1, 10, 100, 1000]])

    I_lim = 2 * np.pi**2 * integrate.quad(lambda u: psihat(u) ** 2, 0, np.inf, limit=500)[0]
    U_lim = 2 * np.pi**2 * integrate.quad(lambda u: psihat(u), 0, np.inf, limit=500)[0]
    print("\n== 2. Example beta=2 (alpha=1): T*sigma_T^2 -> I, m_T(0) from 1 (T->0) to U(0)/I > 1 (T->oo)")
    print(f"  predicted limits: I = {I_lim:.6f}, U(0) = {U_lim:.6f}, U(0)/I = {U_lim / I_lim:.6f}")
    for T in [0.01, 0.1, 1.0, 10.0, 100.0, 1000.0]:
        s2 = sigma2(T, "ex", 2.0)
        m0 = Kpsi(T, 0.0, "ex", 2.0) / s2
        print(f"  T={T:8.2f}  T*sigma_T^2={T * s2:.6f}  m_T(0)={m0:.6f}  T*sigma_T={T * np.sqrt(s2):.4f}")

    print("\n== 3. (LF3) flatness for beta=2: eta(kappa,T) = sup_{|x|_oo<=T/kappa} |m_T(x)-m_T(0)|")
    print("  (radial, nonincreasing in |x| here, so the sup is at the corner |x| = sqrt(3) T/kappa)")
    for T in [100.0, 1000.0]:
        s2 = sigma2(T, "ex", 2.0)
        m0 = Kpsi(T, 0.0, "ex", 2.0) / s2
        row = []
        for kappa in [2.0, 4.0, 8.0, 16.0, 32.0]:
            x = np.sqrt(3) * T / kappa
            row.append((kappa, abs(Kpsi(T, x, "ex", 2.0) / s2 - m0)))
        print(f"  T={T:7.1f}: " + "  ".join(f"k={k:4.0f}: {e:.2e}" for k, e in row))

    print("\n== 4. Example beta=1.8 (alpha=0.6): K(r) r^{0.6} nondecreasing; T^0.6 sigma_T^2 converges")
    for r in [1.0, 5.0, 25.0, 125.0]:
        print(f"  r={r:6.1f}  r^0.6 K(r) = {r**0.6 * K_from_fourier(r, 'ex', 1.8):.6f}")
    for T in [1.0, 10.0, 100.0, 1000.0]:
        s2 = sigma2(T, "ex", 1.8)
        print(f"  T={T:7.1f}  T^0.6 sigma_T^2 = {T**0.6 * s2:.6f}   m_T(0) = {Kpsi(T, 0.0, 'ex', 1.8) / s2:.6f}")

    print("\n== 5. Negative control A: Gaussian kernel (short range). sigma_T^2 ~ T^{-3}: (LF1) fails for every alpha<2")
    for T in [1.0, 10.0, 100.0]:
        s2 = sigma2(T, "gauss")
        print(f"  T={T:6.1f}  T^3 sigma_T^2={T**3 * s2:.6f}  T^1.99 sigma_T^2={T**1.99 * s2:.3e}  T*sigma_T={T * np.sqrt(s2):.4f}")

    print("\n== 6. Negative control B: beta=2.6 (alpha=2.2>=2). T^2.2 sigma_T^2 converges but T*sigma_T -> 0,")
    print("   so the level-shift gain R^d sigma_{kappa R} is o(R^{d-1}) and the argument of Section 5 gives nothing")
    for T in [1.0, 10.0, 100.0, 1000.0]:
        s2 = sigma2(T, "ex", 2.6)
        print(f"  T={T:7.1f}  T^2.2 sigma_T^2={T**2.2 * s2:.6f}  T*sigma_T={T * np.sqrt(s2):.4f}")


if __name__ == "__main__":
    main()

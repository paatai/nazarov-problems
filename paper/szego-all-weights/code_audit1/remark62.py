# Curated by Paata Ivanisvili
# Remark 6.2: A = x^2, k = 1, b(z) = z^2+1.  sigma_s = (A/rho) sigma_0, rho = r(x-lam)(x-conj lam) (no point mass).
# m_s = (q - A zeta)/rho with a real polynomial q; numerator/denominator of (m+zeta)/(m+1/zeta) as polynomials in zeta; common zeros.
import numpy as np
np.set_printoptions(precision=6, suppress=True, linewidth=160)
def poly_in_zeta(cx, deg):
    """zeta^deg * P(zeta+1/zeta), P given by ascending coefficients; returned as ascending coefficients in zeta"""
    out = np.zeros(2 * deg + 1); base = np.array([1.0])
    zz = np.array([1.0, 0, 1.0])
    for i, c in enumerate(cx):
        p = np.array([1.0])
        for _ in range(i): p = np.convolve(p, zz)
        p = np.concatenate([np.zeros(deg - i), p]); out[:len(p)] += c * p
    return out
print("Curated by Paata Ivanisvili")
for lam in (0.02 + 0.03j, 0.002 + 0.003j):
    r = 1.0
    rho = r * np.array([abs(lam) ** 2, -2 * lam.real, 1.0]); A = np.array([0, 0, 1.0])
    z = lam / 2 - 1j * np.sqrt(1 - lam ** 2 / 4)                       # q(lam) = A(lam) zeta(lam): no pole of m at lam in the upper half plane
    val = lam ** 2 * z; q1 = val.imag / lam.imag; q0 = val.real - q1 * lam.real
    q = np.array([q0, q1])
    Q, AA, RR = poly_in_zeta(q, 2), poly_in_zeta(A, 2), poly_in_zeta(rho, 2)
    sh = lambda p, k: np.concatenate([np.zeros(k), p])
    L = 8; pad = lambda p: np.pad(p, (0, L - len(p)))
    den = pad(sh(Q, 1)) - pad(sh(AA, 2)) + pad(RR)                     # zeta (q - A zeta) + rho, times zeta^2
    num = pad(sh(Q, 1)) + pad(sh(RR, 2)) - pad(sh(AA, 2))              # zeta (q + (rho - A) zeta), times zeta^2
    rd, rn = np.roots(den[::-1]), np.roots(num[::-1])
    common = [x for x in rd if np.min(np.abs(rn - x)) < 1e-6]
    rest = [x for x in rd if np.min(np.abs(rn - x)) >= 1e-6]
    g = np.real(np.poly(rest))                                          # monic, descending
    print("lambda", lam, "| common zeros:", np.round(common, 4), "| reduced denominator, monic (descending):", g, "| b(z)(1-z^2) = -(z^4-1) -> monic z^4 - 1")

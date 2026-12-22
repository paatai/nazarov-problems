# Direct test of the key lemma (Lemma 2) and of Lemma 1 for small r and m:
#   A = E exp(-(2-eta) m U(r))                       (Monte Carlo)
#   B = E prod_{j<m} |F(r w^j)|^{-(2-eta)}           (Monte Carlo on the m values)
#   C = (det Sigma)^{-1} (Lambda^{eta/2} Gamma(eta/2))^m , Lambda = m e^{R}
#   D = prod_{k in W} b_k^{-2} * exp(m eta R/2) * Gamma(eta/2)^m     (the bound used in the report)
# The lemma says A <= B <= C <= D.  For m=1: B = Gamma(eta/2) e^{-(1-eta/2)R} exactly.
# U(r) is computed exactly from the zeros (Jensen): U(r) = log|zeta_0| + sum_{|z_j|<r} log(r/|z_j|).
import numpy as np
from scipy.special import gammaln, gamma

rng = np.random.default_rng(7)
nsim = 6000


def zeros(z):
    D = z.shape[1]
    C = np.zeros((z.shape[0], D - 1, D - 1), complex)
    i = np.arange(D - 2)
    C[:, i + 1, i] = np.sqrt(i + 1)
    C[:, :, -1] -= np.sqrt(D - 1) * z[:, :-1] / z[:, -1:]
    return np.abs(np.linalg.eigvals(C))


print("r    m  eta |  log A (s.e.)    log B (s.e.)    log C     log D")
for r in [1.0, 1.5, 2.0]:
    R = r * r
    D = int(R + 9 * r + 14)
    k = np.arange(D)
    b2 = np.exp(k * np.log(R) - gammaln(k + 1))
    z = (rng.standard_normal((nsim, D)) + 1j * rng.standard_normal((nsim, D))) / np.sqrt(2)
    a = zeros(z)
    U = np.log(np.abs(z[:, 0])) + np.where(a < r, np.log(r / a), 0).sum(axis=1)
    # check of Jensen's formula against a fine trapezoidal mean
    th = np.exp(2j * np.pi * np.arange(4096) / 4096)
    Ut = np.log(np.abs((z[:200] * np.sqrt(b2)) @ (th[None, :] ** k[:, None]))).mean(axis=1)
    err = np.median(np.abs(Ut - U[:200]))
    for m in [1, 2, 3, 4]:
        w = (z * np.sqrt(b2)) @ np.exp(2j * np.pi * np.outer(k, np.arange(m)) / m)
        lam = np.array([m * b2[k % m == s].sum() for s in range(m)])
        W = max((tuple(range(i, i + m)) for i in range(int(R) + 3)), key=lambda t: np.log(b2[list(t)]).sum())
        for eta in [0.6, 1.0]:
            q = 2 - eta
            xa, xb = np.exp(-q * m * U), np.prod(np.abs(w) ** (-q), axis=1)
            la, lb = np.log(xa.mean()), np.log(xb.mean())
            lc = -np.log(lam).sum() + m * (eta / 2 * (np.log(m) + R) + np.log(gamma(eta / 2)))
            ld = -np.log(b2[list(W)]).sum() + m * (eta * R / 2 + np.log(gamma(eta / 2)))
            extra = "  exact B: %.3f" % (np.log(gamma(eta / 2)) - (1 - eta / 2) * R) if m == 1 else ""
            print("%.1f  %d  %.1f | %7.3f (%.3f)  %7.3f (%.3f)  %7.3f  %7.3f%s" % (r, m, eta, la, xa.std() / xa.mean() / nsim**0.5, lb, xb.std() / xb.mean() / nsim**0.5, lc, ld, extra))
            assert la <= lc + 1e-9 and lc <= ld + 1e-9
    print("     median |U(Jensen)-U(trapezoid)| = %.1e ;  max_B [P{U>=R/2+B} - e^{1-e^{2B}/2}] = %.3f (must be <=0 for B>0.35)" % (err, max((U >= R / 2 + B).mean() - np.exp(1 - np.exp(2 * B) / 2) for B in np.arange(0.35, 1.6, 0.05))))

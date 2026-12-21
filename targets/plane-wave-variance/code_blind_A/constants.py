"""Constants used in blind_reconstruction_A.md (evidence only, not used in any proof).

1. Lemma 3.1 / 3.2: q, C_M, the radius 3*cosh(beta)+kappa, C_J, C_B.
2. Lemma 3.3: small-ball constants C_m = 2^m (2 pi)^(-m/2) det(Sigma_m)^(-1/2).
3. (H2): the best Agmon-Hormander constant sup_{n, rho>=1} (1/rho) * ||e_n||^2_{L^2(D(rho))},
   where ||e_{n,c}||^2_{L^2(D(rho))} = 2 pi int_0^rho J_n(r)^2 r dr (n >= 1) and e_0 gives the same with n = 0.
   The restriction map H -> L^2(D(0,rho)) is diagonal in the basis e_k (angular orthogonality), so this sup is the
   exact constant for discs centred at 0, hence (translation invariance) for all discs.
"""
import numpy as np
from scipy.special import jv, jn_zeros
from scipy.integrate import quad


def lemma31():
    beta, kappa = 1.5, 28.5
    q = 9 * np.e * np.sinh(beta) / (2 * kappa)
    logCM = kappa - np.log(1 - q)
    radius = 3 * np.cosh(beta) + kappa
    ell, p = np.pi / 9, 4
    K = [beta / ell * np.exp(np.pi * (2 * abs(j) + 1) * ell / beta) for j in range(-p, p + 1)]
    CJ = sum(1 + k for k in K) / np.log(beta / (2 * ell))
    j01 = jn_zeros(0, 1)[0]
    CB = 9 / j01**2 + CJ * logCM
    print("Lemma 3.1: beta=%.2f kappa=%.2f q=%.4f log C_M=%.3f radius=%.3f (<36)" % (beta, kappa, q, logCM, radius))
    print("Lemma 3.2: (2p+1)ell=%.4f (>= pi=%.4f), beta/(2 ell)=%.4f, C_J=%.4e, C_B=%.4e" %
          ((2 * p + 1) * ell, np.pi, beta / (2 * ell), CJ, CB))
    print("j_{0,1}=%.6f  pi j_{0,1}^2=%.4f  1/j_{0,1}^2=%.4f" % (j01, np.pi * j01**2, 1 / j01**2))


def small_ball(mmax=12):
    print("Lemma 3.3: small-ball constants (w_j = 2.5 exp(2 pi i j/m))")
    for m in range(1, mmax + 1):
        w = 2.5 * np.exp(2j * np.pi * np.arange(1, m + 1) / m)
        S = jv(0, np.abs(w[:, None] - w[None, :]))
        ev = np.linalg.eigvalsh(S)
        logdet = np.sum(np.log(ev))
        logCm = m * np.log(2) - 0.5 * m * np.log(2 * np.pi) - 0.5 * logdet
        print("  m=%2d  min eig=%.3e  log det=%9.3f  log C_m=%9.3f  C_m^(2/m)=%.3e" %
              (m, ev.min(), logdet, logCm, np.exp(2 * logCm / m)))


def agmon_hormander(nmax=120, rhos=None):
    if rhos is None:
        rhos = np.concatenate([np.linspace(1, 20, 191), np.linspace(21, 150, 130)])
    best = (0, None, None)
    for n in range(0, nmax + 1):
        # cumulative integral of J_n(r)^2 r on a fine grid
        r = np.linspace(0, rhos.max(), 60001)
        f = jv(n, r) ** 2 * r
        cum = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(r))])
        vals = 2 * np.pi * np.interp(rhos, r, cum) / rhos
        i = np.argmax(vals)
        if vals[i] > best[0]:
            best = (vals[i], n, rhos[i])
    print("(H2): sup_{n<=%d, 1<=rho<=%g} (2pi/rho) int_0^rho J_n^2 r dr = %.4f at n=%d, rho=%.2f"
          % (nmax, rhos.max(), best[0], best[1], best[2]))
    # large-rho limit is 2 (int_0^rho J_n^2 r dr ~ rho/pi)
    for n in (0, 1, 10, 50):
        v = 2 * np.pi * quad(lambda t: jv(n, t) ** 2 * t, 0, 150, limit=2000)[0] / 150
        print("  n=%3d rho=150: %.4f" % (n, v))


if __name__ == "__main__":
    lemma31()
    small_ball()
    agmon_hormander()

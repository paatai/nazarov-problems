# Curated by Paata Ivanisvili
"""Second variation of statement (M)_{N,k} (Section 7.1) at the extremal phi_0.

chi = phi_0 (1 + eps h), <h> = 0 on S^N (stereographic projection), q = N/k, p = 2N/(2N-k):
   ||R_chi||_q / R_0      = 1 + eps^2 ( sum_l e_l <h_l^2> + 2(q-1) <a^2> ) + ...,   a(e) = (1/R_0) int r^{k-1} m(r) hat(phi_0 h)(r e) dr
   ||chi||_p^2 / ||phi_0||_p^2 = 1 + eps^2 (p-1) sum_l <h_l^2> + ...,   e_l = Gamma(l+k/2)Gamma(N-k/2)/(Gamma(k/2)Gamma(l+N-k/2)).
For the O(N)-type Y_{2j} let a = (sum_l g_l h_l) Y.  (M) holds to second order iff  S_j = 2(q-1) sum_l g_l^2/(p-1-e_l) <= 1 for all j>=1.
Affine invariance forces S_1 >= 1, so (M) can only hold if S_1 = 1.  g_l is an explicit one-dimensional integral (Weber-Schafheitlin).
"""
import numpy as np
from math import lgamma, pi, exp, log
from scipy.special import roots_legendre, eval_gegenbauer, hyp2f1, gammaln
E = lambda *a: exp(sum(a))


def S(N, k, j, lmax=400, nq=6000):
    al = (2 * N - k) / 2; p = 2 * N / (2 * N - k); q = N / k
    x, w = roots_legendre(nq); v = pi * (x + 1) / 2; w = w * pi / 2           # v = polar angle on S^N, s = tan(v/2)
    s = np.tan(v / 2); ds = w * 0.5 * (1 + s * s)
    phi0 = (1 + s * s) ** (-al)

    def Kj(j):
        c = exp((al - k / 2) * log(pi) - lgamma(al) + lgamma(N / 2 + j) + lgamma(j + k / 2) - lgamma(N / 2 + 2 * j))
        # Pfaff: 2F1(a,b;c;-s^2) = (1+s^2)^{-b} 2F1(c-a,b;c;s^2/(1+s^2))
        a_, b_, c_ = N / 2 + j, j + k / 2, N / 2 + 2 * j
        return c * s ** (2 * j) * (1 + s * s) ** (-b_) * hyp2f1(c_ - a_, b_, c_, s * s / (1 + s * s))
    R0 = (phi0 * s ** (N - 1) * Kj(0) * ds).sum()
    m = 2 * j; tot = 0; parts = []
    K = Kj(j); wN = np.sin(v) ** (N - 1) * w; wN /= wN.sum()                  # normalised measure of the polar angle on S^N
    for l in range(max(m, 2), lmax):
        eta = np.sin(v) ** m * eval_gegenbauer(l - m, m + (N - 1) / 2, np.cos(v)) if l - m >= 0 else None
        nrm = (wN * eta ** 2).sum(); eta = eta / np.sqrt(nrm)
        g = (phi0 * eta * s ** (N - 1) * K * ds).sum() / R0
        el = exp(lgamma(l + k / 2) + lgamma(N - k / 2) - lgamma(k / 2) - lgamma(l + N - k / 2))
        t = 2 * (q - 1) * g * g / (p - 1 - el); tot += t; parts.append(t)
    return tot, parts


if __name__ == "__main__":
    # R_0 against D_{N,k}||phi_0||^2 is checked in check_section7.py
    for N, k in [(2, 1), (4, 2), (4, 1), (6, 2), (6, 3), (7, 3), (2, .5), (2, 1.5), (3, 2), (4, 3), (5, 3), (5, 4), (8, 5)]:
        r = []
        for j in (1, 2, 3, 4):
            t1, _ = S(N, k, j, 100, 3000); t2, pr = S(N, k, j, 200, 3000)
            r.append(f"S_{j}={t2:.5f}({t2 - t1:+.0e})")
        print(f"(N,k)=({N},{k}) {'k<=N/2' if 2 * k <= N else 'OPEN  '}: " + "  ".join(r), flush=True)

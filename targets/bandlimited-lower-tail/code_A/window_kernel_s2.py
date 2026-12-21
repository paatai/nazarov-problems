"""Sanity check of Lemma W(b) / Corollary W' on the round unit sphere S^2 (area 4*pi).

Window kernel  W_T(theta) = sum_{n : T - eta <= sqrt(n(n+1)) <= T} (2n+1)/(4 pi) P_n(cos theta),
D_T = sum (2n+1),  s_T^2 = D_T / (4 pi).
Corollary W' predicts  sup_{T theta <= r0} |W_T(theta)/s_T^2 - J_0(T theta)| -> 0  when eta -> oo, eta = o(T),
with error O(1/eta + eta/T).  Also checks the band case alpha = 1/2 against
kappa_alpha(r) = Psi_alpha(r)/Psi_alpha(0) = 2 (J_1(r)/r - alpha^2 J_1(alpha r)/(alpha r)) / (1 - alpha^2) in m = 2.

Run:  nice -n 10 python3 window_kernel_s2.py > window_kernel_s2.txt
"""
import numpy as np
from scipy.special import j0, j1


def legendre_table(nmax, x):
    """P_0..P_nmax at the points x (three-term recurrence)."""
    P = np.empty((nmax + 1, x.size))
    P[0] = 1.0
    if nmax >= 1:
        P[1] = x
    for n in range(1, nmax):
        P[n + 1] = ((2 * n + 1) * x * P[n] - n * P[n - 1]) / (n + 1)
    return P


def kernel_ratio(T, lo, r):
    """B_T(theta)/s_T^2 at theta = r/T for the band lo <= t_n <= T, t_n = sqrt(n(n+1))."""
    nmax = int(T) + 2
    n = np.arange(nmax + 1)
    t = np.sqrt(n * (n + 1.0))
    sel = (t >= lo) & (t <= T)
    theta = r / T
    P = legendre_table(nmax, np.cos(theta))
    w = (2 * n + 1) * sel
    D = w.sum()
    return (w[:, None] * P).sum(axis=0) / D, D


def kappa_band(alpha, r):
    r = np.where(r == 0, 1e-12, r)
    a = alpha
    return 2.0 * (j1(r) / r - a * a * j1(a * r) / (a * r)) / (1 - a * a)


def main():
    r = np.linspace(0.0, 10.0, 401)
    print("# Window kernels on round S^2: max_{0<=T theta<=10} |W_T/s_T^2 - J_0(T theta)|")
    print("# T      beta   eta      D_T       2*eta*T   max_err   1/eta+eta/T")
    for T in [200.0, 800.0, 3200.0, 12800.0]:
        for beta in [0.3, 0.5, 0.7, 0.9]:
            eta = T ** beta
            ratio, D = kernel_ratio(T, T - eta, r)
            err = np.max(np.abs(ratio - j0(r)))
            print("%7.0f  %4.1f  %8.2f  %9d  %9.0f  %8.4f  %8.4f" % (T, beta, eta, D, 2 * eta * T, err, 1 / eta + eta / T))
    print("# Band alpha = 1/2: max_{0<=T theta<=10} |B_T/s_T^2 - kappa_{1/2}(T theta)|")
    for T in [200.0, 800.0, 3200.0, 12800.0]:
        ratio, D = kernel_ratio(T, 0.5 * T, r)
        err = np.max(np.abs(ratio - kappa_band(0.5, r)))
        print("%7.0f  alpha=0.5  D_T=%9d  (2pi)^-2*|A|*4pi*T^2=%11.0f  max_err=%8.5f" % (T, D, 0.75 * T * T, err))


if __name__ == "__main__":
    main()

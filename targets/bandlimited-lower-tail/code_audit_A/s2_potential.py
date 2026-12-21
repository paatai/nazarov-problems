"""Check of Lemma W with a non-constant potential: P = -Delta + V on the round unit S^2, V = c z^2 (z = cos theta).

V is zonal, so P preserves each azimuthal mode k; on span{Y_n^k : n >= |k|} the operator z is tridiagonal,
z Y_n^k = A(n+1,k) Y_{n+1}^k + A(n,k) Y_{n-1}^k with A(n,k) = sqrt((n^2-k^2)/((2n-1)(2n+1))), so P is the matrix
diag(n(n+1)) + c Z^2 (Galerkin, degrees n <= N = T + 12; the coupling is n <-> n +- 2 only).

V splits the degree-n eigenspace into a cluster of width about c/2 in lambda, whose members with large |k|
(equatorial) have the smaller eigenvalues.  The stress test puts the top edge T of the window at the centre of a
cluster, T^2 = n(n+1) + c/4, so that half a cluster, about T functions with a latitude-dependent profile, is
included; the bottom edge lies between clusters.  Lemma W predicts B_T(x,x)/s_T^2 = 1 + O(1/eta + eta/T)
uniformly in x, and K(x0, x)/s_T^2 = J_0(T d) + O(1/eta + eta/T) for d <= 10/T: V must enter only the remainder.
Negative control: the bounded window (half a cluster only), where the latitude dependence is of order one.

Output columns: max over latitudes of |B/s^2 - 1| (diag), and max over 0 < Td <= 10 along a meridian and a
parallel through theta0 = 1 of |K/s^2 - J_0(Td)| (offdiag).

Run:  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -B s2_potential.py > s2_potential.txt
"""
import numpy as np
from scipy.special import j0
from scipy.linalg import eigh_tridiagonal, eigh

THETA_DIAG = np.linspace(0.02, np.pi / 2, 40)
THETA0 = 1.0
RS = np.linspace(0.25, 10.0, 40)


def plm_fixed_k(k, N, theta):
    """Normalized associated Legendre functions Pbar_n^k(theta), n = k..N (Y_n^k = Pbar_n^k e^{ik phi})."""
    x, s = np.cos(theta), np.sin(theta)
    logc = 0.5 * np.log((2 * k + 1) / (4 * np.pi)) + 0.5 * np.sum(np.log((2 * np.arange(1, k + 1) - 1)
                                                                          / (2 * np.arange(1, k + 1))))
    with np.errstate(divide="ignore"):
        pkk = np.exp(logc + k * np.log(s))
    P = np.zeros((N - k + 1, theta.size))
    P[0] = pkk
    if N > k:
        P[1] = x * np.sqrt(2 * k + 3) * pkk
    for n in range(k + 2, N + 1):
        a = np.sqrt((4.0 * n * n - 1) / (n * n - k * k))
        b = np.sqrt(((n - 1.0) ** 2 - k * k) / (4.0 * (n - 1) ** 2 - 1))
        P[n - k] = a * (x * P[n - k - 1] - b * P[n - k - 2])
    return P


def block(k, N, c):
    """Matrix of -Delta + c z^2 on span{Y_n^k : k <= n <= N}."""
    n = np.arange(k, N + 2, dtype=float)
    off = np.sqrt(((n[:-1] + 1) ** 2 - k * k) / ((2 * n[:-1] + 1) * (2 * n[:-1] + 3)))
    Z = np.diag(off, 1) + np.diag(off, -1)
    H = np.diag(n * (n + 1)) + c * (Z @ Z)
    return H[:-1, :-1]


def kernels(T, lo, c):
    """Diagonal B(theta) on THETA_DIAG, off-diagonal K along meridian and parallel at THETA0, and D_T."""
    N = int(T) + 12
    d = RS / T
    th_mer = THETA0 + d
    cosdphi = (np.cos(d) - np.cos(THETA0) ** 2) / np.sin(THETA0) ** 2
    dphi = np.arccos(np.clip(cosdphi, -1, 1))
    thetas = np.concatenate([THETA_DIAG, [THETA0], th_mer])
    B = np.zeros(THETA_DIAG.size)
    Kmer = np.zeros(RS.size)
    Kpar = np.zeros(RS.size)
    D = 0
    for k in range(0, N + 1):
        H = block(k, N, c)
        lam, vec = eigh(H)
        sel = (lam >= lo * lo) & (lam <= T * T)
        if not sel.any():
            continue
        mult = 1 if k == 0 else 2
        D += mult * sel.sum()
        P = plm_fixed_k(k, N, thetas)
        U = vec[:, sel].T @ P
        B += mult * np.sum(U[:, :THETA_DIAG.size] ** 2, axis=0)
        u0 = U[:, THETA_DIAG.size]
        Kmer += mult * (u0[:, None] * U[:, THETA_DIAG.size + 1:]).sum(axis=0)
        Kpar += (u0 ** 2).sum() * (2 * np.cos(k * dphi) if k > 0 else 1.0)
    s2 = D / (4 * np.pi)
    return B / s2, Kmer / s2, Kpar / s2, D


def main():
    c = 40.0
    print("# Round S^2, P = -Delta + c z^2, c = %.0f.  Window lo <= sqrt(lambda) <= T, T^2 = n(n+1) + c/4 (cluster centre)," % c)
    print("# lo^2 = m(m+1) - m with m = n - round(eta) (between clusters).")
    print("# %4s %-8s %6s %8s %10s %10s %10s %12s" % ("n", "eta", "eta", "D_T", "diag", "off_mer", "off_par", "1/eta+eta/T"))
    for n in [40, 80, 160, 320]:
        T = np.sqrt(n * (n + 1) + c / 4)
        for name, eta in [("T^0.5", T ** 0.5), ("T^0.7", T ** 0.7), ("1/2clus", None)]:
            if eta is None:
                lo = np.sqrt(n * (n + 1) - n)
                eta_eff = T - lo
            else:
                m = n - int(round(eta))
                lo = np.sqrt(m * (m + 1) - m)
                eta_eff = T - lo
            Bn, Km, Kp, D = kernels(T, lo, c)
            print("  %4d %-8s %6.2f %8d %10.5f %10.5f %10.5f %12.4f" % (
                n, name, eta_eff, D, np.max(np.abs(Bn - 1)), np.max(np.abs(Km - j0(RS))), np.max(np.abs(Kp - j0(RS))),
                1 / eta_eff + eta_eff / T))
    print("# Controls at n = 160, eta = T^0.5: c = 0 (round sphere: diag must be ~0), and the same window with the")
    print("# top edge between clusters (T^2 = n(n+1) + n), where V's clusters are complete.")
    n = 160
    for label, cc, T in [("c=0, centre", 0.0, np.sqrt(n * (n + 1) + c / 4)),
                         ("c=40, between", c, np.sqrt(n * (n + 1) + n))]:
        m = n - int(round(np.sqrt(T)))
        lo = np.sqrt(m * (m + 1) - m)
        Bn, Km, Kp, D = kernels(T, lo, cc)
        print("  %-14s D_T=%7d diag=%.5f off_mer=%.5f off_par=%.5f" % (label, D, np.max(np.abs(Bn - 1)),
                                                                     np.max(np.abs(Km - j0(RS))),
                                                                     np.max(np.abs(Kp - j0(RS)))))


if __name__ == "__main__":
    main()

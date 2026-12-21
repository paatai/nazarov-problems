"""Independent check of Lemma W / Corollary W' on the round unit sphere S^2 (area 4 pi, V = 0).

Eigenvalues n(n+1), multiplicity 2n+1, frequency t_n = sqrt(n(n+1)).  The kernel of the spectral window
{n : lo <= t_n <= T} at geodesic angle theta is (4 pi)^{-1} sum (2n+1) P_n(cos theta).  It is computed here through the
Christoffel-Darboux closed form
    S_N(x) := sum_{n<=N} (2n+1) P_n(x) = (N+1) (P_N(x) - P_{N+1}(x)) / (1 - x),
so only P_N, P_{N+1} are needed (a different computation from code_A, which sums the series term by term).

Comparisons at r = T*theta in (0, 10]:
  err_J0   : |K/K(0) - J_0(r)|                    (Corollary W': -> 0 iff eta -> oo and eta/T -> 0)
  err_ann  : |K/K(0) - kappa_a(r)|, a = lo/T      (exact Euclidean annulus main term of Hormander's law;
                                                    Lemma W predicts O(1/eta) for every eta, even eta = cT)
Negative controls:
  eta = c T (c = 1/4, 1/2): err_J0 must stay bounded below, err_ann must still -> 0;
  eta = 1/2 (bounded window, about one cluster): err_J0 must not -> 0;
  'SW literal' e(y) = e^{2 pi i y}: |K/K(0) - J_0(2 pi r)| must not -> 0;
  Weyl constant: D_T / [(2pi)^{-2} Vol |annulus| T^2] -> 1, and without (2pi)^{-2} the ratio is 1/(4 pi^2).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 -B s2_windows.py > s2_windows.txt
"""
import numpy as np
from scipy.special import j0, j1


def legendre_pair(N, x):
    """(P_N(x), P_{N+1}(x)) by the three-term recurrence."""
    p0, p1 = np.ones_like(x), x.copy()
    if N == 0:
        return p0, p1
    for n in range(1, N + 1):
        p0, p1 = p1, ((2 * n + 1) * x * p1 - n * p0) / (n + 1)
    return p0, p1


def S(N, x):
    if N < 0:
        return np.zeros_like(x)
    pN, pN1 = legendre_pair(N, x)
    return (N + 1) * (pN - pN1) / (1.0 - x)


def window(T, lo):
    """Degrees n_lo..n_hi with lo <= sqrt(n(n+1)) <= T."""
    n_hi = int(np.floor((-1 + np.sqrt(1 + 4 * T * T)) / 2))
    while n_hi * (n_hi + 1) > T * T:
        n_hi -= 1
    n_lo = int(np.ceil((-1 + np.sqrt(1 + 4 * lo * lo)) / 2)) if lo > 0 else 0
    while n_lo > 0 and (n_lo - 1) * n_lo >= lo * lo:
        n_lo -= 1
    return n_lo, n_hi


def kappa_annulus(a, r):
    """Normalized Fourier transform of the indicator of {a <= |xi| <= 1} in R^2 (a = 0: disc)."""
    if a == 0:
        return 2 * j1(r) / r
    return 2 * (j1(r) / r - a * a * j1(a * r) / (a * r)) / (1 - a * a)


def normalized_kernel(T, lo, r):
    n_lo, n_hi = window(T, lo)
    x = np.cos(r / T)
    K = S(n_hi, x) - S(n_lo - 1, x)
    D = (n_hi + 1) ** 2 - n_lo ** 2
    return K / D, D, n_lo, n_hi


def main():
    r = np.linspace(0.025, 10.0, 400)
    print("# Round S^2, windows lo = T - eta <= t_n <= T.  max over 0 < T*theta <= 10.")
    print("# %7s %-9s %9s %11s %9s %9s %9s %9s %9s" % ("T", "eta", "eta", "D_T", "D/Weyl", "err_J0", "err_ann",
                                                     "eta*e_ann", "err_SWlit"))
    for T in [200.0, 800.0, 3200.0, 12800.0, 51200.0]:
        cases = [("T^0.3", T ** 0.3), ("T^0.5", T ** 0.5), ("T^0.7", T ** 0.7), ("T^0.9", T ** 0.9),
                 ("T^0.95", T ** 0.95), ("T/4", T / 4), ("T/2", T / 2)]
        for name, eta in cases:
            lo = T - eta
            k, D, n_lo, n_hi = normalized_kernel(T, lo, r)
            weyl = (T * T - lo * lo)  # (2pi)^{-2} * 4pi * pi (T^2 - lo^2)
            a = lo / T
            e_j0 = np.max(np.abs(k - j0(r)))
            e_ann = np.max(np.abs(k - kappa_annulus(a, r)))
            e_sw = np.max(np.abs(k - j0(2 * np.pi * r)))
            print("  %7.0f %-9s %9.2f %11d %9.5f %9.5f %9.5f %9.3f %9.4f" % (T, name, eta, D, D / weyl, e_j0, e_ann,
                                                                       eta * e_ann, e_sw))
    print("# Weyl constant without (2pi)^{-2}: D_T / (4pi * pi (T^2 - lo^2)) -> 1/(4 pi^2) = %.5f (negative control)"
          % (1 / (4 * np.pi ** 2)))
    print("# Bounded windows eta = 1/2 (negative control for the counting part of Lemma W(b)):")
    print("#   T integer: [T-1/2, T] contains no t_n (t_n lies in (n, n+1/2)), so D_T = 0;")
    print("#   T = n+1/2: one eigenspace (degree n), D_T = 2n+1 ~ 2 x Weyl, while K/K(0) = P_n -> J_0 (Mehler-Heine).")
    for n in [200, 800, 3200, 12800]:
        for T in [float(n), n + 0.5]:
            lo = T - 0.5
            n_lo, n_hi = window(T, lo)
            D = max(0, (n_hi + 1) ** 2 - n_lo ** 2)
            if D == 0:
                print("  T=%9.1f  D_T=0 (empty window)" % T)
                continue
            k, D, _, _ = normalized_kernel(T, lo, r)
            print("  T=%9.1f  degrees %d..%d  D_T=%6d  D/Weyl=%.4f  err_J0=%.5f" % (T, n_lo, n_hi, D, D / (T * T - lo * lo),
                                                                             np.max(np.abs(k - j0(r)))))
    print("# Bands alpha*T <= t_n <= T: max over 0 < T*theta <= 10 of |K/K(0) - kappa_alpha(T theta)|")
    for T in [200.0, 800.0, 3200.0, 12800.0]:
        row = []
        for alpha in [0.0, 0.5, 0.9]:
            k, D, _, _ = normalized_kernel(T, alpha * T, r)
            row.append(np.max(np.abs(k - kappa_annulus(alpha, r))))
            row.append(D / (T * T * (1 - alpha ** 2)))
        print("  T=%7.0f  a=0: err=%.2e D/Weyl=%.5f   a=0.5: err=%.2e D/Weyl=%.5f   a=0.9: err=%.2e D/Weyl=%.5f"
              % (T, *row))


if __name__ == "__main__":
    main()

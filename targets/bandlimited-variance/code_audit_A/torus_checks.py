"""Independent checks of the band kernel on flat 2-tori (audit of constructor_A.md).

Torus R^2 / (2*pi*Z x 2*pi*b*Z), b = sqrt(2) (non-square lattice), V = 0, kappa = 4.
Eigenfunctions e^{i<xi,x>}, xi = (k1, k2/b), eigenvalue |xi|^2; band alpha^2 T^2 <= |xi|^2 <= T^2.
K(x, y) = vol^{-1} sum_band e^{i<xi, x-y>} is translation invariant, so two-point quantities are
functions of z = x - y. They are evaluated EXHAUSTIVELY on a grid of the whole torus by inverse FFT
(grid spacing about 1 in rescaled units u = kappa*T*x; the band's top frequency is 1/kappa in these units).

(a) local limit: normalized kernel at rescaled distance D <= 4 vs the annulus kernel (Bessel J_1);
(b) far decorrelation (Proposition 4.3): largest |entry| of Cov(J(0), J(z)) / K(0) over rescaled distance >= R,
    J = (f, grad_u f);
(c) min over rescaled distance in [r, 64] of det Cov(J(0), J(z)) / det(Var J)^2;
(d) negative control: monochromatic band |xi|^2 = n on the square torus: f(x+(pi,pi)) = (-1)^n f(x), so the
    normalized correlation at (pi,pi) is +-1 at rescaled distance 4*pi*sqrt(2n), for every n.
"""
import numpy as np
from scipy.special import j1
from scipy import fft as sfft

KAPPA = 4.0


def band_indicator(T, alpha, b, n1, n2):
    k1 = sfft.fftfreq(n1, 1.0 / n1)
    k2 = sfft.fftfreq(n2, 1.0 / n2)
    K1, K2 = np.meshgrid(k1, k2, indexing="ij")
    xi1, xi2 = K1, K2 / b
    r2 = xi1 ** 2 + xi2 ** 2
    ind = ((r2 >= (alpha * T) ** 2) & (r2 <= T ** 2)).astype(float)
    return ind, xi1, xi2


def jet_fields(T, alpha, b, n1, n2):
    """Return dict of the 6 distinct entries of Cov(J(0), J(z))/K(0) on the grid z_ij = (P1 i/n1, P2 j/n2)."""
    s = KAPPA * T
    ind, xi1, xi2 = band_indicator(T, alpha, b, n1, n2)
    n0 = ind.sum()
    ifft = lambda a: sfft.ifft2(a, workers=2) * (n1 * n2) / n0
    out = {}
    out["ff"] = ifft(ind).real
    out["f1"] = ifft(ind * (1j * xi1)).real / s      # E f(0) d_1 f(z)
    out["f2"] = ifft(ind * (1j * xi2)).real / s
    out["11"] = ifft(ind * xi1 * xi1).real / s ** 2  # E d_1 f(0) d_1 f(z)
    out["12"] = ifft(ind * xi1 * xi2).real / s ** 2
    out["22"] = ifft(ind * xi2 * xi2).real / s ** 2
    return out, n0


def annulus_kernel(D, alpha):
    a, bb = alpha / KAPPA, 1.0 / KAPPA
    D = np.maximum(D, 1e-12)
    return (bb * j1(bb * D) - a * j1(a * D)) / D / ((bb ** 2 - a ** 2) / 2)


def run_torus(b, label):
    P1, P2 = 2 * np.pi, 2 * np.pi * b
    print(f"\n##### {label}: R^2/(2pi Z x 2pi*{b:.6f} Z), V=0, kappa=4")
    for alpha in (0.0, 0.5):
        print(f"\n=== alpha = {alpha} ===")
        for T in (20, 40, 80):
            s = KAPPA * T
            n1 = int(np.ceil(s * P1 / 1.0))
            n2 = int(np.ceil(s * P2 / 1.0))
            n1 += n1 % 2
            n2 += n2 % 2
            F, n0 = jet_fields(T, alpha, b, n1, n2)
            i = np.arange(n1)
            j = np.arange(n2)
            dx = np.minimum(i, n1 - i) * P1 / n1
            dy = np.minimum(j, n2 - j) * P2 / n2
            D = s * np.hypot(dx[:, None], dy[None, :])
            # (a) local limit along the two axes (grid lines through 0)
            m = D <= 4.0
            err = np.abs(F["ff"][m] - annulus_kernel(D[m], alpha)).max()
            # (b) far decorrelation
            # Cov(J(0),J(z)) entries: [ff, f1, f2; -f1, -11?...]; by evenness E d_i f(0) f(z) = -E f(0) d_i f(z)
            maxent = np.max(np.abs(np.stack([F[k] for k in ("ff", "f1", "f2", "11", "12", "22")])), axis=0)
            Rs = (10, 20, 40, 80, 160, 320)
            far = " ".join(f"R={R}:{maxent[D >= R].max():.3f}" for R in Rs)
            # half periods
            hp = [maxent[n1 // 2, 0], maxent[0, n2 // 2], maxent[n1 // 2, n2 // 2]]
            # (c) determinants near: points with D <= 64
            A = np.diag([1.0, F["11"][0, 0], F["22"][0, 0]])
            A[1, 2] = A[2, 1] = F["12"][0, 0]
            sel = np.where((D <= 64.0) & (D > 0))
            Bm = np.zeros((len(sel[0]), 3, 3))
            Bm[:, 0, 0] = F["ff"][sel]
            Bm[:, 0, 1] = F["f1"][sel]
            Bm[:, 0, 2] = F["f2"][sel]
            Bm[:, 1, 0] = -F["f1"][sel]
            Bm[:, 2, 0] = -F["f2"][sel]
            Bm[:, 1, 1] = F["11"][sel]
            Bm[:, 1, 2] = F["12"][sel]
            Bm[:, 2, 1] = F["12"][sel]
            Bm[:, 2, 2] = F["22"][sel]
            Ainv = np.linalg.inv(A)
            S = A[None] - np.transpose(Bm, (0, 2, 1)) @ Ainv[None] @ Bm
            dets = np.linalg.det(S) / np.linalg.det(A)
            Dsel = D[sel]
            dline = " ".join(f"r={r}:{dets[Dsel >= r].min():.2e}" for r in (1, 4, 16))
            print(f"  T={T:3d} modes={int(n0):6d} grid={n1}x{n2}  (a) max|k_T-k| on D<=4: {err:.4f}")
            print(f"         (b) max entry over D>=R: {far}")
            print(f"             at half periods (pi,0),(0,pi b),(pi,pi b): " + ", ".join(f"{v:.4f}" for v in hp))
            print(f"         (c) min det ratio over r<=D<=64: {dline}")


def limit_det_ratio(D, alpha):
    """det Cov(J(0),J(z)) / det(Var J)^2 for the annulus limit field, |z| = D (50-digit arithmetic)."""
    import mpmath as mp
    mp.mp.dps = 50
    a, bb = mp.mpf(alpha) / KAPPA, mp.mpf(1) / KAPPA
    k = lambda x: (bb * mp.besselj(1, bb * x) - a * mp.besselj(1, a * x)) / x / ((bb ** 2 - a ** 2) / 2)
    D = mp.mpf(D)
    k0, k1, k2 = k(D), mp.diff(k, D), mp.diff(k, D, 2)
    sig1 = ((bb ** 4 - a ** 4) / 8) / ((bb ** 2 - a ** 2) / 2)
    M4 = mp.matrix([[1, 0, k0, k1], [0, sig1, -k1, -k2], [k0, -k1, 1, 0], [k1, -k2, 0, sig1]])
    return float(mp.det(M4) * (sig1 ** 2 - (k1 / D) ** 2) / sig1 ** 4)


def direct_det_ratio(T, alpha, b, D, phi):
    """Same ratio for the torus band at z = (D/s)(cos phi, sin phi), by direct summation over the band."""
    s = KAPPA * T
    kmax1, kmax2 = int(T) + 1, int(T * b) + 1
    K1, K2 = np.meshgrid(np.arange(-kmax1, kmax1 + 1), np.arange(-kmax2, kmax2 + 1), indexing="ij")
    xi = np.stack([K1.ravel().astype(float), K2.ravel() / b], 1)
    r2 = (xi ** 2).sum(1)
    xi = xi[(r2 >= (alpha * T) ** 2) & (r2 <= T ** 2)] / s
    z = s * (D / s) * np.array([np.cos(phi), np.sin(phi)])
    c, sn = np.cos(xi @ z), np.sin(xi @ z)
    n0 = xi.shape[0]
    A = np.zeros((3, 3))
    A[0, 0] = 1.0
    A[1:, 1:] = xi.T @ xi / n0
    B = np.zeros((3, 3))
    B[0, 0] = c.mean()
    B[0, 1:] = -(sn[:, None] * xi).mean(0)
    B[1:, 0] = (sn[:, None] * xi).mean(0)
    B[1:, 1:] = (xi * c[:, None]).T @ xi / n0
    full = np.block([[A, B], [B.T, A]])
    return np.linalg.det(full) / np.linalg.det(A) ** 2


def exact_distance_dets(b):
    print("\n##### two-point 1-jet determinant ratio at exact rescaled distances (direct sums, 3 directions)")
    print("      vs the annulus limit field (Bessel, 50 digits)")
    for alpha in (0.0, 0.5):
        for D in (0.5, 1.0, 4.0, 16.0):
            lim = limit_det_ratio(D, alpha)
            vals = []
            for T in (20, 40, 80):
                vals.append(max(abs(direct_det_ratio(T, alpha, b, D, phi) / lim - 1) for phi in (0.0, 0.7, 1.3)))
            print(f"  alpha={alpha} D={D:5.1f}: limit {lim:.4e}; max relative deviation of the torus value, "
                  f"T=20,40,80: " + ", ".join(f"{v:.2e}" for v in vals))


def negative_control():
    print("\n##### negative control: monochromatic band |xi|^2 = n on the square torus R^2/(2pi Z)^2")
    for n in (65, 325, 1105, 5525, 27625):
        k = np.arange(-int(np.sqrt(n)) - 1, int(np.sqrt(n)) + 2)
        K1, K2 = np.meshgrid(k, k, indexing="ij")
        sel = K1 ** 2 + K2 ** 2 == n
        xi = np.stack([K1[sel], K2[sel]], 1).astype(float)
        corr = np.cos(xi @ np.array([np.pi, np.pi])).mean()
        print(f"  n={n:6d} (#modes={xi.shape[0]:3d}): normalized K at (pi,pi) = {corr:+.6f} at rescaled distance "
              f"{KAPPA * np.sqrt(n) * np.pi * np.sqrt(2):.1f}")
    print("  same point, thick band alpha=0.5 on the square torus (no such symmetry):")
    for T in (20, 40, 80):
        k = np.arange(-T - 1, T + 2)
        K1, K2 = np.meshgrid(k, k, indexing="ij")
        r2 = K1 ** 2 + K2 ** 2
        sel = (r2 >= (0.5 * T) ** 2) & (r2 <= T ** 2)
        val = np.cos(np.pi * (K1[sel] + K2[sel])).mean()
        print(f"  T={T:3d}: normalized K at (pi,pi) = {val:+.6f}")


if __name__ == "__main__":
    run_torus(np.sqrt(2.0), "non-square torus")
    exact_distance_dets(np.sqrt(2.0))
    negative_control()

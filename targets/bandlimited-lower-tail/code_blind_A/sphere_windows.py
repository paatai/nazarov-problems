"""Evidence only (not a proof): window ensembles on the round unit sphere S^2 (area 4*pi, V = 0).

f_T = sum over degrees l with (T - eta)^2 <= l(l+1) <= T^2 of i.i.d. N(0,1) coefficients times real orthonormal
spherical harmonics. N(f_T) = number of nodal components = (number of nodal domains) - 1 on S^2 (b_1 = 0).
Nodal domains are counted on a (theta, phi) grid with periodic phi and explicit pole nodes.
Prints D_T, its predicted size 2*eta*T - eta^2, the empirical mean/sd/min of N/T^2, and the fraction of samples
below 0.9 * mean. Compare the mean with a ~ 0.06 (numerical value of the NS09 constant reported in the literature;
Bogomolny-Schmit predict 0.0624).
Run: OMP_NUM_THREADS=1 nice -n 10 python3 sphere_windows.py
"""
import sys
import numpy as np
from scipy import ndimage


def legendre_table(lmax, x):
    """Orthonormal associated Legendre functions Pbar[l][m](x) (Y_l^m = Pbar e^{im phi}), m >= 0."""
    s = np.sqrt(np.maximum(0.0, 1.0 - x * x))
    P = [[None] * (lmax + 1) for _ in range(lmax + 1)]
    pmm = np.full_like(x, 1.0 / np.sqrt(4 * np.pi))
    for m in range(lmax + 1):
        if m > 0:
            pmm = pmm * s * np.sqrt((2 * m + 1) / (2.0 * m))
        P[m][m] = pmm
        if m + 1 <= lmax:
            P[m + 1][m] = np.sqrt(2 * m + 3.0) * x * pmm
        for l in range(m + 2, lmax + 1):
            a = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
            b = np.sqrt(((l - 1.0) ** 2 - m * m) / (4.0 * (l - 1) ** 2 - 1))
            P[l][m] = a * (x * P[l - 1][m] - b * P[l - 2][m])
    return P


def count_components(f, f_north, f_south):
    """Nodal components on S^2 from grid values f[theta_i, phi_j] (periodic in phi) and pole values."""
    nt, nphi = f.shape
    total = 0
    for sgn in (1, -1):
        mask = (sgn * f) > 0
        lab, n = ndimage.label(mask)
        # periodic identification in phi
        parent = list(range(n + 1))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for i in range(nt):
            a, b = lab[i, 0], lab[i, -1]
            if a and b:
                union(a, b)
        # poles: a pole node of the pole's sign joins all same-sign labels on the adjacent ring
        extra = 0
        for row, fp in ((0, f_north), (nt - 1, f_south)):
            if sgn * fp > 0:
                labs = [l for l in np.unique(lab[row]) if l]
                if labs:
                    for l in labs[1:]:
                        union(labs[0], l)
                else:
                    extra += 1
        roots = {find(l) for l in range(1, n + 1)}
        total += len(roots) + extra
    return total - 1  # components = domains - 1 on S^2


def run(T, eta, nsamp, seed=0, res=10):
    rng = np.random.default_rng(seed)
    degrees = [l for l in range(0, int(T) + 2) if (T - eta) ** 2 <= l * (l + 1) <= T * T]
    lmax = max(degrees)
    D = sum(2 * l + 1 for l in degrees)
    nt = max(int(res * T / 2) + 8, 4 * lmax)  # >= res points per wavelength 2*pi/T along a meridian of length pi
    nphi = 2 * nt
    theta = (np.arange(nt) + 0.5) * np.pi / nt
    x = np.cos(theta)
    P = legendre_table(lmax, x)
    Pn = legendre_table(lmax, np.array([1.0, -1.0]))
    vals = []
    for _ in range(nsamp):
        C = np.zeros((nt, nphi // 2 + 1), dtype=complex)
        fn = 0.0
        fs = 0.0
        for l in degrees:
            g = rng.standard_normal(2 * l + 1)
            C[:, 0] += g[0] * P[l][0]
            fn += g[0] * Pn[l][0][0]
            fs += g[0] * Pn[l][0][1]
            for m in range(1, l + 1):
                a, b = g[2 * m - 1], g[2 * m]
                # sqrt2 * P (a cos + b sin) = Re[ sqrt2 * P (a - i b) e^{i m phi} ]
                C[:, m] += np.sqrt(2.0) * P[l][m] * (a - 1j * b)
        # irfft(C)[j] = (1/n)[C_0 + 2 Re sum_{m>=1} C_m e^{2 pi i j m/n}], so C_0 needs weight n and C_m weight n/2
        C *= nphi / 2.0
        C[:, 0] *= 2.0
        f = np.fft.irfft(C, n=nphi, axis=1)
        vals.append(count_components(f, fn, fs))
    v = np.array(vals, dtype=float) / T ** 2
    lam_bar = sum((2 * l + 1) * l * (l + 1) for l in degrees) / D  # mean eigenvalue of the window
    return D, 2 * eta * T - eta ** 2, v, T ** 2 / lam_bar


def selftest():
    nt = 200
    theta = (np.arange(nt) + 0.5) * np.pi / nt
    phi = np.arange(2 * nt) * np.pi / nt
    th, ph = np.meshgrid(theta, phi, indexing="ij")
    c1 = count_components(np.cos(th), 1.0, -1.0)                      # equator: 1
    c2 = count_components(3 * np.cos(th) ** 2 - 1, 2.0, 2.0)          # two circles: 2
    c3 = count_components(np.sin(th) ** 2 * np.cos(ph) * np.sin(ph) - 0.1, -0.1, -0.1)  # {xy = 0.1}: 2
    P = legendre_table(6, np.cos(theta))
    # sum_m |Y_l^m|^2 = (2l+1)/(4 pi) (addition theorem), checked for l = 6
    s = P[6][0] ** 2 + sum(2 * P[6][m] ** 2 for m in range(1, 7))
    print("selftest components (expect 1, 2, 2):", c1, c2, c3,
          "| addition theorem max error:", float(np.max(np.abs(s - 13 / (4 * np.pi)))))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        selftest()
        sys.exit()
    configs = [(30.0, 5.0, 400), (60.0, 8.0, 400), (90.0, 10.0, 200), (120.0, 12.0, 100)]
    if len(sys.argv) > 1:
        configs = configs[: int(sys.argv[1])]
    for T, eta, ns in configs:
        D, Dpred, v, ratio = run(T, eta, ns)
        print(f"T={T:.0f} eta={eta:.0f} samples={ns}: D_T={D} (2*eta*T-eta^2={Dpred:.0f}); "
              f"N/T^2 mean={v.mean():.4f} sd={v.std(ddof=1):.4f} min={v.min():.4f}; "
              f"N/lambda_bar mean={v.mean() * ratio:.4f} (T^2/lambda_bar={ratio:.3f}); "
              f"frac(N/T^2 < 0.9*mean)={np.mean(v < 0.9 * v.mean()):.3f}", flush=True)

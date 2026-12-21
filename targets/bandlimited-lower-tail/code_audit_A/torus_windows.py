"""Check of Lemma W / Corollary W' on the flat torus R^2 / 2 pi Z^2 (area 4 pi^2, V = 0).

Eigenfunctions e^{i k.x}, k in Z^2, frequency |k|.  For a window lo <= |k| <= T the kernel is
K(w) = (2 pi)^{-2} sum cos(k.w), and K(w)/K(0) = D^{-1} sum cos(k.w).  Lemma W(b) predicts, for |w| = r/T in every
direction, K/K(0) -> J_0(r) when eta -> oo and eta/T -> 0, and K/K(0) - kappa_a(r) -> 0 (a = lo/T) for every eta -> oo.
The anisotropy (spread over directions) must vanish too.

Negative control: a single circle |k|^2 = p with p prime, p = 1 mod 4 (8 lattice points; eta -> 0): the kernel is
anisotropic and does not approach J_0.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 -B torus_windows.py > torus_windows.txt
"""
import numpy as np
from scipy.special import j0, j1

DIRS = [0.0, np.pi / 8, 0.3, np.pi / 4, 3 * np.pi / 8]
R = np.linspace(0.25, 10.0, 40)


def lattice_annulus(lo, T):
    n = int(np.ceil(T))
    a = np.arange(-n, n + 1)
    X, Y = np.meshgrid(a, a, indexing="ij")
    q = X * X + Y * Y
    sel = (q >= lo * lo) & (q <= T * T)
    return X[sel].astype(float), Y[sel].astype(float)


def kappa_annulus(a, r):
    if a == 0:
        return 2 * j1(r) / r
    return 2 * (j1(r) / r - a * a * j1(a * r) / (a * r)) / (1 - a * a)


def normalized_kernel(kx, ky, T):
    """D^{-1} sum cos(k.w) at w = (r/T)(cos psi, sin psi); returns array [direction, r]."""
    out = np.zeros((len(DIRS), R.size))
    for i, psi in enumerate(DIRS):
        proj = kx * np.cos(psi) + ky * np.sin(psi)
        for j0_, r in enumerate(R):
            out[i, j0_] = np.cos(proj * (r / T)).sum()
    return out / kx.size


def is_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def main():
    print("# Flat torus R^2/2piZ^2, windows T - eta <= |k| <= T; max over 0.25 <= T|w| <= 10 and 5 directions.")
    print("# %6s %-7s %8s %9s %8s %9s %9s %9s" % ("T", "eta", "eta", "D_T", "D/Weyl", "err_J0", "err_ann", "aniso"))
    for T in [100.0, 200.0, 400.0, 800.0]:
        for name, eta in [("T^0.3", T ** 0.3), ("T^0.5", T ** 0.5), ("T^0.7", T ** 0.7), ("T^0.9", T ** 0.9),
                          ("T/2", T / 2)]:
            lo = T - eta
            kx, ky = lattice_annulus(lo, T)
            k = normalized_kernel(kx, ky, T)
            weyl = np.pi * (T * T - lo * lo)
            e_j0 = np.max(np.abs(k - j0(R)[None, :]))
            e_ann = np.max(np.abs(k - kappa_annulus(lo / T, R)[None, :]))
            aniso = np.max(k.max(axis=0) - k.min(axis=0))
            print("  %6.0f %-7s %8.2f %9d %8.4f %9.5f %9.5f %9.5f" % (T, name, eta, kx.size, kx.size / weyl, e_j0, e_ann,
                                                                 aniso))
    print("# Negative control: single circles |k|^2 = p, p prime = 1 mod 4 (8 points), T = sqrt(p).")
    for target in [100, 400, 1600, 6400]:
        p = target * target
        while not (is_prime(p) and p % 4 == 1):
            p += 1
        T = np.sqrt(p)
        kx, ky = lattice_annulus(T - 1e-9, T + 1e-9)
        k = normalized_kernel(kx, ky, T)
        print("  p=%9d  points=%d  err_J0=%.4f  aniso=%.4f" % (p, kx.size, np.max(np.abs(k - j0(R)[None, :])),
                                                            np.max(k.max(axis=0) - k.min(axis=0))))


if __name__ == "__main__":
    main()

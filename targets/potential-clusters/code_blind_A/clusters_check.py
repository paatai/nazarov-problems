"""Numerical evidence (not proof) for P1, P2, P3 of the potential-clusters target.

V = x3 + x1*x2 on the unit sphere, sup|V| = 1.  P_V = -Lap + V is assembled exactly in the
complex spherical-harmonic basis Y_l^m, l <= L, from the multiplication matrices of x3 and
x_pm = x1 +- i x2 (three-term ladder relations, checked against quadrature below).

Checks, for several n:
  (1) P1: the window [n(n+1) - n, n(n+1) + n] holds exactly 2n+1 eigenvalues, all within
      sup|V| = 1 of n(n+1) (Weinstein: the shifts fill the range of the great-circle averages
      of V, here [-1/4, 1/4]);
  (2) ||Q - P|| (sine of the largest principal angle) against v/(n - v);
  (3) max_x |Pi^V(x,x) - (2n+1)/4pi| (Lemma 2.3: O(1));
  (4) max |sigma_n^-2 Pi(x, exp_x(u/n)) - J0(|u|)|, |u| <= 6, for V and for V = 0;
  (5) Monte Carlo of the number of nodal domains / n^2 for the cluster field and for the
      degree-n field (grid count, evidence only).
Run:  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -B clusters_check.py
"""
import sys
import numpy as np
from scipy.special import sph_harm_y, j0
from scipy import ndimage

rng = np.random.default_rng(20261221)


def idx(l, m):
    return l * l + l + m


def ladder(L):
    N = (L + 1) ** 2
    X3 = np.zeros((N, N))
    Xp = np.zeros((N, N))
    Xm = np.zeros((N, N))
    for l in range(L + 1):
        for m in range(-l, l + 1):
            j = idx(l, m)
            if l + 1 <= L:
                X3[idx(l + 1, m), j] = np.sqrt(((l + 1) ** 2 - m * m) / ((2 * l + 1) * (2 * l + 3)))
                Xp[idx(l + 1, m + 1), j] = -np.sqrt((l + m + 1) * (l + m + 2) / ((2 * l + 1) * (2 * l + 3)))
                Xm[idx(l + 1, m - 1), j] = np.sqrt((l - m + 1) * (l - m + 2) / ((2 * l + 1) * (2 * l + 3)))
            if l - 1 >= abs(m):
                X3[idx(l - 1, m), j] = np.sqrt((l * l - m * m) / ((2 * l - 1) * (2 * l + 1)))
            if l - 1 >= abs(m + 1):
                Xp[idx(l - 1, m + 1), j] = np.sqrt((l - m) * (l - m - 1) / ((2 * l - 1) * (2 * l + 1)))
            if l - 1 >= abs(m - 1):
                Xm[idx(l - 1, m - 1), j] = -np.sqrt((l + m) * (l + m - 1) / ((2 * l - 1) * (2 * l + 1)))
    return X3, Xp, Xm


def basis_values(L, theta, phi):
    """Matrix [point, idx(l,m)] of Y_l^m(theta, phi)."""
    out = np.zeros((theta.size, (L + 1) ** 2), dtype=complex)
    for l in range(L + 1):
        for m in range(-l, l + 1):
            out[:, idx(l, m)] = sph_harm_y(l, m, theta, phi)
    return out


def check_ladder(L=5):
    X3, Xp, Xm = ladder(L + 1)
    nt, nphi = 40, 80
    xg, wg = np.polynomial.legendre.leggauss(nt)
    th = np.arccos(xg)
    ph = 2 * np.pi * np.arange(nphi) / nphi
    TH, PH = np.meshgrid(th, ph, indexing="ij")
    W = (wg[:, None] * np.ones((1, nphi)) * 2 * np.pi / nphi).ravel()
    Y = basis_values(L, TH.ravel(), PH.ravel())
    x1 = (np.sin(TH) * np.cos(PH)).ravel()
    x2 = (np.sin(TH) * np.sin(PH)).ravel()
    x3 = np.cos(TH).ravel()
    n = (L + 1) ** 2
    err = 0.0
    for f, M in ((x3, X3), (x1 + 1j * x2, Xp), (x1 - 1j * x2, Xm)):
        G = (Y.conj() * (W * f)[:, None]).T @ Y
        err = max(err, np.abs(G - M[:n, :n]).max())
    return err


def operator(L):
    X3, Xp, Xm = ladder(L + 1)
    X1 = (Xp + Xm) / 2
    X2 = (Xp - Xm) / 2j
    n = (L + 1) ** 2
    Vm = (X3 + X1 @ X2)[:n, :n]
    Vm = (Vm + Vm.conj().T) / 2
    lap = np.array([l * (l + 1) for l in range(L + 1) for m in range(-l, l + 1)], dtype=float)
    return np.diag(lap) + Vm


def cluster(H, n):
    lam = n * (n + 1)
    w, U = np.linalg.eigh(H)
    sel = (w >= lam - n) & (w <= lam + n)
    return w[sel], U[:, sel]


def random_points(k):
    v = rng.standard_normal((k, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    return v


def to_angles(v):
    return np.arccos(np.clip(v[:, 2], -1, 1)), np.mod(np.arctan2(v[:, 1], v[:, 0]), 2 * np.pi)


def kernel_checks(L, U, n, npts=60):
    """(3) and (4).  U: coefficient matrix of an orthonormal basis of the cluster space."""
    s2 = (2 * n + 1) / (4 * np.pi)
    P0 = np.zeros(((L + 1) ** 2, 2 * n + 1), dtype=complex)
    for k, m in enumerate(range(-n, n + 1)):
        P0[idx(n, m), k] = 1.0
    X = random_points(400)
    th, ph = to_angles(X)
    Y = basis_values(L, th, ph)
    diag = np.sum(np.abs(Y @ U) ** 2, axis=1)
    diag_dev = np.abs(diag - s2).max()
    r = np.linspace(0, 6, 25)
    errV = err0 = diff = 0.0
    for x in random_points(npts):
        e = rng.standard_normal(3)
        e -= e.dot(x) * x
        e /= np.linalg.norm(e)
        t = r / n
        Ypts = np.outer(np.cos(t), x) + np.outer(np.sin(t), e)
        thx, phx = to_angles(x[None, :])
        tY, pY = to_angles(Ypts)
        Yx = basis_values(L, thx, phx)
        Yy = basis_values(L, tY, pY)
        KV = np.real((Yx @ U) @ (Yy @ U).conj().T)[0] / s2
        K0 = np.real((Yx @ P0) @ (Yy @ P0).conj().T)[0] / s2
        errV = max(errV, np.abs(KV - j0(r)).max())
        err0 = max(err0, np.abs(K0 - j0(r)).max())
        diff = max(diff, np.abs(KV - K0).max())
    return diag_dev, errV, err0, diff


def nodal_domains(F):
    """Number of connected components of {F != 0} on a (theta, phi) grid, phi periodic,
    cells of row 0 (resp. last row) of equal sign joined through the pole."""
    total = 0
    for S in (F > 0, F < 0):
        lab, k = ndimage.label(S)
        parent = np.arange(k + 1)

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        def union(a, b):
            if a and b:
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb

        for a, b in zip(lab[:, 0], lab[:, -1]):
            union(a, b)
        for row in (lab[0], lab[-1]):
            nz = row[row > 0]
            for a in nz[1:]:
                union(nz[0], a)
        total += len({find(a) for a in range(1, k + 1)})
    return total


def synth_grid(L, c, T, nphi):
    """Values of sum_{l,m} c_{lm} Y_l^m on the grid (theta_i, 2 pi k / nphi)."""
    C = np.zeros((T.shape[1], 2 * L + 1), dtype=complex)
    for l in range(L + 1):
        for m in range(-l, l + 1):
            C[idx(l, m), m + L] = c[idx(l, m)]
    G = T @ C
    F = np.zeros((T.shape[0], nphi), dtype=complex)
    for m in range(-L, L + 1):
        F[:, m % nphi] += G[:, m + L]
    return np.fft.ifft(F, axis=1) * nphi


def nodal_mc(L, U, n, samples):
    nth, nphi = 10 * n, 20 * n
    th = (np.arange(nth) + 0.5) * np.pi / nth
    T = basis_values(L, th, np.zeros_like(th))
    D = U.shape[1]
    P0 = np.zeros(((L + 1) ** 2, 2 * n + 1), dtype=complex)
    for k, m in enumerate(range(-n, n + 1)):
        P0[idx(n, m), k] = 1.0
    out = {"V": [], "0": []}
    for _ in range(samples):
        for key, B in (("V", U), ("0", P0)):
            z = (rng.standard_normal(D) + 1j * rng.standard_normal(D)) / np.sqrt(2)
            F = np.real(synth_grid(L, B @ z, T, nphi))
            out[key].append(nodal_domains(F))
    return {k: np.array(v) / n ** 2 for k, v in out.items()}


def main():
    lines = []

    def say(s):
        print(s)
        sys.stdout.flush()
        lines.append(s)

    say(f"ladder check (max |ladder - quadrature|, L=5): {check_ladder():.2e}")
    L = 40
    H = operator(L)
    H2 = operator(52)
    say("n | #eig in window (2n+1) | max|mu-n(n+1)| | trunc. err (L=40 vs 52) | ||Q-P|| | v/(n-v)")
    store = {}
    for n in (8, 16, 24):
        w, U = cluster(H, n)
        w2, _ = cluster(H2, n)
        B = U[[idx(n, m) for m in range(-n, n + 1)], :]
        smin = np.linalg.svd(B, compute_uv=False).min()
        qp = np.sqrt(max(0.0, 1 - smin ** 2))
        say(f"{n} | {w.size} ({2*n+1}) | {np.abs(w - n*(n+1)).max():.4f} | {np.abs(w - w2).max():.1e} | "
            f"{qp:.4f} | {1/(n-1):.4f}")
        store[n] = U
    say("n | max_x |Pi^V(x,x) - (2n+1)/4pi| | sup|K^V - J0| | sup|K^0 - J0| | sup|K^V - K^0|   (|u| <= 6)")
    for n in (8, 16, 24):
        dd, eV, e0, df = kernel_checks(L, store[n], n)
        say(f"{n} | {dd:.2e} | {eV:.4f} | {e0:.4f} | {df:.4f}")
    say("n | samples | mean N_dom/n^2 cluster (sd) | mean N_dom/n^2 degree n (sd)")
    for n, s in ((16, 40), (24, 40)):
        res = nodal_mc(L, store[n], n, s)
        say(f"{n} | {s} | {res['V'].mean():.4f} ({res['V'].std():.4f}) | {res['0'].mean():.4f} ({res['0'].std():.4f})")
    with open("results.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

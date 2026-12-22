# Curated by Paata Ivanisvili
"""Floating point test of Theorem 2' for non-smooth bodies (evidence only).

(A) Flat model: Phi convex, piecewise linear, Phi - |y|^2/2 periodic:  F = min_i( |y-a_i|^2/2 - b_i ),
    G = F + S(grad F x grad F)/2,  S = Fourier multiplier (xi^perp, T^ xi^perp)/|xi|^2.   Printed: |F-mean|_2/|G-mean|_2.
(B) Random origin-symmetric polytopes K with N pairs of facets near the unit sphere, K_1 = B:
    ratio |rho_K - 1|_{L^2} / |per_K - 2 pi|_{H^{1/2}}.  For infinitesimal smooth perturbations the ratio lies in [0.159, 0.200].
"""
import sys
import numpy as np

rng = np.random.default_rng(1)


def flat(n, a, b, Lbox=1.0):
    y = Lbox * np.arange(n) / n
    Y1, Y2 = np.meshgrid(y, y, indexing="ij")
    F = np.full((n, n), np.inf); G1 = np.zeros((n, n)); G2 = np.zeros((n, n))
    for (p, q), bb in zip(a, b):
        d1 = (Y1 - p + Lbox / 2) % Lbox - Lbox / 2
        d2 = (Y2 - q + Lbox / 2) % Lbox - Lbox / 2
        v = (d1 ** 2 + d2 ** 2) / 2 - bb
        m = v < F
        F[m] = v[m]; G1[m] = d1[m]; G2[m] = d2[m]
    k = 2 * np.pi * np.fft.fftfreq(n, Lbox / n)
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    K = K1 ** 2 + K2 ** 2; K[0, 0] = 1
    ff = lambda h: np.fft.fft2(h)
    S = np.real(np.fft.ifft2((ff(G1 * G1) * K2 ** 2 - 2 * ff(G1 * G2) * K1 * K2 + ff(G2 * G2) * K1 ** 2) / K))
    G = F + S / 2
    return (F - F.mean()).std() / (G - G.mean()).std()


def part_A():
    n = 512
    print("(A) one facet per cell (square lattice): ratio %.4f" % flat(n, [(0.5, 0.5)], [0.0]))
    best = 0
    for N in (2, 3, 5, 10, 30, 100):
        r = []
        for _ in range(25):
            a = rng.random((N, 2)); b = rng.random(N) * rng.choice([0, 0.3, 1.0]) / N * 0.3
            r.append(flat(n, a, b))
        print("    N = %3d facets per cell: ratio between %.4f and %.4f" % (N, min(r), max(r)), flush=True)
        best = max(best, max(r))
    print("    largest ratio %.4f" % best)


def legendre_all(L, z):
    P = np.zeros((L + 1,) + z.shape); P[0] = 1; P[1] = z
    for l in range(1, L):
        P[l + 1] = ((2 * l + 1) * z * P[l] - l * P[l - 1]) / (l + 1)
    return P


def sh_energy(vals, nt, nph, L):
    """|h_l|^2_{L^2(S^2)} for l <= L from values on the Gauss-Legendre x uniform grid"""
    from scipy.special import lpmv, gammaln
    t, w = np.polynomial.legendre.leggauss(nt)
    c = np.fft.rfft(vals.reshape(nt, nph), axis=1) / nph                    # Fourier coefficients in phi
    en = np.zeros(L + 1)
    for m in range(0, L + 1):
        # normalised associated Legendre functions by recursion in l
        pmm = np.exp(0.5 * (np.log((2 * m + 1) / 2.0) + gammaln(2 * m + 1)) - gammaln(m + 1) - m * np.log(2.0) + m / 2 * np.log1p(-t * t)) if m else np.full(nt, np.sqrt(0.5))
        p0, p1 = np.zeros(nt), pmm
        for l in range(m, L + 1):
            co = (w * p1) @ c[:, m]
            en[l] += (1 if m == 0 else 2) * abs(co) ** 2 * 2 * np.pi
            A = np.sqrt((2 * l + 1) * (2 * l + 3) / ((l + 1 - m) * (l + 1 + m)))
            Bc = np.sqrt((2 * l + 3) * (l - m) * (l + m) / ((2 * l - 1) * (l + 1 - m) * (l + 1 + m))) if l > m else 0.0
            p0, p1 = p1, A * t * p1 - Bc * p0
    return en


def polytope(N, kind):
    if kind == "random":
        n = rng.normal(size=(N, 3))
    else:
        i = np.arange(N) + 0.5
        z = i / N; ph = np.pi * (1 + 5 ** 0.5) * i
        n = np.c_[np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z]
    n /= np.linalg.norm(n, axis=1)[:, None]
    h = np.ones(N)
    return n, h


def part_B(L=100):
    nt, nph = L + 28, 2 * L + 56
    t, w = np.polynomial.legendre.leggauss(nt)
    ph = 2 * np.pi * np.arange(nph) / nph
    U = np.array([[np.sqrt(1 - s * s) * np.cos(p), np.sqrt(1 - s * s) * np.sin(p), s] for s in t for p in ph])
    W = np.repeat(w, nph) * 2 * np.pi / nph
    Ns = 720
    s = np.pi * (np.arange(Ns) + 0.5) / Ns
    for kind in ("spiral", "random"):
        for N in (50, 100, 200, 400, 800):
            n, h = polytope(N, kind)
            rho = 1 / np.max(np.abs(U @ n.T) / h, axis=1)
            scale = 1 + (W * (rho - 1)).sum() / (4 * np.pi)                      # rescale: mean radius 1
            f = rho / scale - 1
            # perimeter: exact polygon length is replaced by integration of |(rho,rho')| with exact rho'
            E = np.empty(len(U))
            for i0 in range(0, len(U), 256):
                u = U[i0:i0 + 256]
                a = np.cross(u, np.where(np.abs(u[:, 2:3]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]])); a /= np.linalg.norm(a, axis=1)[:, None]
                b = np.cross(u, a)
                A, Bb = a @ n.T, b @ n.T                                         # (cos s A + sin s B)/h
                q = np.cos(s)[None, :, None] * A[:, None, :] + np.sin(s)[None, :, None] * Bb[:, None, :]
                q /= h
                j = np.argmax(np.abs(q), axis=2)
                v = np.take_along_axis(q, j[:, :, None], 2)[:, :, 0]
                dq = (-np.sin(s)[None, :] * np.take_along_axis(A, j, 1) + np.cos(s)[None, :] * np.take_along_axis(Bb, j, 1)) / h[j]
                # length element sqrt(p^2+p'^2)/p^2, p = |v|
                E[i0:i0 + 256] = 2 * (np.sqrt(v * v + dq * dq) / (v * v)).sum(1) * np.pi / Ns / scale - 2 * np.pi
            en = sh_energy(E, nt, nph, L)
            H12 = np.sqrt(((1 + np.arange(L + 1)) * en).sum())
            tail = ((1 + np.arange(L + 1)) * en)[-20:].sum() / ((1 + np.arange(L + 1)) * en).sum()
            l2 = np.sqrt((W * f * f).sum())
            print("(B) %s, %4d pairs of facets: sup|f| %.4f, |f|_2 %.5f, |E|_{H^1/2} %.5f (last 20 degrees: %.1f%%), ratio %.4f"
                  % (kind, N, abs(f).max(), l2, H12, 100 * tail, l2 / H12), flush=True)


if __name__ == "__main__":
    part_A()
    part_B()

# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for the blind reconstruction of `bandlimited-upper-tail` on the round sphere S^2.

(1) Plancherel-Polya inequality (6.3): largest eigenvalue of the Gram matrix of f^sharp / sigma_T at 1/T-separated points of S^2,
    at real points and at complex points x_j + w_j, |w_j| = 1/T; compared with the maximal absolute row sum of the covariance.
(2) Hypothesis (H4) / Lemma 6.5: smallest eigenvalue of the covariance of (f, grad f / T) / sigma_T at D/T-separated points on all
    of S^2, together with the antipodes of these points.
(3) Lemma 6.1: zeros of f_T on great circles never exceed 2 T.
(4) Monte Carlo of N(f_T): mean, standard deviation, upper-tail frequencies.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import time
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import ndimage

rng = np.random.default_rng(20261221)
t00 = time.time()


def out(*a):
    print(*a)
    sys.stdout.flush()


def band(alpha, T):
    return [l for l in range(0, int(T) + 1) if alpha ** 2 * T ** 2 <= l * (l + 1) <= T ** 2]


def spiral(n):
    """n nearly equidistributed points on S^2 (generalised spiral)."""
    i = np.arange(n)
    z = 1 - (2 * i + 1) / n
    phi = np.pi * (3 - np.sqrt(5)) * i
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], axis=1)


def min_sep(X):
    G = np.clip(X @ X.T, -1, 1)
    np.fill_diagonal(G, -1)
    return np.arccos(G.max())


def solid_kernel(Z, W, ls):
    """sum_l (2l+1)/(4 pi) (z.z)^{l/2} (w.w)^{l/2} P_l(z.w / ...), polynomial in z.w, z.z, w.w (bilinear products)."""
    t = Z @ W.T
    q = (np.sum(Z * Z, axis=1)[:, None]) * (np.sum(W * W, axis=1)[None, :])
    lset = set(ls)
    p0 = np.ones_like(t)
    p1 = t.copy()
    K = np.zeros_like(t)
    if 0 in lset:
        K = K + p0 / (4 * np.pi)
    if 1 in lset:
        K = K + 3 * p1 / (4 * np.pi)
    for l in range(1, max(ls)):
        p2 = ((2 * l + 1) * t * p1 - l * q * p0) / (l + 1)
        p0, p1 = p1, p2
        if l + 1 in lset:
            K = K + (2 * l + 3) * p1 / (4 * np.pi)
    return K


def op_norm(G, it=60):
    v = rng.standard_normal(G.shape[0]) + 0j
    lam = 0
    for _ in range(it):
        w = G @ v
        lam = np.linalg.norm(w)
        v = w / lam
    return lam


out("(1) Plancherel-Polya on S^2 at 1/T-separated points (whole sphere)")
out("    alpha  T  #points  T*sep  lam_max(real)  lam_max(complex,|w|=1/T)  max abs row sum(real)")
for alpha in (0.0, 0.5):
    for T in (6, 12, 24):
        ls = band(alpha, T)
        sig2 = sum(2 * l + 1 for l in ls) / (4 * np.pi)
        n = int(4 * np.pi * T * T / 1.5)
        while True:
            X = spiral(n)
            sep = min_sep(X) * T
            if sep >= 1:
                break
            n = int(n * 0.93)
        Gr = solid_kernel(X, X, ls) / sig2
        w = rng.standard_normal((n, 3)) + 1j * rng.standard_normal((n, 3))
        w /= np.linalg.norm(w, axis=1)[:, None] * T
        Zc = X + w
        Gc = solid_kernel(Zc, np.conj(Zc), ls) / sig2
        out(f"    {alpha:3.1f} {T:3d} {n:6d} {sep:6.2f} {op_norm(Gr):10.3f} {op_norm(Gc):14.3f} {np.abs(Gr).sum(axis=1).max():22.2f}")


def cov_f_grad(X, ls, T):
    """Covariance of (f, grad f / T) / sigma at the rows of X (tangent frames chosen by hand)."""
    n = len(X)
    t = np.clip(X @ X.T, -1, 1)
    L = max(ls)
    lset = set(ls)
    P = [np.ones_like(t), t.copy()]
    D = [np.zeros_like(t), np.ones_like(t)]
    S = [np.zeros_like(t), np.zeros_like(t)]
    k0 = np.zeros_like(t)
    k1 = np.zeros_like(t)
    k2 = np.zeros_like(t)

    def add(l, p, d, s):
        nonlocal k0, k1, k2
        c = (2 * l + 1) / (4 * np.pi)
        k0 += c * p
        k1 += c * d
        k2 += c * s

    if 0 in lset:
        add(0, P[0], D[0], S[0])
    if 1 in lset:
        add(1, P[1], D[1], S[1])
    p0, p1, d0, d1, s0, s1 = P[0], P[1], D[0], D[1], S[0], S[1]
    for l in range(1, L):
        p2 = ((2 * l + 1) * t * p1 - l * p0) / (l + 1)
        d2 = d0 + (2 * l + 1) * p1
        s2 = s0 + (2 * l + 1) * d1
        p0, p1, d0, d1, s0, s1 = p1, p2, d1, d2, s1, s2
        if l + 1 in lset:
            add(l + 1, p1, d1, s1)
    sig2 = sum(2 * l + 1 for l in ls) / (4 * np.pi)
    a = np.where(np.abs(X[:, 2:3]) < 0.9, np.array([[0.0, 0, 1]]), np.array([[1.0, 0, 0]]))
    e1 = np.cross(a, X)
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    e2 = np.cross(X, e1)
    E = [e1, e2]
    C = np.zeros((3 * n, 3 * n))
    C[:n, :n] = k0
    for a_, ea in enumerate(E):
        ey = ea @ X.T
        C[(a_ + 1) * n:(a_ + 2) * n, :n] = k1 * ey / T
        C[:n, (a_ + 1) * n:(a_ + 2) * n] = (k1 * ey / T).T
        for b_, eb in enumerate(E):
            C[(a_ + 1) * n:(a_ + 2) * n, (b_ + 1) * n:(b_ + 2) * n] = (k2 * ey * (X @ eb.T) + k1 * (ea @ eb.T)) / T ** 2
    return C / sig2


out("(2) smallest eigenvalue of Cov (f, grad f/T)/sigma at D/T-separated points of S^2 and their antipodes")
out("    alpha  T   D(requested)  #points  T*sep  lam_min  lam_max")
for alpha in (0.0, 0.5):
    for T in (20, 40):
        ls = band(alpha, T)
        for D in (5, 7, 9, 12):
            n = int(2 * np.pi * T * T / (0.8 * D * D))
            while True:
                H = spiral(2 * n)
                H = H[H[:, 2] > np.sin(0.5 * D / T)]
                X = np.concatenate([H, -H])
                sep = min_sep(X) * T
                if sep >= D:
                    break
                n = int(n * 0.95) if n > 40 else n - 1
            ev = np.linalg.eigvalsh(cov_f_grad(X, ls, T))
            out(f"    {alpha:3.1f} {T:3d} {D:8d} {len(X):12d} {sep:7.2f} {ev[0]:8.4f} {ev[-1]:8.3f}")


class Synth:
    """Real Gaussian band-limited functions on a Gauss-Legendre x equispaced grid of S^2."""

    def __init__(self, alpha, T, over=8):
        self.ls = np.array(band(alpha, T))
        L = int(self.ls.max())
        self.L = L
        nt = int(over * L) + 8
        self.nph = 2 * nt
        x, _ = leggauss(nt)
        self.x = x
        st = np.sqrt(1 - x * x)
        self.P = []
        pmm = np.full(nt, np.sqrt(1 / (4 * np.pi)))
        for m in range(L + 1):
            if m > 0:
                pmm = pmm * st * np.sqrt((2 * m + 1) / (2 * m))
            A = np.zeros((nt, L - m + 1))
            A[:, 0] = pmm
            if L > m:
                A[:, 1] = x * np.sqrt(2 * m + 3) * pmm
            for l in range(m + 2, L + 1):
                a = np.sqrt((4 * l * l - 1) / (l * l - m * m))
                b = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
                A[:, l - m] = a * (x * A[:, l - m - 1] - b * A[:, l - m - 2])
            mask = np.isin(np.arange(m, L + 1), self.ls)
            self.P.append((A[:, mask], int(mask.sum())))

    def sample(self):
        nt = len(self.x)
        F = np.zeros((nt, self.nph // 2 + 1), dtype=complex)
        for m, (A, k) in enumerate(self.P):
            if k == 0:
                continue
            if m == 0:
                F[:, 0] = A @ rng.standard_normal(k)
            else:
                c = (rng.standard_normal(k) - 1j * rng.standard_normal(k)) / np.sqrt(2)
                F[:, m] = A @ c
        return np.fft.irfft(F, n=self.nph, axis=1) * self.nph


def count_domains(u):
    """number of nodal domains on the grid (4-neighbour components of both signs, periodic in phi, poles glued)."""
    tot = 0
    for s in (u > 0, u <= 0):
        lab, n = ndimage.label(s)
        if n == 0:
            continue
        par = np.arange(n + 1)

        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            return a

        for i in np.nonzero(s[:, 0] & s[:, -1])[0]:
            a, b = find(lab[i, 0]), find(lab[i, -1])
            if a != b:
                par[a] = b
        for row in (0, -1):
            idx = np.nonzero(s[row])[0]
            if 2 * len(idx) > s.shape[1]:
                r0 = find(lab[row, idx[0]])
                for j in idx[1:]:
                    r = find(lab[row, j])
                    if r != r0:
                        par[r] = r0
        tot += len({find(a) for a in range(1, n + 1)})
    return tot


out("(3) zeros on the great circles phi = const: maximum over samples, against the bound 2*floor(T)")
for alpha, T in ((0.0, 20), (0.5, 20)):
    S = Synth(alpha, T)
    mx = 0
    for _ in range(200):
        u = S.sample()
        h = S.nph // 2
        circ = np.concatenate([u[:, :h], u[::-1, h:]], axis=0)
        sg = np.sign(circ)
        mx = max(mx, int((sg != np.roll(sg, 1, axis=0)).sum(axis=0).max()))
    out(f"    alpha={alpha} T={T}: max zeros {mx}, bound {2 * int(T)}")

out("(4) Monte Carlo of N(f_T) = Omega - 1 on S^2")
out("    alpha  T  samples  mean/T^2  sd/T  P(N>1.05 mean)  P(N>1.10 mean)  P(N>1.15 mean)")
for alpha in (0.0, 0.5):
    for T, ns in ((10, 4000), (20, 3000), (30, 1500)):
        S = Synth(alpha, T, over=8)
        N = np.array([count_domains(S.sample()) - 1 for _ in range(ns)])
        mu = N.mean()
        out(f"    {alpha:3.1f} {T:3d} {ns:6d} {mu / T ** 2:9.4f} {N.std() / T:7.3f} "
            f"{(N > 1.05 * mu).mean():12.4f} {(N > 1.10 * mu).mean():14.4f} {(N > 1.15 * mu).mean():14.4f}")
out(f"done in {time.time() - t00:.0f} s")

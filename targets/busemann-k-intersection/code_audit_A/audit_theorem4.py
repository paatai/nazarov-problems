# Curated by Paata Ivanisvili
r"""Hostile audit A of constructor_A.md (N118): Theorem 4, class (ii), and the numerical remark on statement (M).

1. n = 2N, f depends only on |y|, |z|, y.z.  On S^{2N-1} such an f is a function of (a,b) = (|y|^2-|z|^2, 2y.z), a point of the unit disc,
   and the image of the uniform measure has density proportional to (1-a^2-b^2)^{(N-3)/2} (Gram matrix of two vectors in R^N).
   Polynomials of degree <= j in (a,b) are the invariant polynomials of degree <= 2j on the sphere, so T_k is diagonal in the graded
   orthogonal basis, with eigenvalues lam_j = (-1)^j Gamma(j+k/2)/Gamma(j+(n-k)/2) (times a constant).
   Printed: max of Q = ||(T_kf)_+||_{n/k}/(lam_0||f||_{n/(n-k)}) for random f > 0 and after a power iteration.  Claim (Theorem 4): Q <= 1.
2. The program check_M.py of the constructor prints quotients up to 1.011 on a grid of 32 angles, also for exponents for which (M) is proved.
   Here the same trigonometric polynomials are evaluated on 512 angles.  A value above 1 there would contradict Proposition 5(b).
"""
import os
import sys
import numpy as np
from scipy.special import roots_jacobi, gammaln

sys.dont_write_bytecode = True
rng = np.random.default_rng(118)


def disc(N, D=14, nr=40, nph=80):
    t, wt = roots_jacobi(nr, (N - 3) / 2, 0)
    r = np.sqrt((1 + t) / 2)
    ph = 2 * np.pi * (np.arange(nph) + 0.3) / nph
    a, b = np.outer(r, np.cos(ph)).ravel(), np.outer(r, np.sin(ph)).ravel()
    w = np.outer(wt, np.ones(nph)).ravel()
    w /= w.sum()
    ex = [(i, d - i) for d in range(D + 1) for i in range(d + 1)]
    V = np.stack([a ** i * b ** j for i, j in ex], 1)
    Q, R = np.linalg.qr(V * np.sqrt(w)[:, None])
    Q = Q * np.sign(np.diag(R))
    return a, b, w, np.array([i + j for i, j in ex]), Q / np.sqrt(w)[:, None]


def theorem4(N, k):
    n = 2 * N
    a, b, w, deg, B = disc(N)
    lm = (-1.0) ** deg * np.exp(gammaln(deg + k / 2) - gammaln(deg + (n - k) / 2) - gammaln(k / 2) + gammaln((n - k) / 2))
    q, p = n / k, n / (n - k)
    nm = lambda f, s: (w @ np.abs(f) ** s) ** (1 / s)
    Q = lambda c: nm(np.maximum(B @ (lm * c), 0), q) / nm(B @ c, p)
    e = (1 + 0.45 * a - 0.3 * b) ** (-(n - k) / 2)
    best = 0
    for t in range(1500):
        c = rng.normal(size=len(deg)) / (1.0 + deg) ** rng.uniform(0, 2.5) * (deg <= rng.integers(2, 10))
        c[0] = 0
        g = B @ c
        if t % 2:
            f = np.exp(rng.uniform(0.3, 3) * g / np.abs(g).max())
            c = B.T @ (w * f)
        else:
            c *= rng.uniform(0.2, 0.98) / np.abs(g).max()
            c[0] = 1
        if (B @ c).min() > 0:
            best = max(best, Q(c))
    fin = []
    for t in range(8):
        f = np.exp(B @ (rng.normal(size=len(deg)) / (1.0 + deg) ** 1.3))
        for _ in range(300):
            h = np.maximum(B @ (lm * (B.T @ (w * f))), 0) ** (q - 1)
            v = np.maximum(B @ (lm * (B.T @ (w * h))), 0)
            f = (v / v.max()) ** (1 / (p - 1))
        fin.append(Q(B.T @ (w * f)))
    print("1. (n,k)=(%d,%d), n/k=%.3f: ellipsoid %.7f; random f>0: max Q %.6f; power iteration %.6f .. %.6f"
          % (n, k, n / k, Q(B.T @ (w * e)), best, min(fin), max(fin)))


def grid_effect():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_A"))
    from check_M import setup, quotient, step, N

    def pad(psi, m):
        c, h = np.fft.fft(psi, axis=1), psi.shape[1] // 2
        C = np.zeros((psi.shape[0], m), complex)
        C[:, :h], C[:, -h + 1:] = c[:, :h], c[:, -h + 1:]
        C[:, h] = C[:, -h] = c[:, h] / 2
        return np.fft.ifft(C, axis=1) * m / psi.shape[1]

    for k in (0.8, 1.0, 1.5):
        chi0 = lambda x, y: (1 + x * x + y * y) ** (-(2 * N - k) / 2)
        s, sf = setup(k), setup(k, nphi=512)
        base = []
        for z in (s, sf):
            U, P = np.meshgrid(z["u"], z["phi"], indexing="ij")
            r = np.exp(U)
            base.append(quotient(r ** (N / z["p"]) * chi0(r * np.cos(P), r * np.sin(P)), z))
        U, P = np.meshgrid(s["u"], s["phi"], indexing="ij")
        r = np.exp(U)
        x, y = r * np.cos(P), r * np.sin(P)
        res = []
        for t in range(8):
            f = 0
            for _ in range(rng.integers(2, 5)):
                M = np.eye(2) + 0.6 * rng.normal(size=(2, 2))
                c = rng.normal(size=2) * rng.uniform(0, 1.5)
                f = f + rng.uniform(0.2, 1) * chi0(M[0, 0] * x + M[0, 1] * y - c[0], M[1, 0] * x + M[1, 1] * y - c[1])
            f = r ** (N / s["p"]) * f
            for _ in range(60):
                f = step(f, s)
            res.append((quotient(f, s) / base[0], quotient(pad(f, 512), sf) / base[1]))
        print("2. (M), N=2, k=%.1f: quotients on 32 angles / same functions on 512 angles: " % k + ", ".join("%.4f/%.4f" % x for x in res))


if __name__ == "__main__":
    for N, k in [(4, 3), (5, 3), (5, 4), (6, 5), (7, 3), (8, 3), (8, 7), (4, 2)]:
        theorem4(N, k)
    grid_effect()

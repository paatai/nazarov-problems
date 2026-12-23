"""Hostile audit A, evidence only.  Independent test of Lemma Q_S on S^2 and S^3.

The Hermitian form  B(Y,Y') = int_{|Im z|<=tau} Y(z) conj(Y'(z)) dmu(z)  on the complexified sphere
{z in C^{m+1}: z.z = 1}, with z = sqrt(1+|b|^2) x + i b, b orthogonal to x, dmu = dvol(x) db, is computed by
product quadrature (exact for the polynomials involved in x; Gauss in |b|) for a real orthonormal basis of
spherical harmonics extended as homogeneous harmonic polynomials.  Lemma Q_S says that B is diagonal, constant on
each degree, with entry  beta_l = int_{|b|<=tau} G_l(1+2|b|^2) db <= exp(2 l tau) omega_m tau^m.

Run: nice -n 10 python3 -B check_tube_form.py > check_tube_form.out
"""
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import numpy as np
from numpy.polynomial import polynomial as P
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, gammaln


def legendre_coeffs(l):
    c = np.zeros(l + 1)
    c[l] = 1.0
    return np.polynomial.legendre.leg2poly(c)


def G(l, lam, t):
    return eval_gegenbauer(l, lam, t) / math.exp(gammaln(l + 2 * lam) - gammaln(2 * lam) - gammaln(l + 1))


def solid3(j, v):
    """Homogeneous harmonic polynomials of degree j on C^3 (v: 3 x n complex), 2j+1 of them, real coefficients."""
    v1, v2, v3 = v
    rho2 = v1 * v1 + v2 * v2 + v3 * v3
    out = []
    p = legendre_coeffs(j)
    for k in range(j + 1):
        q = P.polyder(p, k) if k else p          # degree j-k, parity of j-k
        s = np.zeros_like(v1)
        for i, c in enumerate(q):
            if abs(c) > 0:
                s = s + c * v3 ** i * rho2 ** ((j - k - i) // 2)
        plus, minus = (v1 + 1j * v2) ** k, (v1 - 1j * v2) ** k
        out.append(s * (plus + minus) / 2)
        if k:
            out.append(s * (plus - minus) / 2j)
    return out


def basis_s2(lmax, z):
    fs, degs = [], []
    for l in range(lmax + 1):
        for f in solid3(l, z):
            fs.append(f)
            degs.append(l)
    return np.array(fs), np.array(degs)


def basis_s3(lmax, z):
    fs, degs = [], []
    for l in range(lmax + 1):
        for j in range(l + 1):
            g = eval_gegenbauer_poly(l - j, j + 1, z[3])
            for h in solid3(j, z[:3]):
                fs.append(g * h)
                degs.append(l)
    return np.array(fs), np.array(degs)


def eval_gegenbauer_poly(n, lam, t):
    a, b = np.ones_like(t), 2 * lam * t
    if n == 0:
        return a
    for k in range(1, n):
        a, b = b, (2 * (k + lam) * t * b - (k + 2 * lam - 1) * a) / (k + 1)
    return b


def quad_s2(lmax):
    """points x (3 x n), weights, and tangent frames E (3 x 2 x n) on S^2."""
    t, wt = leggauss(lmax + 3)
    n = 2 * lmax + 5
    ph = 2 * np.pi * np.arange(n) / n
    T, PH = np.meshgrid(t, ph, indexing="ij")
    w = np.repeat(wt[:, None], n, 1) * 2 * np.pi / n
    s = np.sqrt(1 - T ** 2)
    x = np.array([s * np.cos(PH), s * np.sin(PH), T]).reshape(3, -1)
    e1 = np.array([T * np.cos(PH), T * np.sin(PH), -s]).reshape(3, -1)
    e2 = np.array([-np.sin(PH), np.cos(PH), 0 * PH]).reshape(3, -1)
    return x, w.ravel(), np.stack([e1, e2], 1)


def quad_s3(lmax):
    """hyperspherical coordinates; weight sin^2(th) by Gauss-Chebyshev of the second kind."""
    n = lmax + 3
    k = np.arange(1, n + 1)
    th = k * np.pi / (n + 1)
    wth = np.pi / (n + 1) * np.sin(th) ** 2
    x2, w2, e = quad_s2(lmax)
    xs, ws, frames = [], [], []
    for a, wa in zip(th, wth):
        xs.append(np.vstack([math.sin(a) * x2, np.full((1, x2.shape[1]), math.cos(a))]))
        ws.append(wa * w2)
        f1 = np.vstack([math.cos(a) * x2, np.full((1, x2.shape[1]), -math.sin(a))])
        f2 = np.vstack([e[:, 0], np.zeros((1, x2.shape[1]))])
        f3 = np.vstack([e[:, 1], np.zeros((1, x2.shape[1]))])
        frames.append(np.stack([f1, f2, f3], 1))
    return np.concatenate(xs, 1), np.concatenate(ws), np.concatenate(frames, 2)


def run(m, lmax, tau):
    x, w, E = quad_s2(lmax) if m == 2 else quad_s3(lmax)
    basis = basis_s2 if m == 2 else basis_s3
    lam = (m - 1) / 2
    Y, deg = basis(lmax, x.astype(complex))
    gram = (Y * w) @ Y.conj().T
    offg = np.abs(gram - np.diag(np.diag(gram))).max() / np.abs(gram).max()
    norm = 1 / np.sqrt(np.real(np.diag(gram)))
    # fibre quadrature: |b| by Gauss-Legendre, direction on S^{m-1}
    r, wr = leggauss(12)
    r, wr = tau * (r + 1) / 2, tau * wr / 2
    if m == 2:
        nd = 2 * lmax + 5
        ps = 2 * np.pi * np.arange(nd) / nd
        dirs, wd = np.array([np.cos(ps), np.sin(ps)]), np.full(nd, 2 * np.pi / nd)
    else:
        dirs, wd, _ = quad_s2(lmax)
    B = np.zeros((len(deg), len(deg)), complex)
    for ri, wi in zip(r, wr):
        for d in range(dirs.shape[1]):
            b = ri * np.einsum("ikn,k->in", E, dirs[:, d])
            z = np.sqrt(1 + ri ** 2) * x + 1j * b
            assert np.abs((z * z).sum(0) - 1).max() < 1e-10
            F = basis(lmax, z)[0] * norm[:, None]
            B += (F * (w * wi * wd[d] * ri ** (m - 1))) @ F.conj().T
    diag = np.real(np.diag(B))
    off = np.abs(B - np.diag(np.diag(B))).max()
    omega = math.pi ** (m / 2) / math.gamma(m / 2 + 1)
    print(f"m={m}, lmax={lmax}, tau={tau}: dim={len(deg)}, real Gram off-diagonal {offg:.1e}, tube form off-diagonal max {off:.1e}")
    rr, wrr = leggauss(60)
    rr, wrr = tau * (rr + 1) / 2, tau * wrr / 2
    for l in range(lmax + 1):
        dl = diag[deg == l]
        pred = m * omega * np.sum(wrr * rr ** (m - 1) * G(l, lam, 1 + 2 * rr ** 2))
        print(f"   l={l}: mult {len(dl):3d}, entry min {dl.min():.10f} max {dl.max():.10f}, trace formula {pred:.10f},"
              f" bound {math.exp(2 * l * tau) * omega * tau ** m:.6f}")


if __name__ == "__main__":
    run(2, 6, 0.3)
    run(2, 6, 1.0)
    run(3, 4, 0.5)

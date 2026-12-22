# Curated by Paata Ivanisvili
"""Recorder's check of Part I of blind_reconstruction_A.md (evidence only): random discrete measures, random Phi and phi, |f| = 1.

(1) the formulas for S_phi[1,1,1], S_phi[f,f,f], S_phi[1,f,conj f];
(2) Lemma 1: S_phi[1,1,1] <= 56*||K f||^2 + 3*D, also for f far from 1 and for f that minimizes ||K f|| (smallest singular vector, normalized to modulus 1);
(3) formula (2.1): S = abc*(8A^2+F).
"""
import numpy as np

rng = np.random.default_rng(11)
worst, err, err2 = 0.0, 0.0, 0.0
for trial in range(400):
    n = int(rng.integers(5, 26))
    x = (rng.normal(size=n) + 1j * rng.normal(size=n)) * 10.0 ** rng.uniform(-2, 0, n)
    if trial % 3 == 0:
        x = np.sort(rng.uniform(-1, 1, n)) + 1e-3j * rng.normal(size=n)
    w = rng.exponential(size=n)
    Phi = 10.0 ** rng.uniform(-3, 0, n) if trial % 2 else np.full(n, 10.0 ** rng.uniform(-3, 0))
    phi = rng.random(n)
    d = x[:, None] - x[None, :]
    den = np.abs(d) ** 2 + Phi[:, None] * Phi[None, :]
    k = np.conj(d) / den
    K = lambda p: k @ (p * w)
    T = np.real(k[:, :, None] * np.conj(k[:, None, :]))            # T_x(x,y,z)
    Sphi = phi[:, None, None] * T + phi[None, :, None] * np.transpose(T, (1, 0, 2)) + phi[None, None, :] * np.transpose(T, (1, 2, 0))
    S = T + np.transpose(T, (1, 0, 2)) + np.transpose(T, (1, 2, 0))
    # (2.1)
    P, Q, R = np.abs(d) ** 2, np.abs(d) ** 2, np.abs(d) ** 2
    P3, Q3, R3 = P[:, :, None], Q[None, :, :], R[:, None, :]
    X, Y, Z = (P3 + R3 - Q3) / 2, (P3 + Q3 - R3) / 2, (Q3 + R3 - P3) / 2
    al, be, ga = Phi[:, None, None], Phi[None, :, None], Phi[None, None, :]
    F = be * ga * X + al * ga * Y + al * be * Z
    abc = 1 / (den[:, :, None] * den[None, :, :] * den[:, None, :])
    err2 = max(err2, np.max(np.abs(S - abc * (X * Q3 + Y * R3 + Z * P3 + F)) / (np.abs(S).max())))
    form = lambda p, q, r: np.einsum('ijk,i,j,k->', Sphi, p * w, q * w, r * w)
    one = np.ones(n)
    for kind in range(3):
        if kind == 0:
            f = np.exp(2j * np.pi * rng.random(n))
        elif kind == 1:
            f = np.exp(1j * rng.normal(size=n) * 10.0 ** rng.uniform(-3, 0))
        else:
            v0 = np.linalg.svd(np.sqrt(phi * w)[:, None] * k * w[None, :])[2][-1].conj()
            f = np.exp(1j * np.angle(v0)); f = f * np.exp(-1j * np.angle(np.sum(f * w)))
        u, u1, v = K(f), K(np.conj(f)), K(one)
        ip = lambda a, b: np.sum(phi * w * a * np.conj(b))
        A = form(one, one, one); B = form(f, f, f); C = form(one, f, np.conj(f))
        sc = abs(A) + abs(B) + abs(C)
        err = max(err, abs(A - 3 * ip(v, v)) / sc, abs(B - 3 * ip(f * u, u1)) / sc,
                  abs(C - (ip(u, u) + ip(u1, u1)) / 2 - np.real(ip(f * v, u)) - np.real(ip(f * u1, v))) / sc)
        D = 3 * np.einsum('ijk,i,j,k->', np.abs(Sphi), np.abs(f - 1) * w, w, w)
        worst = max(worst, A.real / (56 * ip(u, u).real + 3 * D))
print(f'1200 cases: relative error of the three formulas {err:.1e}, of (2.1) {err2:.1e}; largest S_0/(56 ||Kf||^2 + 3 D) = {worst:.3f} (must be <= 1)')

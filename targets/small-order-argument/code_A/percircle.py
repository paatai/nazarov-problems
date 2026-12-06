"""Numerical sanity checks of Lemma 3.2 (constructor_A.md).  Evidence only.

For a finite zero set (plus m zeros at the origin) and a circle |z| = s we compute a continuous branch
F(theta) of arg f(s e^{i theta}) on a fine grid, push the uniform measure forward mod 2pi into B bins, and report
  delta_obs = 1 - B * min_bin_mass   (deficiency for arcs of length 2pi/B, all positions),
and compare with the proved bound delta of Lemma 3.2 (K, eta given).
Continuous branch used (exact):  for |a|<s: arg(1 - z/a) = theta + pi - arg a + Arg(1 - a/z);
for |a|>s: Arg(1 - z/a) (principal, since Re(1 - z/a) > 0).
"""
import math
import sys
import numpy as np


def F_branch(theta, zeros, m, s):
    z = s * np.exp(1j * theta)
    F = m * theta.copy()
    for a in zeros:
        if abs(a) < s:
            F += theta + math.pi - np.angle(a) + np.angle(1 - a / z)
        else:
            F += np.angle(1 - z / a)
    return F


def deficiency(zeros, m, s, J=1 << 21, B=256, chunk=64):
    theta = (np.arange(J) + 0.5) * (2 * math.pi / J)
    zeros = np.asarray(zeros, dtype=complex)
    F = m * theta.copy()
    inner = zeros[np.abs(zeros) < s]
    outer = zeros[np.abs(zeros) >= s]
    z = s * np.exp(1j * theta)
    for i in range(0, len(inner), chunk):
        a = inner[i:i + chunk][:, None]
        F += np.sum(theta[None, :] + math.pi - np.angle(a) + np.angle(1 - a / z[None, :]), axis=0)
    for i in range(0, len(outer), chunk):
        a = outer[i:i + chunk][:, None]
        F += np.sum(np.angle(1 - z[None, :] / a), axis=0)
    x = np.mod(F, 2 * math.pi)
    h, _ = np.histogram(x, bins=B, range=(0, 2 * math.pi))
    mass = h / J
    return 1 - B * mass.min(), 1 - B * mass.max(), len(inner) + m


def lemma_bound(zeros, m, s, K=9.0, eta=0.14):
    zeros = np.asarray(zeros, dtype=complex)
    r = np.abs(zeros)
    near = np.sum(r < s / K)
    Np = m + near
    M = np.sum((r >= s / K) & (r <= K * s))
    Phi = np.sum(s / r[r > K * s])
    beta = 1 / (K - 1) + K * Phi / ((K - 1) * Np)
    g = 1 - eta - beta
    if g <= 0:
        return math.inf, Np, M
    mu = M / Np
    lam = g * Np
    V0 = 4 * K / (K * K - 1) * (Np + K * Phi)
    delta = mu / eta + 2 * mu / g + 12 * eta * mu / g**2 + V0 / lam**2
    return delta, Np, M


def regular_zeros(rho, nmax, rng):
    # n(t) ~ t^rho : radii t_k = k^{1/rho}, random arguments
    k = np.arange(1, nmax + 1)
    rad = k ** (1.0 / rho)
    ang = rng.uniform(0, 2 * math.pi, size=nmax)
    return rad * np.exp(1j * ang)


def main():
    rng = np.random.default_rng(1)
    out = []
    # (a) regular zero sets: rho = 0.05, 0.1; circles at several radii
    for rho in [0.05, 0.1]:
        Z = regular_zeros(rho, 600, rng)
        for kk in [200, 300, 400]:
            s = (kk + 0.37) ** (1.0 / rho)
            d_obs, e_obs, N = deficiency(Z, 0, s)
            d_b, Np, M = lemma_bound(Z, 0, s)
            out.append(("regular rho=%.2f" % rho, s, N, Np, M, d_obs, d_b))
    # (b) adversarial aligned jumps: m zeros at 0, M zeros just inside |z|=1 at angles 2 pi j/m, rel. distance d
    for m, M, d in [(200, 2, 1e-4), (200, 10, 1e-4), (200, 20, 1e-4), (400, 40, 1e-4), (200, 10, 1e-2)]:
        Z = [(1 - d) * np.exp(2j * math.pi * j / m) for j in range(M)]
        d_obs, e_obs, N = deficiency(Z, m, 1.0, J=1 << 22, B=512)
        d_b, Np, M_ = lemma_bound(Z, m, 1.0)
        out.append(("aligned m=%d M=%d d=%g" % (m, M, d), 1.0, N, Np, M_, d_obs, d_b))
    # (c) random clusters of M zeros near the circle (both sides), m zeros at 0
    for m, M in [(200, 10), (200, 40)]:
        for trial in range(3):
            ang0 = rng.uniform(0, 2 * math.pi)
            rad = 1 + rng.normal(0, 0.01, size=M)
            ang = ang0 + rng.normal(0, 0.01, size=M)
            Z = rad * np.exp(1j * ang)
            d_obs, e_obs, N = deficiency(Z, m, 1.0, J=1 << 22, B=512)
            d_b, Np, M_ = lemma_bound(Z, m, 1.0)
            out.append(("cluster m=%d M=%d #%d" % (m, M, trial), 1.0, N, Np, M_, d_obs, d_b))
    print("%-28s %12s %6s %6s %5s %10s %10s" % ("case", "s", "N(s)", "N'", "M", "delta_obs", "delta_bnd"))
    for row in out:
        print("%-28s %12.4g %6d %6d %5d %10.5f %10.4f" % row)
        sys.stdout.flush()


if __name__ == "__main__":
    main()

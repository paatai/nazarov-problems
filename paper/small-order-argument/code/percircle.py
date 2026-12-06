"""Numerical check of the per-circle lemma (Lemma 3.2) on test configurations.  Evidence only.  Output: percircle.txt.

For a finite zero set (plus m zeros at the origin) and a circle |z| = s we compute an exact continuous branch F(theta)
of arg f(s e^{i theta}) on a grid of J points, push the uniform measure on the grid forward mod 2pi into B bins, and report
  delta_obs = 1 - B * (smallest bin mass),
the deficiency for arcs of length 2pi/B.  It is compared with the bound delta of Lemma 3.2 for K = 9, eta = 0.14.
Continuous branch (exact): for |a| < s, arg(1 - z/a) = theta + pi - arg a + Arg(1 - a/z); for |a| > s, Arg(1 - z/a)
(principal value, since Re(1 - z/a) > 0).

Configurations:
  regular     zeros at radii k^{1/rho} (k = 1..600) with independent uniform arguments, m = 0;
  equispaced  m zeros at 0 and M zeros at (1-d) e^{2 pi i j/m}, j = 0..M-1, on the unit circle
              (not the aligned construction of aligned.py);
  cluster     m zeros at 0 and M zeros at radius 1 + N(0, 0.01^2), argument ang0 + N(0, 0.01^2).
"""
import math
import sys

import numpy as np


def deficiency(zeros, m, s, J=1 << 21, B=256, chunk=16):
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
    """delta of Lemma 3.2; returns (delta, N', M)."""
    zeros = np.asarray(zeros, dtype=complex)
    r = np.abs(zeros)
    near = int(np.sum(r < s / K))
    Np = m + near
    M = int(np.sum((r >= s / K) & (r <= K * s)))
    Phi = float(np.sum(s / r[r > K * s]))
    beta = (1 + K * Phi / Np) / (K - 1)
    g = 1 - eta - beta
    if g <= 0:
        return math.inf, Np, M
    mu = M / Np
    lam = g * Np
    V0 = 4 * K / (K * K - 1) * (Np + K * Phi)
    delta = mu / eta + 2 * mu / g + 12 * eta * mu / g**2 + V0 / lam**2
    return delta, Np, M


def regular_zeros(rho, nmax, rng):
    k = np.arange(1, nmax + 1)
    rad = k ** (1.0 / rho)
    ang = rng.uniform(0, 2 * math.pi, size=nmax)
    return rad * np.exp(1j * ang)


def main():
    rng = np.random.default_rng(1)
    out = []
    for rho in [0.05, 0.1]:
        Z = regular_zeros(rho, 600, rng)
        for kk in [200, 300, 400]:
            s = (kk + 0.37) ** (1.0 / rho)
            d_obs, e_obs, N = deficiency(Z, 0, s)
            d_b, Np, M = lemma_bound(Z, 0, s)
            out.append(("regular rho=%.2f" % rho, s, N, Np, M, d_obs, d_b))
    for m, M, d in [(200, 2, 1e-4), (200, 10, 1e-4), (200, 20, 1e-4), (400, 40, 1e-4), (200, 10, 1e-2)]:
        Z = [(1 - d) * np.exp(2j * math.pi * j / m) for j in range(M)]
        d_obs, e_obs, N = deficiency(Z, m, 1.0, J=1 << 22, B=512)
        d_b, Np, M_ = lemma_bound(Z, m, 1.0)
        out.append(("equispaced m=%d M=%d d=%g" % (m, M, d), 1.0, N, Np, M_, d_obs, d_b))
    for m, M in [(200, 10), (200, 40)]:
        for trial in range(3):
            ang0 = rng.uniform(0, 2 * math.pi)
            rad = 1 + rng.normal(0, 0.01, size=M)
            ang = ang0 + rng.normal(0, 0.01, size=M)
            Z = rad * np.exp(1j * ang)
            d_obs, e_obs, N = deficiency(Z, m, 1.0, J=1 << 22, B=512)
            d_b, Np, M_ = lemma_bound(Z, m, 1.0)
            out.append(("cluster m=%d M=%d #%d" % (m, M, trial), 1.0, N, Np, M_, d_obs, d_b))
    lines = ["%-30s %12s %6s %6s %5s %10s %10s" % ("case", "s", "N(s)", "N'", "M", "delta_obs", "delta_bnd")]
    for row in out:
        lines.append("%-30s %12.4g %6d %6d %5d %10.5f %10.4f" % row)
    viol = [row for row in out if row[5] > row[6]]
    lines.append("violations (delta_obs > delta_bnd): %d" % len(viol))
    text = "\n".join(lines)
    print(text)
    sys.stdout.flush()
    with open("percircle.txt", "w") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()

"""Numerical check of the per-circle lemma (Lemma 3.2) on test configurations.  Evidence only.  Output: percircle.txt.

For a finite zero set (plus m zeros at the origin) and a circle |z| = s we compute a continuous branch F of
arg f(s e^{i theta}) at theta_i = 2 pi i/J, i = 0..J-1, factor by factor and in closed form: for |a| < s,
arg(1 - z/a) = theta + pi - arg a + Arg(1 - a/z), and for |a| > s, Arg(1 - z/a) (principal values; the real parts of
1 - a/z and 1 - z/a are positive).  Let F_J be the piecewise linear interpolant of these values, with
F_J(2 pi) = F(0) + 2 pi n, n = N(s).  On each segment F_J is linear, so the image of d(theta) under F_J is uniform on an
interval; summing these pieces we obtain exactly the masses of the B bins [2 pi b/B, 2 pi (b+1)/B) of T under the image
of d(theta) by F_J mod 2 pi, and report
  delta_obs = 1 - (B/2 pi) * (smallest bin mass),   excess = (B/2 pi) * (largest bin mass) - 1.
delta_obs is the largest relative deficiency of nu_s on the B bins; up to discretization, delta_obs <= 1 - X(s).  It is
given for (J, B), (2J, B) and (2J, 4096) as a check of convergence, and compared with the bound delta of Lemma 3.2 for
K = 9, eta = 0.14.  (Counting the sample points in each bin instead would make errors of order 1e-3 here.)

Configurations (the random ones are drawn from default_rng(1) in the order below):
  regular     zeros at radii k^{1/rho} (k = 1..600) with independent uniform arguments, m = 0;
  equispaced  m zeros at 0 and M zeros at (1-d) e^{2 pi i j/m}, j = 0..M-1, on the unit circle
              (not the aligned construction of aligned.py);
  cluster     m zeros at 0 and M zeros at radius 1 + N(0, 0.01^2), argument ang0 + N(0, 0.01^2).
"""
import math
import sys

import numpy as np

TWO_PI = 2 * math.pi
FINE_B = 4096


def branch(zeros, m, s, J):
    """Values of a continuous branch of arg f(s e^{i theta}) at theta = 2 pi i/J, i = 0..J-1, and N(s)."""
    zeros = np.asarray(zeros, dtype=complex)
    r = np.abs(zeros)
    if np.any(r == s):
        raise ValueError("a zero lies on the circle")
    theta = np.arange(J) * (TWO_PI / J)
    inner, outer = zeros[r < s], zeros[r > s]
    n = m + len(inner)
    F = n * theta + float(np.sum(math.pi - np.angle(inner)))
    zinv = np.exp(-1j * theta) / s
    for a in inner:
        F += np.angle(1 - a * zinv)
    del zinv
    z = s * np.exp(1j * theta)
    for a in outer:
        F += np.angle(1 - z * (1 / a))
    return F, n


def pl_bin_masses(F, n, B):
    """Masses of the B equal bins of T under the image of d(theta) by the piecewise linear interpolant of F, mod 2 pi."""
    J = len(F)
    h = TWO_PI / J
    w = TWO_PI / B
    Fe = np.append(F, F[0] + TWO_PI * n)
    lo = np.minimum(Fe[:-1], Fe[1:])
    hi = np.maximum(Fe[:-1], Fe[1:])
    shift = TWO_PI * math.floor(lo.min() / TWO_PI)
    lo -= shift
    hi -= shift
    il = np.floor(lo / w).astype(np.int64)
    ih = np.floor(hi / w).astype(np.int64)
    nb = int(ih.max()) + 2
    one = il == ih
    mass = np.bincount(il[one], minlength=nb) * h
    lo, hi, il, ih = lo[~one], hi[~one], il[~one], ih[~one]
    rate = h / (hi - lo)
    mass += np.bincount(il, weights=((il + 1) * w - lo) * rate, minlength=nb)
    mass += np.bincount(ih, weights=(hi - ih * w) * rate, minlength=nb)
    full = np.bincount(il + 1, weights=w * rate, minlength=nb) - np.bincount(ih, weights=w * rate, minlength=nb)
    mass += np.cumsum(full)
    folded = np.bincount(np.arange(nb) % B, weights=mass, minlength=B)
    if abs(folded.sum() - TWO_PI) > 1e-8:
        raise AssertionError("bin masses do not add up to 2 pi")
    return folded


def deficiency(zeros, m, s, J, B):
    """[(delta_obs, excess) for (J, B), (2J, B), (2J, FINE_B)] and N(s)."""
    F2, n = branch(zeros, m, s, 2 * J)
    res = []
    for F, b in ((F2[::2], B), (F2, B), (F2, FINE_B)):
        rel = pl_bin_masses(F, n, b) * (b / TWO_PI)
        res.append((1 - rel.min(), rel.max() - 1))
    return res, n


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
    cases = []
    for rho in [0.05, 0.1]:
        Z = regular_zeros(rho, 600, rng)
        for kk in [200, 300, 400]:
            cases.append(("regular rho=%.2f" % rho, Z, 0, (kk + 0.37) ** (1.0 / rho), 1 << 21, 256))
    for m, M, d in [(200, 2, 1e-4), (200, 10, 1e-4), (200, 20, 1e-4), (400, 40, 1e-4), (200, 10, 1e-2)]:
        Z = np.array([(1 - d) * np.exp(2j * math.pi * j / m) for j in range(M)])
        cases.append(("equispaced m=%d M=%d d=%g" % (m, M, d), Z, m, 1.0, 1 << 22, 512))
    for m, M in [(200, 10), (200, 40)]:
        for trial in range(3):
            ang0 = rng.uniform(0, 2 * math.pi)
            rad = 1 + rng.normal(0, 0.01, size=M)
            ang = ang0 + rng.normal(0, 0.01, size=M)
            cases.append(("cluster m=%d M=%d #%d" % (m, M, trial), rad * np.exp(1j * ang), m, 1.0, 1 << 22, 512))

    head = ("case", "s", "N(s)", "N'", "M", "log2J", "B", "dobs(J,B)", "dobs(2J,B)", "dobs(2J,4096)", "exc(2J,B)",
            "delta_bnd")
    lines = ["%-28s %10s %5s %5s %4s %5s %4s %11s %11s %13s %10s %9s" % head]
    rows = []
    for name, Z, m, s, J, B in cases:
        res, N = deficiency(Z, m, s, J, B)
        d_b, Np, M = lemma_bound(Z, m, s)
        rows.append((name, s, N, Np, M, J, B, res, d_b))
        lines.append("%-28s %10.4g %5d %5d %4d %5d %4d %11.3e %11.3e %13.3e %10.3e %9.4f"
                     % (name, s, N, Np, M, int(math.log2(J)), B, res[0][0], res[1][0], res[2][0], res[1][1], d_b))
        print(lines[-1])
        sys.stdout.flush()
    change_J = max(abs(r[7][0][0] - r[7][1][0]) for r in rows)
    lines.append("largest change of dobs(., B) from J to 2J points: %.1e" % change_J)
    for label, sel in [("regular 0.05", "regular rho=0.05"), ("regular 0.10", "regular rho=0.10"),
                       ("equispaced", "equispaced"), ("cluster M=10", "cluster m=200 M=10 "),
                       ("cluster M=40", "cluster m=200 M=40 ")]:
        vals = [r[7][1][0] for r in rows if r[0].startswith(sel)]
        fine = [r[7][2][0] for r in rows if r[0].startswith(sel)]
        lines.append("%-14s dobs(2J,B) in [%.2e, %.2e], dobs(2J,4096) in [%.2e, %.2e]"
                     % (label, min(vals), max(vals), min(fine), max(fine)))
    viol = [r for r in rows if max(x[0] for x in r[7]) > r[8]]
    lines.append("violations (any of the three dobs > delta_bnd): %d" % len(viol))
    text = "\n".join(lines)
    print("\n".join(lines[-7:]))
    with open("percircle.txt", "w") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()

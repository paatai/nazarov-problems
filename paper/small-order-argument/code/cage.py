"""Numerical illustration for the heuristic of Section 7 (a 'cage' of zeros).  Evidence only.  Output: cage.txt.

Background g0(z) = z^N.  Cage: p zeros b_j on the circle |z - 1| = R, at the equal-mass quantiles of
  d sigma(t) = (1/2pi) [ p + 2N Re( R e^{it} / (1 + R e^{it}) ) ] dt ,   p > 2NR/(1-R)  (so that sigma >= 0).
The Fourier coefficients of sigma are N (-1)^{n+1} R^n (n >= 1), so its logarithmic potential equals -N log|z| + const
in the disc |z - 1| < R.  We report the oscillation of arg f, f(z) = z^N prod_j (1 - z/b_j), on the circles
|z - 1| = kappa R; since arg f is harmonic in the disc, this is its oscillation on the closed disc |z - 1| <= kappa R.
For comparison, N arg z alone oscillates by about 2 N kappa R on |z - 1| = kappa R.
"""
import math

import numpy as np


def cage_points(N, R, p):
    """Equal-mass quantiles: CDF(t) = [p t + 2N arg(1 + R e^{it})] / (2 pi p), solved by Newton's method."""
    assert p > 2 * N * R / (1 - R), "density not positive"
    q = (np.arange(p) + 0.5) / p
    t = 2 * math.pi * q
    for _ in range(60):
        w = R * np.exp(1j * t)
        G = (p * t + 2 * N * np.angle(1 + w)) / (2 * math.pi * p) - q
        dG = (p + 2 * N * np.real(w / (1 + w))) / (2 * math.pi * p)
        t = t - G / dG
    return 1 + R * np.exp(1j * t)


def arg_osc_on_circle(N, b, center, rad, M=20000):
    t = np.arange(M) * (2 * math.pi / M)
    z = center + rad * np.exp(1j * t)
    F = N * np.angle(z)
    for i in range(0, len(b), 256):
        bb = b[i:i + 256][:, None]
        F = F + np.sum(np.angle(1 - z[None, :] / bb), axis=0)
    F = np.unwrap(F)
    return F.max() - F.min()


if __name__ == "__main__":
    lines = ["%6s %6s %6s %9s   osc(arg f) on |z-1| = kappa R, kappa = 0.3, 0.5, 0.7, 0.8      osc(N arg z), kappa=0.5"
             % ("N", "R", "p", "p/(NR)")]
    for N, R in [(1000, 0.1), (4000, 0.1), (4000, 0.05), (16000, 0.05)]:
        p = int(math.ceil(1.1 * 2 * N * R / (1 - R)))
        b = cage_points(N, R, p)
        oscs = [arg_osc_on_circle(N, b, 1.0, k * R) for k in (0.3, 0.5, 0.7, 0.8)]
        bare = arg_osc_on_circle(N, np.array([], dtype=complex), 1.0, 0.5 * R)
        lines.append("%6d %6.2f %6d %9.3f   " % (N, R, p, p / (N * R)) + "  ".join("%.2e" % o for o in oscs)
                     + "      %.1f" % bare)
    text = "\n".join(lines)
    print(text)
    with open("cage.txt", "w") as fh:
        fh.write(text + "\n")

"""Numerical evidence for the 'Faraday cage' heuristic (constructor_A.md, Section 8.2).  Evidence only.

Background g0(z) = z^N.  Cage: p zeros b_j on the circle |z-1| = R, at the equal-mass quantiles of
  d sigma(t) = (1/2pi) [ p + 2N Re( R e^{it} / (1 + R e^{it}) ) ] dt ,   p >= 2N R/(1-R)  (so sigma >= 0),
whose logarithmic potential equals -N log|z| + const inside the disc |z-1| < R (Fourier computation in Section 8.2).
We measure the oscillation of arg f, f = z^N prod (1 - z/b_j), on the discs |z-1| <= kappa R.  arg f is harmonic there,
so its oscillation on the closed disc equals the oscillation on the boundary circle (maximum principle).
"""
import math
import numpy as np


def cage_points(N, R, p, ngrid=200000):
    """Exact equal-mass quantiles: CDF(t) = [p t + 2N arg(1 + R e^{it})] / (2 pi p), solved by Newton."""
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
    return F.max() - F.min(), F.mean()


if __name__ == "__main__":
    print("%6s %6s %6s %10s   osc(arg f) on |z-1| = kappa R  for kappa = 0.3, 0.5, 0.7, 0.8" % ("N", "R", "p", "p/(N R)"))
    for N, R in [(1000, 0.1), (4000, 0.1), (4000, 0.05), (16000, 0.05)]:
        p = int(math.ceil(1.1 * 2 * N * R / (1 - R)))
        b = cage_points(N, R, p)
        oscs = [arg_osc_on_circle(N, b, 1.0, k * R)[0] for k in (0.3, 0.5, 0.7, 0.8)]
        ref = 2 * N * 0.5 * R  # osc of N arg z alone on |z-1| = R/2 (about 2 N R/2)
        print("%6d %6.2f %6d %10.3f   " % (N, R, p, p / (N * R)) + "  ".join("%.2e" % o for o in oscs)
              + "   (without cage, kappa=0.5: %.1f)" % ref)

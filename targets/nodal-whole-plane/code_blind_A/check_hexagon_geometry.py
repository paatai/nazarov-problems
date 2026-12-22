# Curated by Paata Ivanisvili
"""Geometry used in Section 8.5 (circuits on the triangular lattice) of the blind reconstruction.

R_1 = {|Re v| <= 5w/2, -3w <= (2/sqrt3) Im v <= -2w}, R_i = rotation by pi(i-1)/3.
Checked for several even w (sites of the lattice, Euclidean distances divided by w):
 - all R_i are lattice images of R_1; they lie in {w <= |v| <= 5w};
 - R_i and R_j are far apart if j != i, i+-1;
 - Q_i = R_i cap R_{i+1} is the full rhombus S_i cap S_{i+1}, away from the short sides of R_i and R_{i+1}.
"""
import numpy as np

s3 = np.sqrt(3.0)


def sites(w):
    m = np.arange(-8 * w, 8 * w + 1)
    M, N = np.meshgrid(m, np.arange(-3 * w, -2 * w + 1))
    z = (M + N / 2) + 1j * N * s3 / 2
    return z[np.abs(z.real) <= 5 * w / 2 + 1e-9]


for w in (4, 8, 12, 20):
    R = [sites(w) * np.exp(1j * np.pi * i / 3) for i in range(6)]
    lattice = lambda z: np.allclose([np.abs(x - np.round(x)).max() for x in (z.real - z.imag / s3, 2 * z.imag / s3)], 0, atol=1e-6)
    ok = all(lattice(r) for r in R)
    allz = np.concatenate(R)
    dist = lambda A, B: min(np.abs(a - B).min() for a in A)
    far = min(dist(R[0], R[j]) for j in (2, 3, 4)) / w
    strip = lambda z, i: (lambda y: (-3 * w - 1e-6 <= y) & (y <= -2 * w + 1e-6))(2 / s3 * (z * np.exp(-1j * np.pi * i / 3)).imag)
    Q = R[0][strip(R[0], 1) & (np.abs((R[0] * np.exp(-1j * np.pi / 3)).real) <= 5 * w / 2 + 1e-9)]      # R_1 cap R_2
    full = R[0][strip(R[0], 1)]                                    # sites of R_1 in S_2
    margin1 = 5 / 2 - np.abs(Q.real).max() / w
    margin2 = 5 / 2 - np.abs((Q * np.exp(-1j * np.pi / 3)).real).max() / w
    print("w=%2d lattice %s  |v|/w in [%.3f, %.3f]  dist(R1,R3..R5)/w = %.3f  Q=R1&R2: %d sites, R1&S2: %d, (w+1)^2=%d, Re Q/w in [%.2f,%.2f], margins %.2f %.2f"
          % (w, ok, np.abs(allz).min() / w, np.abs(allz).max() / w, far, len(Q), len(full), (w + 1) ** 2, Q.real.min() / w, Q.real.max() / w, margin1, margin2))

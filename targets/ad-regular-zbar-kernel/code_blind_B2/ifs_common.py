"""Shared helpers: planar similarities S(z) = r * omega * c(z) + b with c = id or complex conjugation.

Test IFS (SSC for ANY linear parts): S_j(z) = (1/3) L_j z + b_j, b_j = exp(2 pi i j/3); each S_j maps B(0,3/2)
into B(b_j,1/2) and these three discs are pairwise disjoint (|b_i - b_j| = sqrt 3 > 1).
  maps_fin: L_0 = rotation by 2pi/3, L_1 = reflection z -> conj z, L_2 = rotation by pi/2 (dihedral group of order 24)
  maps_irr: L_j = rotation by 1 radian for all j (no word is K-invariant)
"""
import numpy as np


class Map:
    def __init__(self, r, omega, refl, b):
        self.r, self.omega, self.refl, self.b = r, omega, refl, b

    def __call__(self, z):
        zz = np.conj(z) if self.refl else z
        return self.r * self.omega * zz + self.b


def compose(m1, m2):
    """Return the similarity m1 o m2."""
    r = m1.r * m2.r
    omega = m1.omega * (np.conj(m2.omega) if m1.refl else m2.omega)
    return Map(r, omega, m1.refl ^ m2.refl, m1(m2.b))


def word_map(maps, w):
    m = Map(1.0, 1.0 + 0j, False, 0j)
    for j in w:
        m = compose(m, maps[j])
    return m


def eps(m, c):
    """Twist of K = conj(z)/z^2 under the linear part L of m: K(L zeta) = eps(K(zeta))."""
    if m.refl:
        return m.omega ** (-3) * np.conj(c)
    return m.omega ** (-3) * c


def fixed_point(m):
    z = 0j
    for _ in range(2000):
        z = m(z)
    return z


def discretise(maps, depth, seed_point):
    """Point masses r_v at S_v(seed_point), |v| = depth, with the words v."""
    pts = np.array([seed_point], dtype=complex)
    wts = np.array([1.0])
    words = [()]
    for _ in range(depth):
        new_pts, new_wts, new_words = [], [], []
        for j, m in enumerate(maps):
            new_pts.append(m(pts))
            new_wts.append(m.r * wts)
            new_words += [(j,) + w for w in words]
        pts, wts, words = np.concatenate(new_pts), np.concatenate(new_wts), new_words
    return pts, wts, words


_b = [np.exp(2j * np.pi * j / 3) for j in range(3)]
maps_fin = [Map(1 / 3, np.exp(2j * np.pi / 3), False, _b[0]),
            Map(1 / 3, 1.0 + 0j, True, _b[1]),
            Map(1 / 3, np.exp(1j * np.pi / 2), False, _b[2])]
maps_irr = [Map(1 / 3, np.exp(1j * 1.0), False, _b[j]) for j in range(3)]

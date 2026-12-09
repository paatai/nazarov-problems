"""Fixed-point (CM) integrals Phi(w) = int_{E \\ S_w E} k(v_w - y) dmu(y), mu = normalized H^1|E.

IFS maps: (r, theta, refl, b) meaning S(z) = r e^{i theta} (conj z if refl else z) + b.
mu is the self-similar measure with weights r_j (sum r_j = 1), i.e. H^1|E / H^1(E) under SSC.

Discretization: each cylinder C of E \\ S_w E at depth n is replaced by mass mu(C) at the image c_C of a point of E.
Rigorous error bound (exact arithmetic aside): for y in C, |k(v-y)-k(v-c_C)| <= L * diam C / (|v-c_C| - diam C)^2,
with L = 3 for k = conj(z)/z^2 (|d_z k| + |d_zbar k| = 3/|z|^2) and L = 1 for k = 1/z.
"""
import numpy as np


def apply(m, z):
    r, th, refl, b = m
    zz = np.conj(z) if refl else z
    return r * np.exp(1j * th) * zz + b


def fixed_point(maps, word, z0=0j, iters=400):
    z = complex(z0)
    for _ in range(iters):
        for j in reversed(word):
            z = apply(maps[j], z)
    return z


def diam_bound(maps):
    """Upper bound for diam E: radius R of a ball B(c0,R) mapped into itself by every S_j."""
    c0 = np.mean([fixed_point(maps, [j]) for j in range(len(maps))])
    R = max(abs(apply(m, c0) - c0) / (1 - m[0]) for m in maps)
    return 2 * R


def cylinders(maps, prefix_maps, depth, z_in_E):
    """Points S_prefix S_u (z_in_E) and weights r_prefix r_u for all |u| = depth."""
    pts = np.array([z_in_E], dtype=complex)
    wts = np.array([1.0])
    for _ in range(depth):
        pts = np.concatenate([apply(m, pts) for m in maps])
        wts = np.concatenate([m[0] * wts for m in maps])
    for m in reversed(prefix_maps):
        pts = apply(m, pts)
        wts = m[0] * wts
    return pts, wts


def K(z):
    return np.conj(z) / z**2


def C(z):
    return 1.0 / z


def phi(maps, word, depth=8, kernel=K, L=3.0):
    v = fixed_point(maps, word)
    zE = fixed_point(maps, [0])
    D = diam_bound(maps)
    total = 0j
    err = 0.0
    for k in range(len(word)):
        pre = [maps[j] for j in word[:k]]
        for i in range(len(maps)):
            if i == word[k]:
                continue
            pts, wts = cylinders(maps, pre + [maps[i]], depth, zE)
            dist = np.abs(v - pts)
            dC = wts * D
            if np.any(dist <= dC):
                raise ValueError("depth too small for rigorous bound")
            total += np.sum(wts * kernel(v - pts))
            err += np.sum(wts * L * dC / (dist - dC) ** 2)
    return v, total, err


def ifs_rotfree(ratios, shifts):
    return [(r, 0.0, False, complex(b)) for r, b in zip(ratios, shifts)]


EXAMPLES = {
    # S1 applies: hull = equilateral triangle (angles pi/3)
    "triangle_1/3": ifs_rotfree([1 / 3] * 3, [0, 2 / 3, (2 / 3) * np.exp(1j * np.pi / 3)]),
    # four corners (Garnett) set: hull = square (angles pi/2), S1 does not apply
    "four_corner_1/4": ifs_rotfree([1 / 4] * 4, [0, 3 / 4, 3j / 4, 3 / 4 + 3j / 4]),
    # hexagonal set: hull = regular hexagon (angles 2pi/3), S1 does not apply
    "hexagon_1/6": ifs_rotfree([1 / 6] * 6, [(5 / 6) * np.exp(1j * np.pi * j / 3) for j in range(6)]),
}

if __name__ == "__main__":
    import sys
    depth = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for name, maps in EXAMPLES.items():
        print(f"== {name} (depth {depth})")
        words = [[0], [0, 1], [0, 0, 1], [1, 0, 2], [0, 1, 2, 3 % len(maps)]]
        for w in words:
            v, val, err = phi(maps, w, depth)
            print(f"  w={w}: v_w={v:.6f}  Phi_K={val:.6e}  |err|<={err:.2e}  nonzero={abs(val) > err}")
        v, val, err = phi(maps, [0], depth, kernel=C, L=1.0)
        print(f"  Cauchy Phi_C([0])={val:.6e} err<={err:.2e}")

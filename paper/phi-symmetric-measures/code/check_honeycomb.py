"""Floating-point checks for Section 5 and Theorem A of the paper (evidence only, not proofs).

1. Three-coset measures mu_w (Proposition 5.2) are phi-symmetric for a smooth admissible phi:
   H(x,t) = sum_y (x-y) phi(|x-y|/t) w_y vanishes to rounding error at every tested x and t.
2. Controls that must NOT be symmetric: Z^2 with weights depending on x mod 3; the honeycomb with one atom removed;
   Z (1D) with 3-periodic weights. Z with 2-periodic weights is form (iii) of Theorem A and must be symmetric.
3. Combinatorics: the honeycomb support is not point-symmetric (2v is not in A u (A+v)), cf. Proposition 5.6.
"""
import numpy as np

B = 1.8  # phi = 1 on [0,1], 0 on [B, inf), smooth and non-increasing in between


def _h(x):
    out = np.zeros_like(x, dtype=float)
    pos = x > 0
    out[pos] = np.exp(-1.0 / x[pos])
    return out


def phi(u):
    u = np.asarray(u, dtype=float)
    a, c = _h(B - u), _h(u - 1.0)
    return a / (a + c)


def H(points, weights, x, t):
    d = x[None, :] - points
    r = np.linalg.norm(d, axis=1)
    k = phi(r / t) * weights
    vec = (d * k[:, None]).sum(axis=0)
    scale = (r * np.abs(k)).sum()
    return vec, scale


def triangular(radius, w):
    w1, w2 = np.array([1.0, 0.0]), np.array([0.5, np.sqrt(3) / 2])
    v = (w1 + w2) / 3
    n = int(radius) + 3
    pts, wts = [], []
    for i in range(-2 * n, 2 * n + 1):
        for j in range(-2 * n, 2 * n + 1):
            a = i * w1 + j * w2
            for c in range(3):
                p = a + c * v
                if np.linalg.norm(p) <= radius and w[c] > 0:
                    pts.append(p)
                    wts.append(w[c])
    return np.array(pts), np.array(wts), v


def worst_ratio(points, weights, centers, ts):
    worst = 0.0
    for x in centers:
        for t in ts:
            vec, scale = H(points, weights, x, t)
            if scale > 0:
                worst = max(worst, np.linalg.norm(vec) / scale)
    return worst


def main():
    ts = np.geomspace(0.3, 8.0, 41)  # windows up to radius B*8 = 14.4
    R = 40.0
    print("Proposition 5.2: three-coset measures mu_w")
    for w in [(1, 1, 0), (1, 2, 0), (1, 2, 3), (5, 1, 1), (1, 1, 1)]:
        pts, wts, v = triangular(R, w)
        centers = pts[np.linalg.norm(pts, axis=1) < 6]
        print(f"  w={w}: {len(centers)} centres x {len(ts)} scales, max |H|/sum|x-y|phi w = "
              f"{worst_ratio(pts, wts, centers, ts):.2e}")

    print("Controls (must be visibly non-zero)")
    g = np.array([(i, j) for i in range(-45, 46) for j in range(-45, 46)], dtype=float)
    g = g[np.linalg.norm(g, axis=1) <= R]
    wz = 1.0 + ((g[:, 0] + 2 * g[:, 1]) % 3)
    centers = g[np.linalg.norm(g, axis=1) < 6]
    print(f"  Z^2 with weights 1+((x+2y) mod 3): max ratio = {worst_ratio(g, wz, centers, ts):.2e}")
    pts, wts, v = triangular(R, (1, 1, 0))
    keep = np.linalg.norm(pts - np.array([1.0, 0.0]), axis=1) > 1e-9
    pts2, wts2 = pts[keep], wts[keep]
    centers = pts2[np.linalg.norm(pts2, axis=1) < 3]
    print(f"  honeycomb minus one atom: max ratio = {worst_ratio(pts2, wts2, centers, ts):.2e}")
    z = np.arange(-60, 61, dtype=float)[:, None]
    wz1 = 1.0 + (z[:, 0] % 3)
    print(f"  Z with 3-periodic weights: max ratio = {worst_ratio(z, wz1, z[np.abs(z[:, 0]) < 5], ts):.2e}")
    wz2 = 1.0 + 2 * (z[:, 0] % 2)
    print(f"  Z with 2-periodic weights (Theorem A (iii), symmetric): max ratio = "
          f"{worst_ratio(z, wz2, z[np.abs(z[:, 0]) < 5], ts):.2e}")

    print("Combinatorics: honeycomb support A u (A+v) and the point 2v = 2*v - 0")
    pts, wts, v = triangular(10.0, (1, 1, 0))
    dist = np.min(np.linalg.norm(pts - 2 * v, axis=1))
    print(f"  distance from 2v to the honeycomb = {dist:.6f} (positive => 2v not in support)")


if __name__ == "__main__":
    main()

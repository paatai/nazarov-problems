"""Numerical sanity check for Lemma 3.3 (joint density at 6-separated points). No proof depends on it.

For E F(x)F(y) = k(x-y), k(v) = exp(-|v|^2/2), the covariance of (F, d1F, d2F) at one point is the
identity, and the cross-covariances between two points at offset v are
    k(v),  v_j k(v),  (delta_ij - v_i v_j) k(v).
Gershgorin: every eigenvalue of the full covariance lies in [1 - rho, 1 + rho], where rho is the
largest off-diagonal absolute row sum. The script computes rho for the centre of large patches of
the square and triangular lattices with spacing 6, and evaluates the bound used in the proof,
    sum_{k>=1} 8(2k+1) * 3 (1 + ((k+1)D)^2) exp(-(kD)^2/2)   at D = 6.
Standard library only.
"""
import math


def row_sums(points, centre=(0.0, 0.0)):
    s = [0.0, 0.0, 0.0]
    for p in points:
        v = (p[0] - centre[0], p[1] - centre[1])
        r2 = v[0] ** 2 + v[1] ** 2
        if r2 == 0:
            continue
        kv = math.exp(-r2 / 2)
        s[0] += kv * (1 + abs(v[0]) + abs(v[1]))
        for i in (0, 1):
            s[i + 1] += kv * (abs(v[i]) + abs((1 if i == 0 else 0) - v[i] * v[0])
                              + abs((1 if i == 1 else 0) - v[i] * v[1]))
    return max(s)


def main():
    D = 6.0
    square = [(D * a, D * b) for a in range(-12, 13) for b in range(-12, 13)]
    tri = [(D * (a + b / 2), D * b * math.sqrt(3) / 2) for a in range(-14, 15) for b in range(-14, 15)]
    print(f"square lattice, spacing 6:      rho = {row_sums(square):.3e}")
    print(f"triangular lattice, spacing 6:  rho = {row_sums(tri):.3e}")
    bound = sum(8 * (2 * k + 1) * 3 * (1 + ((k + 1) * D) ** 2) * math.exp(-((k * D) ** 2) / 2)
                for k in range(1, 60))
    print(f"bound used in the proof at D = 6: {bound:.3e}  (needs <= 1/2)")
    assert bound <= 0.5


if __name__ == "__main__":
    main()

"""Exact (integer) check of the shell condition (d) for mu_w, A3(1); evidence only.

Coordinates: a point x*w1 + y*w2 (w1=(1,0), w2=(1/2,sqrt3/2)) is stored as (X,Y) = (3x,3y), integers.
A + j v  <->  {(X,Y): X = Y = j mod 3}.  |x w1 + y w2|^2 = x^2+xy+y^2, so 9|.|^2 = X^2+XY+Y^2 (integer).
For a centre P in A + j v and each coset i, we check that the sum of (s - P) over s in A + i v with
9|s-P|^2 = q is the zero vector, for every q up to a bound. If every coset sum vanishes, then
sum_{|s-P|=r} w_s (P - s) = 0 for every weight vector w (condition (d) of A2).
Also: d = 3 discrete product with Z, and a negative control (coset A+v shifted).
"""
import itertools
from collections import defaultdict
import math

R = 30  # box half-width in units of 1/3 lattice coordinates


def coset_points(i, box):
    pts = []
    for X in range(-box, box + 1):
        for Y in range(-box, box + 1):
            if X % 3 == i % 3 and Y % 3 == i % 3:
                pts.append((X, Y))
    return pts


def Q(X, Y):
    return X * X + X * Y + Y * Y


def check_planar():
    qmax = None
    bad = 0
    nshell = 0
    for j in range(3):
        P = (j, j)
        for i in range(3):
            sums = defaultdict(lambda: [0, 0])
            for (X, Y) in coset_points(i, R + 3):
                dX, dY = X - P[0], Y - P[1]
                q = Q(dX, dY)
                if q == 0:
                    continue
                sums[q][0] += dX
                sums[q][1] += dY
            # only shells fully inside the box: 9 r^2 = q <= (R)^2 * (3/4) is safe (|X|<=R+... ) use q <= 0.7*R^2
            qb = int(0.7 * R * R)
            for q, (sx, sy) in sums.items():
                if q <= qb:
                    nshell += 1
                    if sx != 0 or sy != 0:
                        bad += 1
                        print("nonzero coset shell sum", j, i, q, sx, sy)
            qmax = qb
    print(f"planar: centres j=0,1,2, cosets i=0,1,2, shells 9r^2<= {qmax}: {nshell} shells checked, {bad} nonzero")


def check_d3_discrete(w=(1, 1, 0)):
    """mu_w (x) sum_{z in Z} delta_z in R^3; distances^2 scaled by 9: Q + 9 dz^2. Check full weighted sum."""
    bad = 0
    nshell = 0
    Z = 6
    pts = []
    for i in range(3):
        if w[i] == 0:
            continue
        for (X, Y) in coset_points(i, R + 3):
            for z in range(-Z - 2, Z + 3):
                pts.append((X, Y, z, w[i]))
    for j in range(3):
        if w[j] == 0:
            continue
        P = (j, j, 0)
        sums = defaultdict(lambda: [0, 0, 0])
        for (X, Y, z, wt) in pts:
            dX, dY, dz = X - P[0], Y - P[1], z - P[2]
            q = Q(dX, dY) + 9 * dz * dz
            if q == 0:
                continue
            sums[q][0] += wt * dX
            sums[q][1] += wt * dY
            sums[q][2] += wt * dz
        qb = min(int(0.7 * R * R), 9 * Z * Z)
        for q, s in sums.items():
            if q <= qb:
                nshell += 1
                if any(c != 0 for c in s):
                    bad += 1
    print(f"d=3 discrete product, w={w}: {nshell} shells checked, {bad} nonzero")


def point_symmetry_test(w):
    """Core lemma test: is S symmetric about each of its points with weights preserved?"""
    S = {i for i in range(3) if w[i] > 0}
    for j in S:          # centre coset
        for i in S:      # point coset
            k = (2 * j - i) % 3
            if k not in S or w[k] != w[i]:
                return False, (j, i, k)
    return True, None


def float_H_check():
    """Floating check of H_mu(x,t) for a smooth admissible phi and the honeycomb; negative control."""
    import numpy as np

    def phi(u):
        u = np.asarray(u, dtype=float)
        out = np.zeros_like(u)
        out[u < 1] = 1.0
        m = (u >= 1) & (u < 1.6)
        s = (u[m] - 1) / 0.6
        # smooth step from 1 to 0 on [1,1.6)
        a = np.exp(-1 / np.maximum(1 - s, 1e-300))
        bb = np.exp(-1 / np.maximum(s, 1e-300))
        out[m] = a / (a + bb)
        return out

    w1 = np.array([1.0, 0.0]); w2 = np.array([0.5, math.sqrt(3) / 2]); v = (w1 + w2) / 3
    N = 40
    base = np.array([m * w1 + n * w2 for m in range(-N, N + 1) for n in range(-N, N + 1)])

    def H(points, weights, x, t):
        d = x - points
        r = np.linalg.norm(d, axis=1)
        return (weights[:, None] * d * phi(r / t)[:, None]).sum(axis=0)

    for label, shift in [("honeycomb", np.zeros(2)), ("perturbed (A+v shifted by 0.03)", np.array([0.03, 0.0]))]:
        pts = np.vstack([base, base + v + shift])
        wts = np.ones(len(pts))
        worst = 0.0
        for x in [np.zeros(2), v + shift]:
            for t in [0.3, 0.6, 0.9, 1.7, 3.3, 7.1]:
                worst = max(worst, np.linalg.norm(H(pts, wts, x, t)))
        print(f"{label}: max |H(x,t)| over x in {{0, v}}, t in grid = {worst:.3e}")


if __name__ == "__main__":
    check_planar()
    for w in [(1, 1, 0), (2, 5, 0), (1, 2, 3), (1, 1, 1)]:
        check_d3_discrete(w)
    for w in [(1, 1, 0), (2, 5, 0), (0, 1, 1), (1, 2, 3), (1, 1, 2), (1, 1, 1), (1, 0, 0), (0, 0, 4)]:
        ok, wit = point_symmetry_test(w)
        print(f"w={w}: supp point-symmetric with weights preserved: {ok}  witness (centre coset, point coset, image coset)={wit}")
    float_H_check()

"""Curated by Paata Ivanisvili
Audit of N223, part 3, Theorem B1: (2.1), the choice of x_0 for given b and b'', and the size of the exceptional set of b''.
W = Koch snowflake polygon (4 generations), translated; T = a generic matrix with det > 1.  The points (x_0+A m-b)/N are computed with integers and
rounded to double precision only at the end (error 1e-16, while the distances in question are about 1/H >= 1e-11).
For each N: random pairs (b, b''), b in a box of size 2^10.  x_0 = lattice point next to b - A b''.
  S  = {m : x_0 + A m in N W + b},   S'' = Z^2 cap (lam T W + b'').
Printed: in how many cases S = S''; the largest number of points in the difference; the mean number of m for which (m-b'')/lam lies within C/H of the
boundary (this is lam^2 |(bd V)_{C/H}| in the mean, C = largest observed |p_m - p'_m| H); and the check that every m in the difference is one of these m."""
import random, numpy as np
from fractions import Fraction as Fr
random.seed(5)


def koch(g):
    P = np.array([[.5, .866], [1, 0], [0, 0.]]) - np.array([.5, .29])
    for _ in range(g):
        B = np.roll(P, -1, 0); d = (B - P) / 3; u = P + d; w = P + 2 * d; t = (u + w) / 2 + .8660254037844386 * np.stack([-d[:, 1], d[:, 0]], 1)
        P = np.stack([P, u, t, w], 1).reshape(-1, 2)
    return P


def inside(P, X):
    c = np.zeros(len(X), bool); Q = np.roll(P, -1, 0)
    for (x1, y1), (x2, y2) in zip(P, Q):
        s = (y1 > X[:, 1]) != (y2 > X[:, 1])
        if s.any(): c ^= s & (x1 + (X[:, 1] - y1) * (x2 - x1) / (y2 - y1 + (y1 == y2)) > X[:, 0])
    return c


def dist(P, X):
    r = np.full(len(X), 9.); Q = np.roll(P, -1, 0)
    for a, b in zip(P, Q):
        e = b - a; t = np.clip(((X - a) @ e) / (e @ e), 0, 1); r = np.minimum(r, np.hypot(*(X - a - t[:, None] * e).T))
    return r


W = koch(4); T = np.array([[1.307, -.611], [.423, .941]]); Ti = np.linalg.inv(T); V = W @ T.T
ar = lambda P: abs(np.sum(P[:, 0] * np.roll(P[:, 1], -1) - P[:, 1] * np.roll(P[:, 0], -1))) / 2
print(f'snowflake polygon with {len(W)} edges, |W| = {ar(W):.4f}, |V| = {ar(V):.4f}')
for e, kap in ((6, .2), (7, .2), (8, .2), (9, .2), (10, .2), (11, .2)):
    N = Fr(10) ** e + Fr(1, 3); H = int(float(N) ** (1 - kap)); lam = float(N / H); A = [[round(H * Ti[i, j]) for j in range(2)] for i in range(2)]
    r = int(1.6 * lam) + 2; M = np.array([(i, j) for i in range(-r, r + 1) for j in range(-r, r + 1)]); eq = worst = npts = near = 0; C = 0.; ok = True; trials = 20
    for _ in range(trials):
        b = [Fr(random.getrandbits(80), 2 ** 70) for _ in range(2)]; b2 = [Fr(random.getrandbits(50), 2 ** 50) for _ in range(2)]
        x0 = [round(b[i] - A[i][0] * b2[0] - A[i][1] * b2[1]) for i in range(2)]; D = 3 * 2 ** 70; Nn = 3 * 10 ** e + 1
        c = [int((x0[i] - b[i]) * D) for i in range(2)]
        p = np.array([[(c[i] + D * (A[i][0] * int(m[0]) + A[i][1] * int(m[1]))) / (Nn * 2 ** 70) for i in range(2)] for m in M]); q = (M - np.array([float(t) for t in b2])) / lam
        s, s2 = inside(W, p), inside(V, q); df = s != s2; k = int(df.sum()); eq += k == 0; worst = max(worst, k); npts += s2.sum()
        dd = np.hypot(*(p @ T.T - q).T); use = np.hypot(*q.T) < 1.6; C = max(C, float((dd[use]).max() * H)); dq = dist(V, q); near += int((dq <= C / H).sum()); ok &= bool((dq[df] <= C / H).all())
    print(f'N = 1e{e}, H = {H}, lam = {lam:.2f}: S = S\'\' for {eq} of {trials} pairs; largest difference {worst}; C = {C:.2f}; mean number of m near the boundary {near/trials:.2f}; '
          f'difference only there: {ok}; mean #S\'\' = {npts/trials:.1f} (lam^2 |V| = {lam**2*ar(V):.1f})', flush=True)

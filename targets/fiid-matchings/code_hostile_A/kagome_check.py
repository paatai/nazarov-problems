"""Check that Cay(<a,b | a^3 = b^3 = (ab)^3 = 1>, {a^{+-1}, b^{+-1}}) is the kagome lattice.

Faithful model (Coxeter-Moser, the plane group p3): a(z) = w z, b(z) = w (z - 1) + 1, w = exp(2 pi i / 3),
acting on C; elements are affine maps z -> u z + t with u a cube root of unity and t in Z[w].
Exact arithmetic: Eisenstein integers p + q w are stored as integer pairs (p, q), with w^2 = -1 - w.

Checks (on the ball of radius R in the word metric):
  1. a^3 = b^3 = (ab)^3 = id, and a, a^-1, b, b^-1 are four distinct non-identity elements.
  2. g -> (g(0), g(1)) is injective and lands on the edges of the honeycomb lattice formed by the
     classes 0 and 1 of Z[w] / (1 - w); hence g -> midpoint (g(0) + g(1)) / 2 is injective.
  3. Cayley adjacency g ~ g s (s in S) holds iff the two honeycomb edges share an endpoint
     (line graph of the honeycomb lattice = kagome lattice), tested on all pairs in the ball.
  4. Every vertex of the Cayley graph lies in exactly two triangles, and the graph is 4-regular.
  5. The image of the ball contains every honeycomb edge whose class-0 endpoint lies within
     a disc around 0 of radius proportional to R, so the image is all of the kagome lattice.
"""

import itertools
from collections import deque


def emul(x, y):
    p, q = x
    r, s = y
    # (p + q w)(r + s w) = pr + (ps + qr) w + qs w^2, with w^2 = -1 - w
    return (p * r - q * s, p * s + q * r - q * s)


def eadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def eneg(x):
    return (-x[0], -x[1])


ONE = (1, 0)
W = (0, 1)
W2 = emul(W, W)
ZERO = (0, 0)


def compose(f, g):
    """(f o g)(z) = u_f (u_g z + t_g) + t_f."""
    uf, tf = f
    ug, tg = g
    return (emul(uf, ug), eadd(emul(uf, tg), tf))


def apply(f, z):
    u, t = f
    return eadd(emul(u, z), t)


def inverse(f):
    u, t = f
    uinv = emul(u, u)  # u^3 = 1
    return (uinv, eneg(emul(uinv, t)))


ID = (ONE, ZERO)
A = (W, ZERO)
B = (W, eadd(eneg(W), ONE))  # w (z - 1) + 1 = w z + (1 - w)
Ainv, Binv = inverse(A), inverse(B)
S = {"a": A, "A": Ainv, "b": B, "B": Binv}


def power(f, n):
    r = ID
    for _ in range(n):
        r = compose(r, f)
    return r


def cls(z):
    """Class of z = p + q w in Z[w]/(1 - w) = F_3: w = 1 mod (1 - w), so p + q mod 3."""
    return (z[0] + z[1]) % 3


def norm2(z):
    p, q = z
    return p * p - p * q + q * q  # |p + q w|^2


def main(R=14):
    assert power(A, 3) == ID and power(B, 3) == ID and power(compose(A, B), 3) == ID
    assert len({A, Ainv, B, Binv, ID}) == 5

    dist = {ID: 0}
    queue = deque([ID])
    while queue:
        g = queue.popleft()
        if dist[g] == R:
            continue
        for s in S.values():
            h = compose(g, s)  # right multiplication: Cayley edges {g, g s}
            if h not in dist:
                dist[h] = dist[g] + 1
                queue.append(h)
    ball = list(dist)
    print(f"ball of radius {R}: {len(ball)} elements")

    edge_of = {}
    for g in ball:
        e = (apply(g, ZERO), apply(g, ONE))
        assert cls(e[0]) == 0 and cls(e[1]) == 1, "endpoints must be class 0 and class 1"
        assert norm2(eadd(e[1], eneg(e[0]))) == 1, "endpoints must be lattice neighbours"
        assert e not in edge_of, "g -> honeycomb edge must be injective"
        edge_of[e] = g
    print("check 2 passed: injective map onto class-0/class-1 honeycomb edges")

    inner = [g for g in ball if dist[g] <= R - 1]
    ballset = set(ball)
    for g in inner:
        nbrs = {compose(g, s) for s in S.values()}
        assert len(nbrs) == 4 and g not in nbrs
        eg = edge_of_g = (apply(g, ZERO), apply(g, ONE))
        for h in ball:
            if h == g:
                continue
            eh = (apply(h, ZERO), apply(h, ONE))
            share = (eg[0] == eh[0]) or (eg[1] == eh[1])
            assert share == (h in nbrs), "adjacency must equal sharing an endpoint"
        tri = 0
        for x, y in itertools.combinations(nbrs, 2):
            if compose(inverse(x), y) in S.values():
                tri += 1
        assert tri == 2, "each vertex lies in exactly two triangles"
    print(f"checks 3-4 passed on {len(inner)} inner vertices (all pairs within the ball)")

    rad2 = (R // 3) ** 2
    missing = 0
    for p in range(-R, R + 1):
        for q in range(-R, R + 1):
            z0 = (p, q)
            if cls(z0) != 0 or norm2(z0) > rad2:
                continue
            for nb in (ONE, W, W2):
                if (z0, eadd(z0, nb)) not in edge_of:
                    missing += 1
    assert missing == 0, f"{missing} honeycomb edges near 0 not hit"
    print(f"check 5 passed: all honeycomb edges with class-0 end in the disc |z|^2 <= {rad2} are hit")
    print("ALL CHECKS PASSED: Cay(D(3,3,3), {a^+-1, b^+-1}) is the line graph of the honeycomb = kagome")


if __name__ == "__main__":
    main()

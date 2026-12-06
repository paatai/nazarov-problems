"""Exact integer geometry of the triangular grid and its barycentric subdivision (kisrhombille tiling).

Coordinates: a point is (x, y) meaning (x*e1 + y*e2)/6 with e1=(1,0), e2=(1/2, sqrt3/2).
Lattice points have both coordinates divisible by 6, edge midpoints are lattice + (3,0),(0,3),(3,3),
up-cell centres lattice + (2,2), down-cell centres lattice + (4,4).

The symmetry group G (p6m) of the triangular tiling is symmorphic: g(x) = M x + l, M in D6 (integer 2x2 matrix in
the basis e1,e2), l in 6*Z^2.  G acts simply transitively on the barycentric tiles.
"""
from itertools import product

# D6 in the lattice basis.  R = rotation by 60 degrees, F = reflection in the x-axis.
R = (0, -1, 1, 1)   # (a, b, c, d) means [[a, b], [c, d]]
F = (1, 1, 0, -1)
I2 = (1, 0, 0, 1)


def mmul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def mapply(A, p):
    a, b, c, d = A
    return (a * p[0] + b * p[1], c * p[0] + d * p[1])


def _d6():
    els = []
    M = I2
    for k in range(6):
        els.append((M, (k, 0)))
        M = mmul(R, M)
    M = F
    for k in range(6):
        els.append((M, (k, 1)))
        M = mmul(R, M)
    return els


D6 = [m for m, _ in _d6()]          # index i <-> R^(i%6) F^(i//6)
D6_INDEX = {m: i for i, m in enumerate(D6)}
D6_KF = [kf for _, kf in _d6()]
D6_MUL = [[D6_INDEX[mmul(A, B)] for B in D6] for A in D6]
D6_INV = [next(j for j in range(12) if D6_MUL[i][j] == 0) for i in range(12)]


def det_sign(i):
    """+1 rotation, -1 reflection."""
    return 1 - 2 * D6_KF[i][1]


def cell_orient(i):
    """+1 if the linear part maps up-cells to up-cells, -1 if it swaps up/down."""
    k, f = D6_KF[i]
    return 1 if (k + f) % 2 == 0 else -1


# group element: (mi, lx, ly) with mi index into D6
IDENT = (0, 0, 0)


def gmul(g, h):
    """(g*h)(x) = g(h(x))."""
    mg, gx, gy = g
    mh, hx, hy = h
    tx, ty = mapply(D6[mg], (hx, hy))
    return (D6_MUL[mg][mh], tx + gx, ty + gy)


def ginv(g):
    m, lx, ly = g
    mi = D6_INV[m]
    tx, ty = mapply(D6[mi], (lx, ly))
    return (mi, -tx, -ty)


def gapply(g, p):
    m, lx, ly = g
    x, y = mapply(D6[m], p)
    return (x + lx, y + ly)


# ---------------------------------------------------------------- cells and tiles
def up_cell(a, b):
    """vertices of the up-cell with lower-left lattice point (a, b) (in lattice units)."""
    return ((6 * a, 6 * b), (6 * a + 6, 6 * b), (6 * a, 6 * b + 6))


def down_cell(a, b):
    return ((6 * a + 6, 6 * b), (6 * a, 6 * b + 6), (6 * a + 6, 6 * b + 6))


def cells_of_triangle(s):
    """cells of Delta_s = triangle with vertices 0, s e1, s e2.  Returns list of (kind, a, b, vertices)."""
    out = []
    for a in range(s):
        for b in range(s - a):
            out.append(("U", a, b, up_cell(a, b)))
    for a in range(s - 1):
        for b in range(s - 1 - a):
            out.append(("D", a, b, down_cell(a, b)))
    return out


def tiles_of_cell(verts):
    """6 barycentric tiles (V, Mid, C) of a cell."""
    P, Q, Rv = verts
    C = ((P[0] + Q[0] + Rv[0]) // 3, (P[1] + Q[1] + Rv[1]) // 3)
    out = []
    for V, W1, W2 in ((P, Q, Rv), (Q, Rv, P), (Rv, P, Q)):
        for W in (W1, W2):
            Mid = ((V[0] + W[0]) // 2, (V[1] + W[1]) // 2)
            out.append((V, Mid, C))
    return out


def tile_key(t):
    V, Mi, C = t
    return (V[0] + Mi[0] + C[0], V[1] + Mi[1] + C[1])


def tile_apply(g, t):
    return tuple(gapply(g, p) for p in t)


BASE_TILE = ((0, 0), (3, 0), (2, 2))


def tile_frame(t):
    """the unique g in G with g(BASE_TILE) = t."""
    V, Mi, C = t
    for mi in range(12):
        M = D6[mi]
        g = (mi, V[0], V[1])
        if gapply(g, BASE_TILE[1]) == Mi and gapply(g, BASE_TILE[2]) == C:
            return g
    raise ValueError("not a tile")


def in_triangle(p, s):
    x, y = p
    return x >= 0 and y >= 0 and x + y <= 6 * s


def triangle_tiles(s):
    """all barycentric tiles of Delta_s, with the cell they belong to."""
    tiles = []
    cell_of = []
    for ci, (kind, a, b, verts) in enumerate(cells_of_triangle(s)):
        for t in tiles_of_cell(verts):
            tiles.append(t)
            cell_of.append(ci)
    return tiles, cell_of


def to_cart_float(p):
    x, y = p
    return ((x + y / 2.0) / 6.0, (y * 3 ** 0.5 / 2.0) / 6.0)

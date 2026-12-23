# Curated by Paata Ivanisvili
"""
Hostile audit A: exact check of the geometric statements of Sections 3 and 4 with integer coordinates.
Coordinates: X = 2x, Y = number of rows below the top line.  Every unit edge of the lattice is a pair of lattice points.
 1. the tiles H, M1..M4 are congruent to P_m (their boundary is an isosceles trapezoid with sides k+1, k, 1, 1);
 2. the rules (F2): the cells of a tilted tile continue the rows exactly from the left side to the right side of the rule;
 3. U(M,...,M) is a trapezoid with parallel sides L+R, L and legs R;
 4. T_{3s} is the union of three congruent copies of D(s,s), and T_N minus a corner triangle T_L is D(N-L,L).
"""
from collections import Counter


def tri(j, i):
    q = i - j
    if i % 2 == 0:
        return [(q, j), (q + 2, j), (q + 1, j - 1)]
    return [(q, j - 1), (q + 2, j - 1), (q + 1, j)]


def boundary(cells):
    """maximal boundary segments: list of (direction, length)"""
    e = Counter()
    for (j, i) in cells:
        a, b, c = tri(j, i)
        for p, q in ((a, b), (b, c), (a, c)):
            e[(min(p, q), max(p, q))] += 1
    assert max(e.values()) <= 2
    unit = [s for s, n in e.items() if n == 1]
    lines = {}
    for (p, q) in unit:
        dx, dy = q[0] - p[0], q[1] - p[1]
        if dy == 0:
            key, pos = ("-", p[1]), p[0]
        elif dx * dy > 0:
            key, pos = ("\\", p[0] - p[1]), 2 * p[1]
        else:
            key, pos = ("/", p[0] + p[1]), 2 * min(p[1], q[1])
        lines.setdefault(key, []).append(pos)
    out = []
    for key, pos in lines.items():
        pos.sort()
        run = 1
        for a, b in zip(pos, pos[1:]):
            if b == a + 2:
                run += 1
            else:
                out.append((key[0], run))
                run = 1
        out.append((key[0], run))
    return sorted(out, key=lambda t: (t[1], t[0]))


def is_trapezoid(cells, long, short, leg):
    b = boundary(cells)
    if sorted(l for _, l in b) != sorted([long, short, leg, leg]):
        return False
    dirs = [x for x, _ in b]
    par = [x for x in set(dirs) if dirs.count(x) == 2]
    if len(par) != 1:
        return False
    return sorted(l for x, l in b if x == par[0]) == sorted([long, short])


def tile(ty, r, a, k):
    if ty == 1:
        return [(r + t, a + 2 * t + s) for t in range(k) for s in (0, 1)] + [(r + k, a + 2 * k)]
    if ty == 2:
        return [(r, a + 1)] + [(r + t, a + 2 * t + s) for t in range(1, k + 1) for s in (0, 1)]
    if ty == 3:
        return [(r, a)] + [(r + t, a + s) for t in range(1, k + 1) for s in (0, 1)]
    return [(r + t, a + s) for t in range(k) for s in (0, 1)] + [(r + k, a + 1)]


def rule(ty, a, k):
    if ty == 1:
        return [a + 2 * t for t in range(k + 1)], [a + 2 * t for t in range(1, k + 1)] + [a + 2 * k + 1]
    if ty == 2:
        return [a + 1] + [a + 2 * t for t in range(1, k + 1)], [a + 2 * t for t in range(1, k + 2)]
    if ty == 3:
        return [a] * (k + 1), [a + 1] + [a + 2] * k
    return [a] * k + [a + 1], [a + 2] * (k + 1)


for m in (3, 5, 7, 9, 11, 13, 15):
    k = (m - 1) // 2
    for i in (0, 1, 6, 7):
        assert is_trapezoid([(4, i + s) for s in range(m)], k + 1, k, 1)
    for ty in (1, 2, 3, 4):
        for a in range(20, 20 + 2 * m + 2):
            if a % 2 != (1 if ty <= 2 else 0):
                continue
            C = tile(ty, 5, a, k)
            assert len(set(C)) == m and is_trapezoid(C, k + 1, k, 1)
            lo, hi = rule(ty, a, k)
            for t in range(k + 1):
                assert sorted(i for j, i in C if j == 5 + t) == list(range(lo[t], hi[t]))
            # the wrong parity of a gives a set that is not a straight polyiamond
            assert not is_trapezoid(tile(ty, 5, a + 1, k), k + 1, k, 1)
print("tiles and rules (F2): correct for m = 3, 5, ..., 15; with the wrong parity of a they fail, as they must")

for R in range(1, 9):
    for L in range(1, 9):
        M = 2 * (L + R)
        U = [(j, i) for j in range(1, R + 1) for i in range(2 * j - 1, M)]
        assert len(U) == R * (R + 2 * L) and is_trapezoid(U, L + R, L, R)
        # position of the corners
        pts = {p for c in U for p in tri(*c)}
        assert {(0, 0), (2 * (L + R), 0), (R, R), (2 * (L + R) - R, R)} <= pts
        assert max(x + y for x, y in pts) == 2 * (L + R) and min(x - y for x, y in pts) == 0
print("U(M,...,M) = D(R,L): correct for R, L <= 8")

# barycentric description: an up cell of T_N is (a,b,c) with a+b+c = N-1, a down cell with a+b+c = N-2 (coordinates of the lower corner)
def tri_cells(N):
    return {(a, b, N - 1 - a - b) for a in range(N) for b in range(N - a)} | {(a, b, N - 2 - a - b) for a in range(N - 1) for b in range(N - 1 - a)}


for s in range(1, 12):
    T = tri_cells(3 * s)
    # {beta <= s, gamma >= s} and its two cyclic images; a cell lies in {beta <= s} iff its integer coordinate b is < s
    D1 = {c for c in T if c[1] < s and c[2] >= s}
    D2 = {(c[1], c[2], c[0]) for c in D1}
    D3 = {(c[1], c[2], c[0]) for c in D2}
    assert len(D1) == 3 * s * s and D1 | D2 | D3 == T and len(D1) + len(D2) + len(D3) == len(T)
    # D1 is the triangle of side 2s cut at beta = s: D(s,s)
    assert D1 == {(a, b, c + s) for (a, b, c) in tri_cells(2 * s) if b < s}
for N in range(2, 25):
    for L in range(1, N):
        T = tri_cells(N)
        corner = {c for c in T if c[2] >= N - L}
        assert len(corner) == L * L and len(T) - len(corner) == (N - L) * (N - L + 2 * L)
print("T_{3s} = three copies of D(s,s), T_N = T_L + D(N-L,L): correct (s <= 11, N <= 24)")

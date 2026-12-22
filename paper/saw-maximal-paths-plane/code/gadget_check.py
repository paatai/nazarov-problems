# Curated by Paata Ivanisvili
"""Tests of Lemma 4.1 (the path H with rooms) and of Lemma 6.5 (no bump and no free turn) of the paper.
Evidence only; the proofs do not use them."""
import itertools


def gadget(K):
    m = K // 2
    g = (K - 16) // 12
    unit = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (4, 1), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2),
            (8, 2), (9, 2), (10, 2), (10, 1), (9, 1), (8, 1), (8, 0), (9, 0), (10, 0), (11, 0)]
    H = [(6, y) for y in range(m, 7, -1)] + [(7, 8)]
    rooms = []
    for i in range(2 * g):
        y = 8 + 6 * i
        row = [(8 + 12 * k + u, y + v) for k in range(g) for u, v in unit] + [(8 + 12 * g, y)]
        for k in range(g):
            rooms.append(((8 + 12 * k + 3, y + 1), (2, 0), (4, 2), (1, 0), (5, 2), (8 + 12 * k, y)))
            rooms.append(((8 + 12 * k + 9, y + 1), (8, 2), (10, 0), (7, 2), (11, 0), (8 + 12 * k, y)))
        if i % 2:
            row.reverse()
        if i:
            x = row[0][0]
            H += [(x, y - 6 + t) for t in range(1, 6)]
        H += row
    y1 = 8 + 6 * (2 * g - 1)
    H += [(7, y1)] + [(6, y) for y in range(y1, m, -1)]
    return m, H, rooms


def check(K):
    m, H, rooms = gadget(K)
    S = set(H)
    assert len(S) == len(H) and all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(H, H[1:]))
    assert H[0] == (6, m) and H[-1] == (6, m + 1) and all(6 <= x <= K - 7 and 6 <= y <= K - 7 for x, y in H)
    used = set()
    for (cx, cy), d1, d2, w1, w2, (x0, y0) in rooms:
        N = {(cx + i, cy + j) for i in range(-2, 3) for j in range(-2, 3)}
        B = {(cx + i, cy + j) for i in range(-1, 2) for j in range(-1, 2)}
        d1, d2, w1, w2 = [(x0 + a, y0 + b) for a, b in (d1, d2, w1, w2)]
        assert not N & used and all(6 <= x <= K - 7 and 6 <= y <= K - 7 for x, y in N)
        used |= N
        assert S & N == B | {w1, w2} and {d1, d2} <= B and abs(d1[0] - d2[0]) == abs(d1[1] - d2[1]) == 2
        for w, d in ((w1, d1), (w2, d2)):
            assert [z for z in B if abs(z[0] - w[0]) + abs(z[1] - w[1]) == 1] == [d]
    return len(rooms), len(H)


def pinwheel():
    """all choices of the steps at the four neighbours of o=(0,0), where o does not belong to the path"""
    nb = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    orth = lambda X, Y: X[0] * Y[0] + X[1] * Y[1] == 0
    add = lambda X, Y: (X[0] + Y[0], X[1] + Y[1])
    count = 0
    for choice in itertools.product(range(4), repeat=4):
        steps, inside = set(), set()
        for X, c in zip(nb, choice):
            if c < 3:                     # X belongs to the path, and the step to neighbour number c is missing
                inside.add(X)
                other = [(2 * X[0], 2 * X[1])] + [add(X, Y) for Y in nb if orth(X, Y)]
                steps |= {(X, other[i]) for i in range(3) if i != c}
        bump = any(orth(X, Y) and (X, add(X, Y)) in steps and Y not in inside for X in nb for Y in nb)
        turn = any(orth(X, Y) and (X, add(X, Y)) in steps and (Y, add(X, Y)) in steps for X in nb for Y in nb)
        if not bump and not turn:
            count += 1
            assert len(inside) in (0, 4)
    return count


if __name__ == '__main__':
    for K in list(range(60, 420)) + [500, 777, 1000, 1500]:
        J, h = check(K)
        if K >= 200:
            assert J >= K * K / 50 and h >= K * K / 6
    print('K = 60..419, 500, 777, 1000, 1500: H is a path from e_1 to e_2 in D, rooms as claimed; J >= K^2/50 and |H| >= K^2/6 for K >= 200')
    print('Lemma 6.5: 256 cases, %d without bump and free turn at o; in these cases 0 or 4 neighbours of o belong to the path' % pinwheel())

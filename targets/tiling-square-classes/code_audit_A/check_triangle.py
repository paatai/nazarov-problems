# Curated by Paata Ivanisvili
"""
Hostile audit A: independent cell-by-cell check of complete triangles built from the certificates code_A/cert_m*.txt
(only the list of moves is taken from the constructor; geometry, lifting, assembly and checks are written anew).
A cell of the triangle of side N is (a,b,c) with a+b+c = N-1 (up) or N-2 (down); three rotations are the cyclic shifts.
usage: check_triangle.py cert ...
"""
import sys


def tilted(ty, r, a, m):
    j, i = r, a + (1 if ty in (2, 4) else 0)
    out = []
    for _ in range(m):
        out.append((j, i))
        if i % 2 == 0:
            j, i = j + 1, i + 1                      # through the horizontal side
        else:
            i += 1 if ty <= 2 else -1                # through the other side
    return out


def straight(T, m):
    for s in range(3):
        if len({c[s] for c in T}) == 1:
            u = (s + 1) % 3
            v = (s + 2) % 3
            tot = max(sum(c) for c in T)
            pos = sorted(2 * c[u] + (1 if sum(c) < tot else 0) for c in T)
            if pos == list(range(pos[0], pos[0] + m)):
                return True
    return False


def run(fn):
    L = [l.split() for l in open(fn) if l.strip() and l[0] in "0123456789"]
    m, R, c, n = map(int, L[0])
    mv = [(int(x), int(y)) for x, y in L[1:]]
    assert len(mv) == n and R % m == 0
    k = (m - 1) // 2
    # bring the constant c to 0: block moves with t = 2 on all blocks of m rows (M3 at the lower rows, then M4)
    while c % m:
        for b in range(0, R, m):
            mv += [(3, b + k + 1), (4, b + 1)]
        c += 2
    v = {j: 2 * j - 1 for j in range(1, R + 1)}
    tiles = []

    def hor(j, target):
        assert target >= v[j] and (target - v[j]) % m == 0
        while v[j] < target:
            tiles.append([(j, v[j] + s) for s in range(m)])
            v[j] += m
    for ty, r in mv:
        par = 1 if ty <= 2 else 0
        a = max(v[r + t] for t in range(k + 1)) - 2 * k - 2
        while True:                                  # smallest a of the right parity for which the tile can be placed
            if a % 2 == par:
                T = tilted(ty, r, a, m)
                first = {}
                for j, i in T:
                    first[j] = min(first.get(j, i), i)
                if all(first[r + t] >= v[r + t] and (first[r + t] - v[r + t]) % m == 0 for t in range(k + 1)):
                    break
            a += 1
            assert a < 10 ** 9
        for t in range(k + 1):
            hor(r + t, first[r + t])
        for j, i in sorted(T):
            assert i == v[j]
            v[j] += 1
        tiles.append(T)
    assert all(x % m == 0 for x in v.values())
    q = R                                            # D(q,q) with q a multiple of R; block number b has target 4q - 2bR
    while any(max(v.values()) > 4 * q - 2 * b * R for b in range(q // R)):
        q += R
    N = 3 * q
    seen = bytearray(2 * N * N)
    cnt = 0
    for b in range(q // R):
        T0 = [[(j + b * R, i + 2 * b * R) for j, i in T] for T in tiles]
        for j in range(1, R + 1):
            x = v[j] + 2 * b * R
            assert (4 * q - x) % m == 0
            while x < 4 * q:
                T0.append([(j + b * R, x + s) for s in range(m)])
                x += m
        for T in T0:
            C = []
            for j, i in T:
                t, e = divmod(i - (2 * j - 1), 2)     # e = 0: base on the long side (up), e = 1: down
                assert 0 <= t and i <= 4 * q - 1
                C.append((2 * q - 1 - e - (j - 1) - t, j - 1, q + t))
            assert straight(C, m)
            for _ in range(3):
                for a, bb, cc in C:
                    assert a >= 0 and bb >= 0 and cc >= 0
                    z = 2 * (a * N + bb) + (1 if a + bb + cc == N - 2 else 0)
                    assert a + bb + cc in (N - 1, N - 2) and not seen[z]
                    seen[z] = 1
                cnt += 1
                C = [(y, w, x) for x, y, w in C]
    assert cnt * m == N * N == sum(seen)
    print(f"{fn.split('/')[-1]}: m={m}, triangle of side {N}: {cnt} straight polyiamonds, every cell covered exactly once")


for f in sys.argv[1:]:
    run(f)

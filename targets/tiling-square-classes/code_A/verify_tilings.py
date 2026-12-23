# Curated by Paata Ivanisvili
"""
Exact check of explicit certificates for the row game, and of the tilings that they produce.
Integer arithmetic only.  Usage:  python3 verify_tilings.py cert_m5.txt [cert_m7.txt ...]

Certificate format: first line "m R c n", then n lines "type row" (type 1..4, row = first row of the move, rows 1..R).
The certificate is a sequence of moves M1..M4 that leads from (1,3,...,2R-1) mod m to (c,...,c).

What is checked
 1. every move is legal and the final vector is constant; if m | R the constant is then raised to 0 by block moves;
 2. the sequence is lifted to integers (horizontal tiles are inserted), copied to blocks of R rows, and gives a tiling of the
    trapezoid D(q,q), q = bR; three rotated copies give the triangle of side 3q;
 3. every tile is a straight polyiamond of m cells (three possible directions), and every cell of the triangle of side 3q is
    covered exactly once, no cell outside is covered.
"""
import sys
import numpy as np


def patterns(m):
    k = (m - 1) // 2
    fr = {1: [2 * t for t in range(k + 1)],
          2: [1] + [2 * t for t in range(1, k + 1)],
          3: [0] * (k + 1),
          4: [0] * k + [1]}
    to = {1: [2 * t + 2 for t in range(k)] + [2 * k + 1],
          2: [2 * t + 2 for t in range(k + 1)],
          3: [1] + [2] * k,
          4: [2] * (k + 1)}
    parity = {1: 1, 2: 1, 3: 0, 4: 0}      # required parity of the parameter a
    return k, fr, to, parity


def read_cert(fn):
    rows = [l.split() for l in open(fn) if l.strip() and not l.startswith('#') and not l.startswith('Curated')]
    m, R, c, n = map(int, rows[0])
    mv = [(int(a), int(b) - 1) for a, b in rows[1:]]
    assert len(mv) == n
    return m, R, c, mv


def play_mod(m, R, mv):
    k, fr, to, _ = patterns(m)
    w = [(2 * j + 1) % m for j in range(R)]
    for ty, r in mv:
        assert 0 <= r and r + k < R
        a = (w[r] - fr[ty][0]) % m
        assert all(w[r + t] == (a + fr[ty][t]) % m for t in range(k + 1)), "illegal move"
        for t in range(k + 1):
            w[r + t] = (a + to[ty][t]) % m
    return w


def add_block_moves(m, R, c, mv):
    """raise the constant vector c to 0 (needs m | R): M3 on the last k+1 rows, then M4 on the first k+1 rows of each block"""
    assert R % m == 0
    k = (m - 1) // 2
    out = list(mv)
    while c % m:
        for b in range(R // m):
            out.append((3, b * m + k))
            out.append((4, b * m))
        c += 2
    return out


def lift(m, R, mv):
    """integer lift; returns list of tiles, each a list of cells (row j=1..R, index i), and the final integer vector"""
    k, fr, to, parity = patterns(m)
    v = [2 * j + 1 for j in range(R)]
    tiles = []

    def horizontal(j, target):
        assert (target - v[j]) % m == 0 and target >= v[j]
        while v[j] < target:
            tiles.append([(j + 1, v[j] + s) for s in range(m)])
            v[j] += m

    for ty, r in mv:
        a0 = (v[r] - fr[ty][0]) % m
        # smallest admissible integer a = a0 mod m with the right parity and a + fr >= v on the k+1 rows
        need = max(v[r + t] - fr[ty][t] for t in range(k + 1))
        a = a0 + m * max(0, -(-(need - a0) // m))
        if a % 2 != parity[ty]:
            a += m
        for t in range(k + 1):
            horizontal(r + t, a + fr[ty][t])
        cells = []
        for t in range(k + 1):
            for i in range(v[r + t], a + to[ty][t]):
                cells.append((r + t + 1, i))
            v[r + t] = a + to[ty][t]
        assert len(cells) == m
        tiles.append(cells)
    return tiles, v


def cell_to_lattice(j, i):
    """cell (j,i) of the strip -> ('U',a,b): up triangle with vertices (a,b),(a+1,b),(a,b+1);
       ('D',a,b): down triangle with vertices (a,b),(a+1,b),(a+1,b-1); lattice basis (1,0),(1/2,sqrt3/2)"""
    if i % 2 == 0:
        return (0, i // 2, -j)
    return (1, (i - 1) // 2, -j + 1)


def straight(cells, m):
    """is this list of lattice cells a straight polyiamond with m cells?"""
    for direction in range(3):
        rows, pos = set(), []
        for t, a, b in cells:
            if direction == 0:      # horizontal rows
                rows.add(b if t == 0 else b - 1); pos.append(2 * a if t == 0 else 2 * a + 1)
            elif direction == 1:    # rows a = const
                rows.add(a); pos.append(2 * b if t == 0 else 2 * b - 1)
            else:                   # rows a+b = const
                rows.add(a + b); pos.append(2 * a if t == 0 else 2 * a + 1)
        if len(rows) == 1:
            pos.sort()
            if all(pos[s + 1] == pos[s] + 1 for s in range(m - 1)) and len(pos) == m:
                return True
    return False


def main(fn):
    m, R, c, mv = read_cert(fn)
    w = play_mod(m, R, mv)
    assert len(set(w)) == 1 and w[0] == c % m
    print("%s: m=%d R=%d, %d legal moves, final constant %d" % (fn, m, R, len(mv), w[0]))
    mv0 = add_block_moves(m, R, c, mv)
    assert set(play_mod(m, R, mv0)) == {0}
    tiles, v = lift(m, R, mv0)
    C = max(v)
    # block number b (0,1,..,B-1): rows shifted by bR, indices by 2bR; final entries must be 2*N0 = 4q with q = B R.
    B = 1
    while any(4 * B * R - 2 * b * R < C for b in range(B)):
        B += 1
    q = B * R
    print("  lift: %d tiles, max entry %d; blocks B=%d, q=%d, triangle side N=%d" % (len(tiles), C, B, q, 3 * q))
    N = 3 * q
    all_tiles = []
    for b in range(B):
        sh_r, sh_i = b * R, 2 * b * R
        for T in tiles:
            all_tiles.append([(j + sh_r, i + sh_i) for j, i in T])
        for j in range(R):
            x = v[j] + sh_i
            assert (4 * q - x) % m == 0 and x <= 4 * q
            while x < 4 * q:
                all_tiles.append([(j + 1 + sh_r, x + s) for s in range(m)])
                x += m
    cover = np.zeros((2, N + 2, N + 2), dtype=np.int16)
    ntiles = 0
    for T in all_tiles:
        L = [cell_to_lattice(j, i) for j, i in T]
        # rotate the strip by 180 degrees: (a,b) -> (2q-a,-b)
        L1 = [(1 - t, 2 * q - a - 1, -b) for t, a, b in L]
        for rot in range(3):
            if rot:
                L1 = [((0, b, N - a - b - 1) if t == 0 else (1, b - 1, N - a - b)) for t, a, b in L1]
            assert straight(L1, m)
            ntiles += 1
            for t, a, b in L1:
                assert a >= 0 and b >= 0
                cover[t, a, b] += 1
    # the cells of the triangle a,b>=0, a+b<=N
    A, Bm = np.meshgrid(np.arange(N + 2), np.arange(N + 2), indexing='ij')
    inside_up = (A + Bm <= N - 1)
    inside_down = (Bm >= 1) & (A + Bm <= N - 1)
    assert (cover[0] == inside_up).all() and (cover[1] == inside_down).all()
    assert ntiles * m == N * N
    print("  OK: the triangle of side %d is tiled by %d straight %d-iamonds (each cell covered exactly once)" % (N, ntiles, m))


if __name__ == "__main__":
    for fn in sys.argv[1:]:
        main(fn)

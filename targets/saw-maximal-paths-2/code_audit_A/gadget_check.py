# Curated by Paata Ivanisvili
# Hostile audit A of saw-maximal-paths-2: the path H of Section 6.1, built from the text, and the properties used in Section 6.
CORE = [(0,0),(0,1),(0,2),(1,2),(1,1),(1,0),(1,-1),(0,-1),(0,-2),(1,-2),(2,-2),(2,-1),(2,0),(2,1),(2,2),(3,2),(4,2),(4,1),(3,1),(3,0),(3,-1),(3,-2),(4,-2),(4,-1),(4,0)]
assert len(set(CORE)) == 25 and set(CORE) == {(x, y) for x in range(5) for y in range(-2, 3)}
assert all(abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1 for a, b in zip(CORE, CORE[1:]))
mirror = [(x, -y) for x, y in CORE]
assert mirror[0] == CORE[0] and mirror[-1] == CORE[-1] and set(mirror) == set(CORE) and mirror != CORE


def seg(a, b):
    """sites of the straight segment from a to b, without a"""
    dx, dy = (b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1])
    out = []
    while a != b:
        a = (a[0] + dx, a[1] + dy)
        out.append(a)
    return out


def build(K):
    m, m1 = K // 2, (K - 30) // 8
    m2 = int((K / 2 - 20) // 16)
    xr = 12 + 8 * m1
    H, blocks = [(7, m)], []

    def row(y, right):
        pts = [(12, y)]
        for i in range(m1):
            x0 = 14 + 8 * i
            pts += seg(pts[-1], (x0, y)) + [(x0 + u, y + v) for u, v in CORE[1:]]
            blocks.append((x0, y))
        pts += seg(pts[-1], (xr, y))
        return pts if right else pts[::-1]

    H += seg(H[-1], (7, 12)) + seg((7, 12), (12, 12))[:-1]
    for part, base in enumerate((12, m + 6)):
        for j in range(2 * m2):
            y = base + 8 * j
            r = row(y, j % 2 == 0)
            if abs(H[-1][0] - r[0][0]) + abs(H[-1][1] - r[0][1]) != 1:
                H += seg(H[-1], r[0])[:-1]
            H += r
    top = H[-1][1]
    H += seg(H[-1], (7, top)) + seg((7, top), (7, m + 1))
    return H, blocks, m1, m2


first = None
for K in list(range(80, 420)) + [500, 777, 1000]:
    H, blocks, m1, m2 = build(K)
    m = K // 2
    S = set(H)
    ok = len(S) == len(H) and all(abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1 for a, b in zip(H, H[1:]))
    ok &= H[0] == (7, m) and H[-1] == (7, m + 1) and all(7 <= x <= K - 8 and 7 <= y <= K - 8 for x, y in H)
    seen = set()
    for x0, y in blocks:
        N = {(x, yy) for x in range(x0 - 1, x0 + 6) for yy in range(y - 3, y + 4)}
        B = {(x, yy) for x in range(x0, x0 + 5) for yy in range(y - 2, y + 3)}
        ok &= not (N & seen) and all(7 <= x <= K - 8 and 7 <= yy <= K - 8 for x, yy in N)
        ok &= (S & N) == B | {(x0 - 1, y), (x0 + 5, y)}
        seen |= N
    ok &= len(blocks) == 4 * m1 * m2
    good = ok and len(blocks) >= K * K / 100 and len(H) >= 25 * len(blocks) and len(H) >= K * K / 4
    if not ok:
        print("PROBLEM", K)
    if good and first is None:
        first = K
    if K in (100, 200, 300, 419, 1000):
        print(f"K = {K}: |H| = {len(H)} = {len(H)/K**2:.3f} K^2, J = {len(blocks)} = {len(blocks)/K**2:.4f} K^2, structure correct: {ok}")
    last_bad = K if not good else (last_bad if 'last_bad' in dir() else None)
print("all bounds of 6.1 hold for the first time at K =", first, "; last tested K for which one of them fails:", last_bad)

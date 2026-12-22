# Curated by Paata Ivanisvili
# Hostile audit A of saw-maximal-paths-2, part 2: finite checks.
# 1. Lemma 3.1 on random dense self-avoiding paths in a box with a few closed sites.
# 2. The rooms and the layout of the gadget in Lemma 6.1.
# 3. Lemma 4.2 (adjusters): the lengths, for smaller squares by explicit construction.
# 4. Section 5.3: the domains R(Q') on the level of blocks.
import random
random.seed(7)
D4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def add(a, b): return (a[0] + b[0], a[1] + b[1])
def is_path(P): return len(set(P)) == len(P) and all(abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1 for a, b in zip(P, P[1:]))


# ---------------------------------------------------------------- 1
def dense_path(A, q, moves):
    op = {(x, y): random.random() > q for x in range(A) for y in range(A)}
    s = [random.choice([z for z in op if op[z]])]
    at = {s[0]: 0}
    for _ in range(moves):
        if random.random() < 0.002:
            s.reverse(); at = {z: i for i, z in enumerate(s)}
        c = add(s[-1], random.choice(D4))
        if not op.get(c, False):
            continue
        if c not in at:
            at[c] = len(s); s.append(c)
        else:
            j = at[c]
            s[j+1:] = s[j+1:][::-1]
            for i in range(j + 1, len(s)):
                at[s[i]] = i
    return op, s


def supports(op, s):
    """union of the supports of bumps and free turns"""
    S, U = set(s), set()
    free = lambda z: op.get(z, False) and z not in S
    nb = nt = 0
    for u, v in zip(s, s[1:]):
        d = (v[0]-u[0], v[1]-u[1])
        for e in ((d[1], d[0]), (-d[1], -d[0])):
            if free(add(u, e)) and free(add(v, e)):
                U |= {u, v, add(u, e), add(v, e)}; nb += 1
    for a, y, b in zip(s, s[1:], s[2:]):
        z = (a[0] + b[0] - y[0], a[1] + b[1] - y[1])
        if z != y and a[0] != b[0] and a[1] != b[1] and free(z):
            U |= {a, y, b, z}; nt += 1
    return U, nb, nt


def fill(op, s, rounds):
    """insert bumps greedily: gives paths with few bumps"""
    S = set(s)
    for _ in range(rounds):
        i = random.randrange(len(s) - 1)
        u, v = s[i], s[i+1]
        d = (v[0]-u[0], v[1]-u[1])
        for e in ((d[1], d[0]), (-d[1], -d[0])):
            a, b = add(u, e), add(v, e)
            if op.get(a) and op.get(b) and a not in S and b not in S:
                s[i+1:i+1] = [a, b]; S |= {a, b}
                break
    return s


tested = holes = viol = 0
for t in range(60):
    A = random.randint(14, 30)
    op, s = dense_path(A, random.choice([0, 0.01, 0.04, 0.08]), random.randint(3, 25) * A * A)
    s = fill(op, s, 20 * A * A)
    U, nb, nt = supports(op, s)
    S, ends = set(s), {s[0], s[-1]}
    for o in op:
        if not op[o] or o in S or o in U:
            continue
        N = [add(o, d) for d in D4]
        if not all(op.get(z, False) for z in N):
            continue
        if any(z in ends for z in N) or any(add(z, d) in ends for z in N for d in D4):
            continue
        c = sum(z in S for z in N)
        if c:
            tested += 1
            holes += c == 4
            viol += c != 4
print(f"1. Lemma 3.1: {tested} sites tested, {holes} vacancies with four neighbours on the path, violations {viol}")


# ---------------------------------------------------------------- 2
def room(m1):
    j = (m1 - 1) // 4
    assert m1 == 4*j + 1
    P = [(0, y) for y in range(0, 2*j + 1)] + [(1, y) for y in range(2*j, -1, -1)]
    for k in range(1, 2*j + 1):
        P += [(1, -k), (0, -k)] if k % 2 else [(0, -k), (1, -k)]
    up = True
    for x in range(2, m1 - 2):
        P += [(x, y) for y in (range(-2*j, 2*j + 1) if up else range(2*j, -2*j - 1, -1))]
        up = not up
    for i, k in enumerate(range(2*j, 0, -1)):
        P += [(m1-2, k), (m1-1, k)] if i % 2 == 0 else [(m1-1, k), (m1-2, k)]
    P += [(m1-2, y) for y in range(0, -2*j - 1, -1)] + [(m1-1, y) for y in range(-2*j, 1)]
    return P


for m1 in (5, 9, 13, 17, 41, 81):
    P = room(m1)
    j = (m1 - 1)//4
    assert is_path(P) and P[0] == (0, 0) and P[-1] == (m1 - 1, 0) and set(P) == {(x, y) for x in range(m1) for y in range(-2*j, 2*j + 1)}
    M = [(x, -y) for x, y in P]
    assert M != P and set(M) == set(P) and M[0] == P[0] and M[-1] == P[-1]
print("2a. rooms of side 5, 9, 13, 17, 41, 81: Hamiltonian paths between the middles of the two sides, different from the mirror image")


def seg(a, b):
    dx, dy = (b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1])
    out = []
    while a != b:
        a = (a[0] + dx, a[1] + dy); out.append(a)
    return out


def layout(K, m1):
    """D' = {7..K-8}^2; rows of rooms with walls of thickness 1; lower half left to right first, then the upper half; back along x = 7"""
    m, j = K//2, (m1 - 1)//4
    lo, hi = 7, K - 8
    R = room(m1)
    x0 = lo + 2                      # wall between the column x = 7 and the corridor x = 9
    nroom = (hi - x0 - 1) // (m1 + 1) - 0
    while x0 + 1 + nroom*(m1 + 1) + 1 > hi: nroom -= 1
    xr = x0 + 1 + nroom*(m1 + 1) + 1   # right corridor
    h = 2*j
    def rows(y0, y1):
        r = []
        y = y0 + h
        while y + h <= y1:
            r.append(y); y += m1 + 1
        return r[:len(r)//2*2]
    low, up = rows(lo + 1, m - 2), rows(m + 3, hi - 1)
    H = [(lo, m)]; rooms = []
    def row(y, right):
        P = [(x0, y), (x0 + 1, y)]
        for i in range(nroom):
            xs = x0 + 2 + i*(m1 + 1)
            P += [(xs + u, y + v) for u, v in R] + [(xs + m1, y)]
            rooms.append((xs, y))
        P += [(xr, y)] if P[-1] != (xr, y) else []
        return P if right else P[::-1]
    def go(b):
        H.extend(seg(H[-1], b))
    go((lo, low[0])); go((x0 - 1, low[0]))
    first = True
    for part in (low, up):
        for i, y in enumerate(part):
            P = row(y, i % 2 == 0)
            if abs(P[0][0]-H[-1][0]) + abs(P[0][1]-H[-1][1]) != 1:
                H.extend(seg(H[-1], P[0])[:-1])
            H.extend(P)
    go((lo, H[-1][1])); go((lo, m + 1))
    return H, rooms, R


for m1, K in ((5, 60), (5, 151), (9, 200), (13, 301), (41, 700)):
    H, rooms, R = layout(K, m1)
    S = set(H)
    j = (m1 - 1)//4
    ok = is_path(H) and H[0] == (7, K//2) and H[-1] == (7, K//2 + 1) and all(7 <= x <= K-8 and 7 <= y <= K-8 for x, y in H)
    for xs, y in rooms:
        C = {(xs + u, y + v) for u, v in R}
        doors = {(xs - 1, y), (xs + m1, y)}
        N = {add(z, d) for z in C for d in D4} - C
        ok &= C <= S and (N & S) == doors
        for d in doors:
            ok &= sum(add(d, e) in S for e in D4) == 2
    print(f"2b. K_0 = {K}, m_1 = {m1}: J = {len(rooms)}, |H| = {len(H)} = {len(H)/K**2:.3f} K_0^2, doors with exactly two open neighbours, rooms closed otherwise: {ok}")

# ---------------------------------------------------------------- 3
for side in (40, 60):
    lo, hi, m = 6, side - 7, side//2
    xs = list(range(lo + 2, hi - 1, 2))
    up, dn = hi - (m + 1), m - lo
    base = 2*(hi - lo + 1)
    lengths = {base + 2*k for k in range(len(xs)*(up + dn) + 1)}
    # explicit paths for random heights
    for _ in range(200):
        a = {x: random.randint(0, up) for x in xs}; b = {x: random.randint(0, dn) for x in xs}
        P = []
        x = lo
        while x <= hi:
            if x in b and b[x]:
                P += [(x, m - t) for t in range(b[x] + 1)] + [(x + 1, m - t) for t in range(b[x], -1, -1)]; x += 2
            else:
                P.append((x, m)); x += 1
        x = hi
        while x >= lo:
            if x - 1 in a and a[x-1]:
                P += [(x, m + 1 + t) for t in range(a[x-1] + 1)] + [(x - 1, m + 1 + t) for t in range(a[x-1], -1, -1)]; x -= 2
            else:
                P.append((x, m + 1)); x -= 1
        assert is_path(P) and P[0] == (lo, m) and P[-1] == (lo, m + 1) and len(P) == base + 2*sum(a.values()) + 2*sum(b.values())
        assert all(lo <= z[0] <= hi and lo <= z[1] <= hi for z in P)
n = len(range(8, 987, 2))
print(f"3. Lemma 4.2: fingers correct for sides 40, 60; side 1000: {n} positions, heights 492 and 494, lengths 1976 to {1976 + 2*n*(492 + 494)}")


# ---------------------------------------------------------------- 4
def comps(S, nbs):
    S, out = set(S), []
    while S:
        a = S.pop(); C = {a}; q = [a]
        while q:
            z = q.pop()
            for d in nbs:
                y = add(z, d)
                if y in S:
                    S.remove(y); C.add(y); q.append(y)
        out.append(C)
    return out


D8 = D4 + [(1, 1), (1, -1), (-1, 1), (-1, -1)]
cnt = 0
for t in range(300):
    w = random.randint(6, 10); n = 10*w + random.randint(4, 12)      # blocks
    Q = {(x, y) for x in range(n) for y in range(n)}
    bad = {z for z in Q if random.random() < random.choice([0.02, 0.06, 0.1])}
    for C in comps(bad, D8):                                          # remove clusters of diameter > w/2
        if max(max(z[0] for z in C) - min(z[0] for z in C), max(z[1] for z in C) - min(z[1] for z in C)) + 1 > w/2:
            bad -= C
    doms = []
    for sh in (0, 3*w):
        Q1 = {z for z in Q if min(z[0], z[1], n-1-z[0], n-1-z[1]) >= sh}
        b1 = [C for C in comps(bad & Q1, D8)]
        X = set().union(*[C for C in b1 if any(min(z[0], z[1], n-1-z[0], n-1-z[1]) == sh for z in C)] or [set()])
        core = {z for z in Q1 if min(z[0], z[1], n-1-z[0], n-1-z[1]) >= sh + w}
        R0 = next(C for C in comps(Q1 - X, D4) if core & C)
        assert core <= R0
        frame = {(x, y) for x in range(-1, n+1) for y in range(-1, n+1)} - R0
        inf = next(C for C in comps(frame, D4) if (-1, -1) in C)
        R = {(x, y) for x in range(n) for y in range(n)} - inf
        assert core <= R <= Q1 and len(comps(R, D4)) == 1
        for z in R:                                                   # blocks with a side on the boundary are good
            if any(add(z, d) not in R for d in D4):
                assert z in R0 and z not in bad
        doms.append((R, R0))
    R, R1 = doms[0][0], doms[1][0]
    # path of good blocks from the left side to the column 5w in the middle strip
    h = n//2 - w//2
    strip = {(x, y) for x in range(5*w + 1) for y in range(h, h + w)} - bad
    C = next((C for C in comps(strip, D4) if min(z[0] for z in C) == 0 and max(z[0] for z in C) == 5*w), None)
    assert C is not None
    ring = [z for z in C if z in R and z not in R1]
    good = [c for c in comps(ring, D4) if any(add(z, d) not in R for z in c for d in D4) and any(add(z, d) in R1 for z in c for d in D4)]
    assert good
    cnt += 1
print(f"4. Section 5.3 on the level of blocks: {cnt} random configurations: R, R' connected with connected complement, boundary blocks good, good blocks join R' with the complement of R")

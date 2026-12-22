# Curated by Paata Ivanisvili
# The construction of Section 6 (Statement K3) on critical site percolation (evidence only).
# p = 0.592746 (numerical value of p_c). In a box of side L a long open path s from the left to the right side is taken (the path in a depth first
# search with random order, so it is long and winds through its cluster). For random points xi_0 with rho <= dist(xi_0,s) < rho+1 the component of
# {dist(.,s) >= r0} in the window of radius 5 rho around xi_0 is taken, and its contacts y=s_m are collected (nearest sites of s to points xi with r0 <= dist(xi,s) < r0+1). For neighbouring contacts m < m' along s the set
#      U0 = (K2 path for y, sign -) u (the region) u (K2 path for y', sign +)
# is formed, and condition (a) of a place is checked directly for U0 (then it holds for every subset that contains c and c'):
# all sites of s with a neighbour in U0 lie in the segment s_i..s_j, and s_i, s_j have one. A place exists if the region contains a square of side l with
# l^2/10 >= j-i (6.1). r0 = 10 in place of 100, because the boxes are small.
import numpy as np, random, sys
from scipy import ndimage as nd
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; L = int(sys.argv[2]) if len(sys.argv) > 2 else 1500; rho = int(sys.argv[3]) if len(sys.argv) > 3 else 40
rng = np.random.default_rng(seed); random.seed(seed); r0 = 10; p = 0.592746
N4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def long_path():
    while True:
        o = rng.random((L, L)) < p; lab, k = nd.label(o); common = set(lab[0][lab[0] > 0]) & set(lab[-1][lab[-1] > 0])
        if not common: continue
        c = max(common, key=lambda q: (lab == q).sum()); op = lab == c; seen = np.zeros((L, L), bool); starts = [(0, j) for j in range(L) if op[0, j]]; st = [random.choice(starts)]; seen[st[0]] = True; it = [random.sample(N4, 4)]
        while st:
            x = st[-1]
            if x[0] == L - 1: return o, st
            while it[-1]:
                d = it[-1].pop(); y = (x[0] + d[0], x[1] + d[1])
                if 0 <= y[0] < L and 0 <= y[1] < L and op[y] and not seen[y]: seen[y] = True; st.append(y); it.append(random.sample(N4, 4)); break
            else: st.pop(); it.pop()

def k2path(s, pos, xi, y, sign):
    m = pos[y]; ux, uy = xi[0] - y[0], xi[1] - y[1]; sx = 1 if ux >= 0 else -1; sy = 1 if uy >= 0 else -1; swap = abs(ux) > abs(uy); u1, u2 = sorted((abs(ux), abs(uy)))
    def back(a, b):
        if swap: a, b = b, a
        return (y[0] + sx * a, y[1] + sy * b)
    path = [(0, t) for t in range(1, u2 + 1)] + [(j, u2) for j in range(1, u1 + 1)]
    if u2 - u1 <= 1 and sign != (1 if s[m + 1] == back(-1, 0) else -1): path = [(t, 0) for t in range(1, u1 + 1)] + [(u1, j) for j in range(1, u2 + 1)]
    return [back(*z) for z in path]

tot = good = 0; gaps = []; ncont = []
for rep in range(int(sys.argv[4]) if len(sys.argv) > 4 else 4):
    o, s = long_path(); pos = {x: i for i, x in enumerate(s)}; mask = np.ones((L, L), bool)
    for x in s: mask[x] = False
    dist, ind = nd.distance_transform_edt(mask, return_indices=True); w = 5 * rho
    cand = np.argwhere((dist >= rho) & (dist < rho + 1)); cand = cand[((cand > 8 * rho) & (cand < L - 8 * rho)).all(1)]; rng.shuffle(cand)
    for xa, xb in cand[:60]:                                     # discs of radius >= rho that touch s, with the window of radius 5 rho
        sl = (slice(xa - w, xa + w + 1), slice(xb - w, xb + w + 1)); D = dist[sl]; reg, k = nd.label(D >= r0); R = reg == reg[w, w]; tot += 1; con = {}
        for a, b in np.argwhere(R & (D < r0 + 1)):
            a, b = int(a + xa - w), int(b + xb - w); con.setdefault(pos[(int(ind[0, a, b]), int(ind[1, a, b]))], (a, b))
        ms = sorted(con); ncont.append(len(ms)); side = rho * 2 ** .5; best = None
        for m, m1 in sorted(zip(ms, ms[1:]), key=lambda t: t[1] - t[0]):
            if m1 - m > side ** 2 / 10 - 4: break
            if m < 4 or m1 > len(s) - 5 or abs(con[m][0] - con[m1][0]) + abs(con[m][1] - con[m1][1]) < 4 * r0: continue        # contacts at some distance, as in 6.4
            P, P1 = k2path(s, pos, con[m], s[m], -1), k2path(s, pos, con[m1], s[m1], 1); extra = set(P) | set(P1)
            assert not any(x in pos for x in extra)
            touch = {}                                           # sites of s with a neighbour in the two K2 paths; the region itself has distance >= r0 from s
            for name, Q in ((0, P), (1, P1)):
                for x in Q:
                    for d in N4:
                        z = (x[0] + d[0], x[1] + d[1])
                        if z in pos: touch.setdefault(pos[z], set()).add(name)
            assert all(t in (m, m - 2) if n == {0} else t in (m1, m1 + 2) and n == {1} for t, n in touch.items()), "contacts"
            assert m in touch and m1 in touch; best = max(touch) - min(touch); break
        if best: good += 1; gaps.append(best)
    print(f"box {L}, path {rep + 1}: {len(s)} sites; discs of radius >= {rho} that touch s so far: {tot}, with a place in the window: {good}", flush=True)
print(f"contacts in a window: median {int(np.median(ncont))}, minimum {min(ncont)}; j-i for the places: median {int(np.median(gaps))}, maximum {max(gaps)}; allowed (square in the disc) {int(2 * rho ** 2 / 10)}")

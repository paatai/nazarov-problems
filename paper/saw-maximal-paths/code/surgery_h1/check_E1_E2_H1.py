"""Independent brute-force re-verification of Examples E1, E2 (constructor_A.md section 4) and of the
audit counterexample H1 to hypothesis (ML-B) (constructor_A.md section 6), d = 2, weights in {0,1}.

Run: python3 check_E1_E2_H1.py
"""
import numpy as np
from saw_tools import Grid, enumerate_saws, turns, box, is_saw


def analyse(name, n, ones, pi, extra=(), grid_half=None):
    g = Grid(grid_half or n + 6)
    P = enumerate_saws(n, g)
    w = np.zeros(g.L * g.L, dtype=np.int64)
    for z in ones:
        w[g.idx(*z)] = 1
    W = w[P].sum(1)
    M = W.max()
    mx = P[W == M]
    key = lambda p: tuple(g.idx(*z) for z in p)
    mxset = {tuple(r) for r in mx}
    print(f"{name}: #SAW_{n} = {len(P)}, M_{n} = {M}, |Pi_max| = {len(mx)}, pi in Pi_max: {key(pi) in mxset}")
    for label, p in extra:
        assert is_saw(p) and len(p) == n + 1 and p[0] == (0, 0), label
        print(f"    {label}: weight {sum(1 for z in p if z in ones)}, in Pi_max: {key(p) in mxset}")
    return g, P, W, mx, mxset


def neutralise(ones, pi, k, R):
    """Phi^N at the turn y = pi[k] with box B_R(y): y,y* -> 0, corridor (pi cap B minus y) -> 1, rest of B -> 0."""
    y = pi[k]
    ys = (pi[k - 1][0] + pi[k + 1][0] - y[0], pi[k - 1][1] + pi[k + 1][1] - y[1])
    B = box(y, R)
    new = set(z for z in ones if z not in B)
    for z in B:
        if z in pi and z != y:
            new.add(z)
    return new, y, ys, B


# ---------------- E1 ----------------
n = 8
pi = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2)]
ones = set(pi[:7])
analyse("E1 omega ", n, ones, pi)
y, ys = (3, 0), (2, 1)
B = box(y, 1)
ones_D = set(z for z in ones if z not in B) | {z for z in B if z in pi or z == ys}   # DKNPS surgery
sigma = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2)]
analyse("E1 omega'", n, ones_D, pi, [("pi", pi), ("sigma", sigma)])

# ---------------- E2 ----------------
n = 10
pi = [(0, 0), (1, 0), (2, 0), (3, 0)] + [(3, j) for j in range(1, 8)]
ones = {(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)}
g, P, W, mx, mxset = analyse("E2 omega ", n, ones, pi)
yidx = g.idx(3, 0)
print("    every omega-maximal walk visits y:", bool(np.all(np.any(mx == yidx, axis=1))))
ones_N, y, ys, B = neutralise(ones, pi, 3, 1)
assert ys == (2, 1)
switch = [ys if z == y else z for z in pi]
sigma = [(0, 0), (1, 0), (2, 0), (2, -1), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3)]
g, P2, W2, mx2, mxset2 = analyse("E2 omega'", n, ones_N, pi, [("pi", pi), ("pi^y", switch), ("sigma", sigma)])
iy, iys = g.idx(*y), g.idx(*ys)
avoid = [r for r in mx2 if iy not in r and iys not in r]
print("    omega'-maximal walks avoiding y and y*:", len(avoid), [g.xy(i) for i in avoid[0]] if avoid else None)
# S11 for that walk: replace the sub-path between pi_2=(2,0) and pi_4=(3,1) by (2,0),(3,0),(3,1), append 2s steps.
s = [g.xy(i) for i in avoid[0]]
a, b = s.index((2, 0)), s.index((3, 1))
base = s[:a + 1] + [(3, 0)] + s[b:]
s2 = (b - a - 2) // 2
print(f"    S11: |P| = {b - a} = 2+2s with s = {s2}; base walk has {len(base) - 1} steps")
print("    S11 sigma-tilde = base + continuation is pi itself:", base + pi[len(base):] == pi)

# ---------------- H1: counterexample to (ML-B), R = 2, 3, 4 ----------------
# pi: a steps along +e1, R steps along -e2 (reaching y = (a,-R) = pi_k, k = a+R), then -e1 to the end.
# sigma: the same first a steps, then +e2 to the end (sigma leaves B_R(y) at once: rows >= 1 are outside).
# omega = 1 on pi and on sigma, except u = (a-1, 0) (shared by pi and sigma, inside B_R(y)); 0 elsewhere.
for R in (2, 3, 4):
    a = 3
    n = a + 2 * R + 1
    pi = [(i, 0) for i in range(a + 1)] + [(a, -j) for j in range(1, R + 1)]
    while len(pi) < n + 1:
        pi.append((pi[-1][0] - 1, -R))
    sigma = [(i, 0) for i in range(a + 1)] + [(a, j) for j in range(1, n - a + 1)]
    k = a + R
    u = (a - 1, 0)
    ones = (set(pi) | set(sigma)) - {u}
    ystar = (a - 1, -R + 1)
    print(f"\nH1 (R = {R}): n = {n}, y = pi_{k} = {pi[k]}, y* = {ystar}, u = {u}")
    tl = {t[0]: t for t in turns(pi)}
    assert tl[k][3] and tl[k][2] == ystar, "y must be a free turn with this y*"
    B = box(pi[k], R)
    strand = [i for i, z in enumerate(pi) if z in B]
    clean = strand == list(range(strand[0], strand[-1] + 1)) and R < k < n - R
    gy = sum(1 - (z in ones) for z in pi if z in B and z != pi[k])
    print(f"    R-clean: {clean} (strand pi_{strand[0]}..pi_{strand[-1]}), g_y = {gy} >= omega_y = 1 > omega_y* = "
          f"{int(ystar in ones)}; sigma meets B only in {[z for z in sigma if z in B]}")
    analyse("    omega ", n, ones, pi, [("pi", pi), ("sigma", sigma)])
    ones_N, y, ys, Bn = neutralise(ones, pi, k, R)
    analyse("    omega'", n, ones_N, pi, [("pi", pi), ("sigma", sigma)])

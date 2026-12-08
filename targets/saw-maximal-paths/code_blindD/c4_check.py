"""Brute-force checks for C4 (evidence only).

Test A: staircase with k consecutive switches whose supports are taken to be only {pi_j, pi_j^*}
        (the "minimal" convention of Section 1.3); open set = pi plus the switch sites.
Test B: random open SAWs with randomly opened extra sites; moves with the support convention of
        Section 1.1 chosen greedily; check N_n >= 2^{min(k, floor(n/4))}.
Test C: random walks W built from a straight line with bumps (U-turns); check C4(b).
"""
import random
import sys
from math import comb

sys.setrecursionlimit(10000)
E = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def count_saws(open_set, n, start=(0, 0)):
    if start not in open_set:
        return 0
    visited = {start}
    cnt = 0

    def dfs(x, steps):
        nonlocal cnt
        if steps == n:
            cnt += 1
            return
        for dx, dy in E:
            y = (x[0] + dx, x[1] + dy)
            if y in open_set and y not in visited:
                visited.add(y)
                dfs(y, steps + 1)
                visited.remove(y)

    dfs(start, 0)
    return cnt


def is_turn(pi, j):
    a, b, c = pi[j - 1], pi[j], pi[j + 1]
    u = (b[0] - a[0], b[1] - a[1])
    v = (c[0] - b[0], c[1] - b[1])
    return u[0] * v[0] + u[1] * v[1] == 0


def star(pi, j):
    a, b, c = pi[j - 1], pi[j], pi[j + 1]
    return (a[0] + c[0] - b[0], a[1] + c[1] - b[1])


def test_A():
    print("Test A: staircase, minimal switch supports {pi_j, pi_j^*}")
    for r in range(1, 6):
        stair = [(0, 0)]
        for t in range(2 * r):
            x, y = stair[-1]
            stair.append((x + 1, y) if t % 2 == 0 else (x, y + 1))
        k = 2 * r - 1
        n = max(4 * k, 4 * r + 2)
        pi = list(stair)
        while len(pi) < n + 1:
            x, y = pi[-1]
            pi.append((x, y + 1))
        stars = [star(pi, j) for j in range(1, 2 * r)]
        assert all(is_turn(pi, j) for j in range(1, 2 * r))
        assert len(set(stars)) == len(stars) and not (set(stars) & set(pi))
        assert 2 * r - 1 <= n // 2
        open_set = set(pi) | set(stars)
        N = count_saws(open_set, n)
        bound = 2 ** min(k, n // 4)
        print(f"  r={r} k={k} n={n}  N_n={N}  2^min(k,n/4)={bound}  {'OK' if N >= bound else 'VIOLATED'}")


def random_saw(n, rng, tries=1000):
    for _ in range(tries):
        pi = [(0, 0)]
        seen = {(0, 0)}
        ok = True
        for _ in range(n):
            x = pi[-1]
            cand = [(x[0] + dx, x[1] + dy) for dx, dy in E if (x[0] + dx, x[1] + dy) not in seen]
            if not cand:
                ok = False
                break
            y = rng.choice(cand)
            pi.append(y)
            seen.add(y)
        if ok:
            return pi
    return None


def greedy_moves(pi, open_set, n):
    """Moves with supports in {pi_0..pi_{n//2}} U (off pi), pairwise disjoint (Section 1.1 convention)."""
    onpi = set(pi)
    moves = []
    used = set()
    half = n // 2
    i = 0
    while i <= half:
        found = False
        # switch at j = i+1: path part {i, i+1, i+2}
        j = i + 1
        if j + 1 <= half and is_turn(pi, j):
            s = star(pi, j)
            if s in open_set and s not in onpi and s not in used:
                supp = {pi[j - 1], pi[j], pi[j + 1], s}
                if not (supp & used):
                    moves.append(("switch", j))
                    used |= supp
                    i = j + 2
                    found = True
        if not found and i + 1 <= half:
            a, b = pi[i], pi[i + 1]
            d = (b[0] - a[0], b[1] - a[1])
            for w in [(-d[1], d[0]), (d[1], -d[0])]:
                ap = (a[0] + w[0], a[1] + w[1])
                bp = (b[0] + w[0], b[1] + w[1])
                if ap in open_set and bp in open_set and ap not in onpi and bp not in onpi:
                    supp = {a, b, ap, bp}
                    if not (supp & used):
                        moves.append(("bump", i))
                        used |= supp
                        i = i + 2
                        found = True
                        break
        if not found:
            i += 1
    return moves


def test_B(trials=300, seed=1):
    print("Test B: random SAW + random extra open sites, Section 1.1 convention")
    rng = random.Random(seed)
    worst = None
    viol = 0
    for _ in range(trials):
        n = rng.randint(8, 16)
        pi = random_saw(n, rng)
        if pi is None:
            continue
        box = [(x, y) for x in range(-n, n + 1) for y in range(-n, n + 1)]
        dens = rng.choice([0.05, 0.1, 0.2])
        open_set = set(pi) | {z for z in box if rng.random() < dens and abs(z[0]) + abs(z[1]) <= n}
        moves = greedy_moves(pi, open_set, n)
        k = len(moves)
        N = count_saws(open_set, n)
        bound = 2 ** min(k, n // 4)
        ratio = N / bound
        if N < bound:
            viol += 1
        if worst is None or ratio < worst[0]:
            worst = (ratio, n, k, N)
    print(f"  violations: {viol}; smallest N_n / 2^min(k,n/4) = {worst[0]:.3f} (n={worst[1]}, k={worst[2]}, N_n={worst[3]})")


def test_C(trials=200, seed=2):
    print("Test C: C4(b) on straight lines with bumps (U-turns) + random extra open sites")
    rng = random.Random(seed)
    viol = 0
    worst = None
    for _ in range(trials):
        n = rng.randint(8, 14)
        # base: straight line to the right; insert bumps upward at chosen edges -> U-turns
        L0 = n + rng.randint(0, 6)
        bump_edges = sorted(rng.sample(range(0, L0), rng.randint(1, max(1, L0 // 3))))
        # keep edges spaced >= 2 apart so U-turn indices are spaced >= 3 in W
        sel = []
        for e in bump_edges:
            if not sel or e >= sel[-1] + 2:
                sel.append(e)
        W = [(0, 0)]
        for e in range(L0):
            x, y = W[-1]
            if e in sel:
                W += [(x, 1), (x + 1, 1), (x + 1, 0)]
            else:
                W.append((x + 1, 0))
        L = len(W) - 1
        uturns = [i for i in range(L - 2) if abs(W[i][0] - W[i + 3][0]) + abs(W[i][1] - W[i + 3][1]) == 1]
        # greedy spacing >= 3 and i_k <= n-1
        us = []
        for i in uturns:
            if i <= n - 1 and (not us or i >= us[-1] + 3):
                us.append(i)
        k = len(us)
        t = (L - n) // 2
        box = [(x, y) for x in range(-3, L0 + 3) for y in range(-3, 4)]
        open_set = set(W) | {z for z in box if rng.random() < 0.1}
        N = count_saws(open_set, n)
        bound = sum(comb(k, s) for s in range(0, min(k, t) + 1))
        if N < bound:
            viol += 1
        r = N / bound
        if worst is None or r < worst[0]:
            worst = (r, n, k, t, N)
    print(f"  violations: {viol}; smallest ratio = {worst[0]:.3f} (n={worst[1]}, k={worst[2]}, t={worst[3]}, N_n={worst[4]})")


if __name__ == "__main__":
    test_A()
    test_B()
    test_C()

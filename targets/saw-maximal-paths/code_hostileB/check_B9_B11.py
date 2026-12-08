"""Brute-force tests of Lemma B9 (switches/bumps with disjoint supports) and Lemma B11 (U-turn shortcuts), constructor B.
For random SAWs and random open sets, build the families of walks used in the proofs and verify that the truncated walks tau(T)
are pairwise distinct open SAWs with exactly n steps from 0; for small n also compare with the exact number N_n of open SAWs.
"""
import random
from itertools import combinations

NN = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def random_saw(n, rng):
    while True:
        w = [(0, 0)]; S = {(0, 0)}
        while len(w) - 1 < n:
            x, y = w[-1]
            opts = [(x + dx, y + dy) for dx, dy in NN if (x + dx, y + dy) not in S]
            if not opts:
                break
            q = rng.choice(opts); w.append(q); S.add(q)
        if len(w) - 1 == n:
            return w


def is_open_saw(w, openset):
    return (len(set(w)) == len(w) and all(z in openset for z in w)
            and all(abs(w[i][0] - w[i + 1][0]) + abs(w[i][1] - w[i + 1][1]) == 1 for i in range(len(w) - 1)))


def count_open_saws(n, openset):
    cnt = 0
    def dfs(v, k, vis):
        nonlocal cnt
        if k == n:
            cnt += 1; return
        for dx, dy in NN:
            q = (v[0] + dx, v[1] + dy)
            if q in openset and q not in vis:
                vis.add(q); dfs(q, k + 1, vis); vis.remove(q)
    dfs((0, 0), 0, {(0, 0)})
    return cnt


def test_B9(rng, n, qloc, exact):
    pi = random_saw(n, rng); P = set(pi)
    xs = [z[0] for z in pi]; ys = [z[1] for z in pi]
    openset = set(pi)
    for x in range(min(xs) - 2, max(xs) + 3):
        for y in range(min(ys) - 2, max(ys) + 3):
            if (x, y) not in P and rng.random() < qloc:
                openset.add((x, y))
    half = set(pi[:n // 2 + 1])
    moves = []
    for k in range(1, n):
        d1 = (pi[k][0] - pi[k - 1][0], pi[k][1] - pi[k - 1][1]); d2 = (pi[k + 1][0] - pi[k][0], pi[k + 1][1] - pi[k][1])
        if d1 != d2:
            ys_ = (pi[k - 1][0] + pi[k + 1][0] - pi[k][0], pi[k - 1][1] + pi[k + 1][1] - pi[k][1])
            if ys_ in openset and ys_ not in P:
                sup = {pi[k - 1], pi[k], pi[k + 1], ys_}
                moves.append(('S', k, ys_, None, sup))
    for i in range(n):
        d = (pi[i + 1][0] - pi[i][0], pi[i + 1][1] - pi[i][1])
        for w in ((d[1], d[0]), (-d[1], -d[0])):
            a = (pi[i][0] + w[0], pi[i][1] + w[1]); b = (pi[i + 1][0] + w[0], pi[i + 1][1] + w[1])
            if a in openset and b in openset and a not in P and b not in P:
                moves.append(('B', i, a, b, {pi[i], pi[i + 1], a, b}))
    moves = [m for m in moves if all(z in half or z not in P for z in m[4])]
    rng.shuffle(moves)
    chosen = []; used = set()
    for m in moves:
        if not (m[4] & used):
            chosen.append(m); used |= m[4]
    kp = min(len(chosen), n // 4)
    chosen = chosen[:kp]
    taus = set()
    for r in range(kp + 1):
        for T in combinations(range(kp), r):
            sw = {}; bu = {}
            for j in T:
                m = chosen[j]
                if m[0] == 'S':
                    sw[m[1]] = m[2]
                else:
                    bu[m[1]] = (m[2], m[3])
            w = []
            for idx in range(n + 1):
                w.append(sw.get(idx, pi[idx]))
                if idx in bu:
                    w.extend(bu[idx])
            assert is_open_saw(w, openset), "pi^T not an open SAW"
            assert len(w) - 1 >= n
            taus.add(tuple(w[:n + 1]))
    assert len(taus) == 2 ** kp, "tau not injective"
    if exact:
        N = count_open_saws(n, openset)
        assert N >= 2 ** kp
    return kp


def test_B11(rng, L):
    W = random_saw(L, rng); openset = set(W)
    U = [i for i in range(L - 2) if abs(W[i][0] - W[i + 3][0]) + abs(W[i][1] - W[i + 3][1]) == 1]
    t = rng.randint(0, max(0, (L - 4) // 4))
    n = L - 2 * t
    sel = []
    for i in U:
        if i <= n - 1 and (not sel or i >= sel[-1] + 3):
            sel.append(i)
    k = len(sel)
    taus = set()
    s_max = min(k, t)
    expected = 0
    for r in range(s_max + 1):
        for T in combinations(range(k), r):
            expected += 1
            dele = set()
            for j in T:
                dele |= {sel[j] + 1, sel[j] + 2}
            w = [W[i] for i in range(L + 1) if i not in dele]
            assert is_open_saw(w, openset)
            assert len(w) - 1 == L - 2 * r >= n
            taus.add(tuple(w[:n + 1]))
    assert len(taus) == expected, "B11 tau not injective"
    return k, t


def main():
    rng = random.Random(11)
    tot9 = 0; maxk = 0
    for trial in range(3000):
        n = rng.randint(4, 14)
        k = test_B9(rng, n, rng.choice([0.3, 0.6, 0.9]), exact=(n <= 12)); tot9 += 1; maxk = max(maxk, k)
    for trial in range(1000):
        n = rng.randint(16, 40)
        k = test_B9(rng, n, rng.choice([0.6, 0.9, 1.0]), exact=False); tot9 += 1; maxk = max(maxk, k)
    print(f"B9: {tot9} random instances, all tau(T) distinct open SAWs of n steps (max k' = {maxk}); exact N_n >= 2^k' for n <= 12")
    tot11 = 0; maxk = 0
    for trial in range(3000):
        k, t = test_B11(rng, rng.randint(6, 40)); tot11 += 1; maxk = max(maxk, min(k, t))
    print(f"B11: {tot11} random instances, all tau(T) distinct (max min(k,t) = {maxk})")


if __name__ == '__main__':
    main()

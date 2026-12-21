"""Level-2 brute-force checks of the integer lemmas L7, L8(a), L8(b) and the progression claim of Step 1.

Evidence only. Usage: python3 -B check_lemmas_l2.py SEED
"""
import math
import random
import sys
import time
from collections import deque
from functools import reduce


def coeffs(Q):
    """Minimal sum |a_q| with sum a_q q = 1, via BFS over walks with steps in +-Q; returns (C_Q, M)."""
    R = max(Q)
    B = 4 * R * R + 4 * R
    prev = {0: None}
    dq = deque([0])
    while dq:
        x = dq.popleft()
        if x == 1:
            break
        for q in Q:
            for y in (x + q, x - q):
                if abs(y) <= B and y not in prev:
                    prev[y] = (x, q)
                    dq.append(y)
    a = {q: 0 for q in Q}
    x = 1
    while prev[x] is not None:
        px, q = prev[x]
        a[q] += 1 if x - px == q else -1
        x = px
    return sum(abs(v) for v in a.values()), sum(abs(v) * q for q, v in a.items())


def c(J, k):
    return sum(1 for n in J if n + k not in J)


def runs(J):
    return c(J, 1)


def components(W, Q):
    Wset = set(W)
    seen, comps = set(), 0
    for s in W:
        if s in seen:
            continue
        comps += 1
        seen.add(s)
        dq = deque([s])
        while dq:
            x = dq.popleft()
            for q in Q:
                for y in (x + q, x - q):
                    if y in Wset and y not in seen:
                        seen.add(y)
                        dq.append(y)
    return comps


def bipartite(W, Q):
    Wset = set(W)
    col = {}
    for s in W:
        if s in col:
            continue
        col[s] = 0
        dq = deque([s])
        while dq:
            x = dq.popleft()
            for q in Q:
                for y in (x + q, x - q):
                    if y in Wset:
                        if y not in col:
                            col[y] = 1 - col[x]
                            dq.append(y)
                        elif col[y] == col[x]:
                            return False
    return True


def main(seed):
    rng = random.Random(seed)
    t0 = time.time()
    st = {'Q': 0, 'sets': 0, 'err_L7': 0, 'err_L8a': 0, 'err_L8b': 0, 'err_AP': 0, 'L8a_sharp': 0}
    for _ in range(400):
        k = rng.randint(1, 4)
        Q = sorted(set(rng.randint(1, 14) for _ in range(k)))
        if reduce(math.gcd, Q) != 1:
            continue
        st['Q'] += 1
        CQ, M = coeffs(Q)
        R = max(Q)
        for L in range(1, M + 3):
            if L >= M and components(range(L), Q) != 1:
                st['err_L8a'] += 1
            if L == M - 1 and components(range(L), Q) != 1:
                st['L8a_sharp'] += 1
        if any(q % 2 == 0 for q in Q):
            for L in (2 * R, 2 * R + 1, 3 * R):
                if bipartite(range(L), Q):
                    st['err_L8b'] += 1
        for _ in range(60):
            span = rng.randint(1, 60)
            dens = rng.random()
            J = {n for n in range(span) if rng.random() < dens}
            if not J:
                continue
            st['sets'] += 1
            cq = [c(J, q) for q in Q]
            eps = sum(x - 1 for x in cq)
            if not (runs(J) <= CQ * max(cq) <= CQ * (1 + eps)):
                st['err_L7'] += 1
            if len(Q) >= 2 and len(J) >= 2 and eps < 1:
                st['err_AP'] += 1
    print('lemmas_l2:', st, 'time %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

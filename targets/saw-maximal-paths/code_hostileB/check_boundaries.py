"""Random tests of the two boundary-connectivity facts cited by constructor B (Timar 2013, Lemma 2 and Theorem 4, Z^2 case)
and of the elementary bounds used with them:
  (L2) C finite nn-connected  =>  Gamma(C) := {y not in C : y nn-adj C, y in O(C)} is *-connected;
       |Gamma(C)| >= 2 max(#columns, #rows) of C  (used in Cor. B2);
  (T4) K finite *-connected   =>  D(K) := {y not in K : y *-adj K, y in O(K)} is nn-connected, and |D(K)| <= 8|K|  (Lemma B6(b)).
O(X) = the infinite nn-component of Z^2 minus X (computed by BFS from the boundary of a padded bounding box).
"""
import random
from collections import deque

NN = [(1, 0), (-1, 0), (0, 1), (0, -1)]
STAR = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]


def outside(X):
    xs = [p[0] for p in X]; ys = [p[1] for p in X]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2
    seen = set()
    dq = deque()
    for x in range(x0, x1 + 1):
        for y in (y0, y1):
            if (x, y) not in X and (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    for y in range(y0, y1 + 1):
        for x in (x0, x1):
            if (x, y) not in X and (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    while dq:
        x, y = dq.popleft()
        for dx, dy in NN:
            q = (x + dx, y + dy)
            if x0 <= q[0] <= x1 and y0 <= q[1] <= y1 and q not in X and q not in seen:
                seen.add(q); dq.append(q)
    return seen, (x0, x1, y0, y1)


def in_O(p, O, box):
    x0, x1, y0, y1 = box
    if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1):
        return True
    return p in O


def connected(S, nbrs):
    S = set(S)
    if not S:
        return True
    start = next(iter(S)); seen = {start}; dq = deque([start])
    while dq:
        x, y = dq.popleft()
        for dx, dy in nbrs:
            q = (x + dx, y + dy)
            if q in S and q not in seen:
                seen.add(q); dq.append(q)
    return len(seen) == len(S)


def random_animal(k, nbrs, rng, holes=0.0):
    """Eden-type growth; with 'holes' > 0, random sites are forbidden so that the set gets holes."""
    A = {(0, 0)}; forbidden = set()
    cand = {(dx, dy) for dx, dy in nbrs}
    while len(A) < k and cand:
        q = rng.choice(sorted(cand))
        cand.discard(q)
        if holes and rng.random() < holes:
            forbidden.add(q); continue
        A.add(q)
        for dx, dy in nbrs:
            r = (q[0] + dx, q[1] + dy)
            if r not in A and r not in forbidden:
                cand.add(r)
    return A


def perc_cluster(L, p_open, rng, nbrs):
    """cluster of the origin in site percolation on [-L,L]^2 (nbrs adjacency), conditioned to be finite inside the box."""
    op = {}
    def isopen(q):
        if q not in op:
            op[q] = rng.random() < p_open
        return op[q]
    if not isopen((0, 0)):
        return None
    C = {(0, 0)}; dq = deque([(0, 0)])
    while dq:
        x, y = dq.popleft()
        for dx, dy in nbrs:
            q = (x + dx, y + dy)
            if max(abs(q[0]), abs(q[1])) > L:
                return None
            if q not in C and isopen(q):
                C.add(q); dq.append(q)
    return C


def test_L2(C):
    O, box = outside(C)
    G = set()
    for (x, y) in C:
        for dx, dy in NN:
            q = (x + dx, y + dy)
            if q not in C and in_O(q, O, box):
                G.add(q)
    ok_conn = connected(G, STAR)
    cols = len({p[0] for p in C}); rows = len({p[1] for p in C})
    ok_size = len(G) >= 2 * max(cols, rows) and len(G) >= 2 * (len(C)) ** 0.5
    return ok_conn, ok_size


def test_T4(K):
    O, box = outside(K)
    D = set()
    for (x, y) in K:
        for dx, dy in STAR:
            q = (x + dx, y + dy)
            if q not in K and in_O(q, O, box):
                D.add(q)
    return connected(D, NN), len(D) <= 8 * len(K)


def main():
    rng = random.Random(20261208)
    bad = {'L2conn': 0, 'L2size': 0, 'T4conn': 0, 'T4size': 0}
    n_L2 = n_T4 = 0
    for trial in range(6000):
        k = rng.randint(1, 80)
        C = random_animal(k, NN, rng, holes=rng.choice([0.0, 0.3, 0.6]))
        a, b = test_L2(C); n_L2 += 1
        bad['L2conn'] += (not a); bad['L2size'] += (not b)
        K = random_animal(k, STAR, rng, holes=rng.choice([0.0, 0.3, 0.6]))
        a, b = test_T4(K); n_T4 += 1
        bad['T4conn'] += (not a); bad['T4size'] += (not b)
    for trial in range(3000):
        C = perc_cluster(25, rng.choice([0.5, 0.55, 0.59]), rng, NN)
        if C and len(C) > 1:
            a, b = test_L2(C); n_L2 += 1
            bad['L2conn'] += (not a); bad['L2size'] += (not b)
        K = perc_cluster(25, rng.choice([0.35, 0.4, 0.42]), rng, STAR)
        if K and len(K) > 1:
            a, b = test_T4(K); n_T4 += 1
            bad['T4conn'] += (not a); bad['T4size'] += (not b)
    print(f"Lemma-2 tests: {n_L2} sets; failures: conn={bad['L2conn']} size={bad['L2size']}")
    print(f"Thm-4 tests:   {n_T4} sets; failures: conn={bad['T4conn']} size={bad['T4size']}")
    # negative control: Thm 4 conclusion must FAIL for some sets that are not *-connected
    fails = 0
    for trial in range(2000):
        K = {(0, 0), (rng.randint(2, 4), rng.randint(-3, 3))}
        a, _ = test_T4(K)
        fails += (not a)
    print(f"negative control (2-point non-*-connected K): conclusion fails in {fails}/2000 cases (should be > 0)")


if __name__ == '__main__':
    main()

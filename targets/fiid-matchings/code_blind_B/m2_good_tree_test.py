"""M2 (exploratory): do connected point sets have a 'good' spanning tree?

A spanning tree S of T_L[R] is good if every vertex has S-degree at most 3 and every vertex of
S-degree 3 has its three S-edges in three distinct direction classes.  If |R| is even and S is
good, the parity join of S (edges whose two sides have odd size) is a valid D, so the local
lemma would follow from: every finite connected R has a good spanning tree.

Search: depth-first backtracking over edges, with union-find connectivity.
"""
import sys

from m2_local_lemma import UNIT, add, redelmeier

CLASS_OF = {(1, 0): 0, (-1, 0): 0, (-1, 1): 1, (1, -1): 1, (0, -1): 2, (0, 1): 2}


def edges_of(R):
    Rset = set(R)
    E = []
    for p in R:
        for u in UNIT[:3]:
            q = add(p, u)
            if q in Rset:
                E.append((p, q, CLASS_OF[u]))
    return E


def has_good_tree(R):
    R = list(R)
    n = len(R)
    if n == 1:
        return True
    idx = {p: i for i, p in enumerate(R)}
    E = [(idx[p], idx[q], c) for p, q, c in edges_of(R)]
    deg = [0] * n
    cls = [[0, 0, 0] for _ in range(n)]
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def ok_add(i, c):
        d = deg[i]
        if d >= 3:
            return False
        if d == 2:
            # degree 3 after adding: all three classes must be distinct
            used = [k for k in range(3) if cls[i][k]]
            if any(cls[i][k] > 1 for k in range(3)) or c in used:
                return False
        return True

    sys.setrecursionlimit(10000)

    def rec(k, chosen):
        if chosen == n - 1:
            return True
        if len(E) - k < n - 1 - chosen:
            return False
        i, j, c = E[k]
        ri, rj = find(i), find(j)
        if ri != rj and ok_add(i, c) and ok_add(j, c):
            parent[ri] = rj
            deg[i] += 1
            deg[j] += 1
            cls[i][c] += 1
            cls[j][c] += 1
            if rec(k + 1, chosen + 1):
                return True
            deg[i] -= 1
            deg[j] -= 1
            cls[i][c] -= 1
            cls[j][c] -= 1
            parent[ri] = ri
        return rec(k + 1, chosen)

    return rec(0, 0)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    stats = {}
    bad = []

    def cb(poly):
        n = len(poly)
        ok = has_good_tree(poly)
        stats[(n, ok)] = stats.get((n, ok), 0) + 1
        if not ok:
            bad.append(sorted(poly))

    redelmeier(nmax, cb)
    for key in sorted(stats):
        print(key, stats[key])
    print("sets without a good spanning tree:", len(bad))
    for R in bad[:20]:
        print("  ", R)


if __name__ == "__main__":
    main()

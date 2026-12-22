# Curated by Paata Ivanisvili
"""Sanity checks for the remark on all pairs (k, K) in blind reconstruction B.

R(k, n): vertices v_0..v_n and w (number n+1); v_i ~ v_j iff 0 < |i-j| <= k-1; w ~ v_0, v_2.
Checks: trivial automorphism group, every edge in a triangle, all triangles connected through common edges,
chromatic number k (clique + explicit colouring), and for small instances that every triangle {1, s, t} of
Cay(Gamma_0 * F, S) with gadgets R(k, 2k+i) lies in a glued copy; also 0 is not in pi(S) for pi: Gamma -> Z/K.
"""
from itertools import combinations

from check_D1 import automorphisms, inv, mul, t


def R(k, n):
    w = n + 1
    E = [(i, j) for i in range(n + 1) for j in range(i + 1, min(n, i + k - 1) + 1)] + [(0, w), (2, w)]
    return n + 2, E


def triangles(N, E):
    adj = [set() for _ in range(N)]
    for u, v in E:
        adj[u].add(v)
        adj[v].add(u)
    return [(u, v, x) for u in range(N) for v in adj[u] if v > u for x in adj[u] & adj[v] if x > v]


def check_gadget(k, n):
    N, E = R(k, n)
    T = triangles(N, E)
    edge_tri = {}
    for i, tr in enumerate(T):
        for e in combinations(tr, 2):
            edge_tri.setdefault(e, []).append(i)
    assert all(tuple(sorted(e)) in edge_tri for e in E)
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for e in combinations(T[i], 2):
            for j in edge_tri[e]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
    assert len(seen) == len(T)
    col = [i % k for i in range(n + 1)] + [1]
    assert all(col[u] != col[v] for u, v in E)
    assert automorphisms(N, E) == 1


def check_instance(k, K, m):
    S0 = [(1,)] + [t(d, j) for d in range(2, K) for j in range(1, m + 1)]
    pi0 = [1] + [d for d in range(2, K) for j in range(1, m + 1)]
    nxt, S, pi = 3, {}, {}
    pred = 0
    for i, s in enumerate(S0, start=1):
        N, E = R(k, 2 * k + i)
        pred += 6 * len(triangles(N, E))
        rho = [(), s] + [(nxt + a,) for a in range(N - 2)]
        nxt += N - 2
        # colours in a k-subset of Z/K containing 0 and pi0(s)
        others = [c for c in range(K) if c not in (0, pi0[i - 1])]
        names = [0, pi0[i - 1]] + others[:k - 2]
        kap = [names[j % k] for j in range(N - 1)] + [names[1]]
        for u, v in E:
            for p, q in ((u, v), (v, u)):
                x = mul(inv(rho[p]), rho[q])
                assert x not in S
                S[x] = (i, p, q)
                assert (kap[q] - kap[p]) % K != 0
    cnt = 0
    for s in S:
        si = inv(s)
        for u in S:
            if u != s:
                x = mul(si, u)
                if x in S:
                    cnt += 1
                    (i, p, q), (i2, p2, q2), (i3, p3, q3) = S[s], S[u], S[x]
                    assert i == i2 == i3 and p == p2 and q == p3 and q2 == q3
    assert cnt == pred
    print(f"k={k} K={K} m={m}: |S|={len(S)}, rank={nxt - 1}, ordered triangles at 1: {cnt} = predicted")


if __name__ == "__main__":
    for k in range(4, 8):
        for n in range(2 * k, 2 * k + 7):
            check_gadget(k, n)
    print("gadgets R(k, n), 4 <= k <= 7, 2k <= n <= 2k+6: all checks passed")
    check_instance(4, 4, 3)
    check_instance(4, 5, 2)
    check_instance(5, 5, 2)

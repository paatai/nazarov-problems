"""Evidence only (never proof) for Lemma 4.2 of blind_reconstruction_B.md.

For rooted spanning forests of the K x K grid (every cell points to a neighbour, or leaves the grid)
let f(Q) = number of cells whose path passes through Q.  The lemma says sum sqrt(f) >= c K^2 log K.
We print sum sqrt(f) / (K^2 log K) for straight lines, a hierarchical tree, an invasion tree
(lowest neighbour first, for random heights) and uniform spanning forests with wired boundary (Wilson's algorithm).
"""
import math, random, sys
import numpy as np

def subtree_sizes(parent, n):
    indeg = np.zeros(n, dtype=np.int64)
    for v in range(n):
        if parent[v] >= 0: indeg[parent[v]] += 1
    f = np.ones(n, dtype=np.int64)
    stack = [v for v in range(n) if indeg[v] == 0]
    seen = 0
    while stack:
        v = stack.pop(); seen += 1
        p = parent[v]
        if p >= 0:
            f[p] += f[v]; indeg[p] -= 1
            if indeg[p] == 0: stack.append(p)
    assert seen == n, "not a forest"
    return f

def lines(K):
    return [(i-1)*K+j if i > 0 else -1 for i in range(K) for j in range(K)]

def htree(K):
    """K = 2^m. Block of side 2^j: the four roots of the half blocks (placed at their corner nearest to the centre of the
    block) are joined to one of them, which is then led along a straight path to the corner required one level up."""
    par = [-2]*(K*K)
    idx = lambda i, j: i*K+j
    def build(i0, j0, s, ri, rj):
        """orient the block [i0,i0+s) x [j0,j0+s) towards its corner cell given by ri,rj in {0,1}; returns root"""
        if s == 1: return (i0, j0)
        h = s//2
        roots = {}
        for a in (0, 1):
            for b in (0, 1):
                roots[a, b] = build(i0+a*h, j0+b*h, h, 1-a, 1-b)
        # the four roots are the central 2x2 cells
        c = roots[ri, rj]
        o = roots[1-ri, rj]; par[idx(*o)] = idx(*c)
        o2 = roots[ri, 1-rj]; par[idx(*o2)] = idx(*c)
        o3 = roots[1-ri, 1-rj]; par[idx(*o3)] = idx(*o2)
        # lead c to the corner of the block: re-root the quarter block along a straight-then-turn path
        ti, tj = i0+ri*(s-1), j0+rj*(s-1)
        path = [c]
        i, j = c
        while i != ti:
            i += 1 if ti > i else -1; path.append((i, j))
        while j != tj:
            j += 1 if tj > j else -1; path.append((i, j))
        for u, v in zip(path, path[1:]): par[idx(*u)] = idx(*v)
        return (ti, tj)
    r = build(0, 0, K, 1, 1)
    par[idx(*r)] = -1
    return par

def wilson(K, rng):
    """uniform spanning forest rooted at the outside (wired boundary)"""
    n = K*K; par = [-2]*n; intree = bytearray(n)
    for s in range(n):
        u = s
        while u >= 0 and not intree[u]:
            i, j = divmod(u, K); d = rng.randrange(4)
            i += (1, -1, 0, 0)[d]; j += (0, 0, 1, -1)[d]
            v = i*K+j if 0 <= i < K and 0 <= j < K else -1
            par[u] = v; u = v
        u = s
        while u >= 0 and not intree[u]:
            intree[u] = 1; u = par[u]
    return par

def greedy(K, rng):
    """rivers: every cell points to its lowest neighbour for a sloping random surface without pits (invasion / Prim tree)"""
    import heapq
    n = K*K; par = [-2]*n; h = [rng.random() for _ in range(n)]; pq = []
    done = bytearray(n)
    for i in range(K):
        for j in range(K):
            if i in (0, K-1) or j in (0, K-1): heapq.heappush(pq, (h[i*K+j], i*K+j, -1))
    while pq:
        _, u, p = heapq.heappop(pq)
        if done[u]: continue
        done[u] = 1; par[u] = p; i, j = divmod(u, K)
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i+di, j+dj
            if 0 <= a < K and 0 <= b < K and not done[a*K+b]: heapq.heappush(pq, (h[a*K+b], a*K+b, u))
    return par

def report(name, K, par):
    f = subtree_sizes(par, K*K).astype(float)
    s = np.sqrt(f).sum(); L = math.log(K)
    print(f"{name:10s} K={K:5d}  sum sqrt(f)/(K^2 log K) = {s/(K*K*L):8.4f}   sum sqrt(f)/K^2 = {s/(K*K):8.3f}")

if __name__ == "__main__":
    rng = random.Random(1)
    for m in range(4, 11):
        K = 2**m
        report("H-tree", K, htree(K))
    for m in range(4, 10):
        K = 2**m
        report("lines", K, lines(K)); report("greedy", K, greedy(K, rng))
        if m <= 9: report("wilson", K, wilson(K, rng))

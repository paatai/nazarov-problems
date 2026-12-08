"""Hostile audit C. Build the staircase path pi_{J,M} of constructor_C.md §5.3 independently from the formula
sigma_k(s) = ((s+d)/2, (s-d)/2), d = 2k + (s mod 2); check that it is a Hamiltonian path of V_{J,M}, that
|V| = (2J+1)(2M+2), count staircase sites, compute the outer *-boundary Gamma, check I(Gamma) = V, and write
input files for hamcount.c. Usage: python3 staircase_regions.py J M  (prints a summary, writes /tmp/hcC/st_J_M.in)"""
import sys
from collections import deque

def sigma(k, s):
    d = 2 * k + (s % 2)
    assert (s + d) % 2 == 0
    return ((s + d) // 2, (s - d) // 2)

def staircase(J, M):
    pi = []
    for k in range(2 * J + 1):
        levels = range(0, 2 * M + 2) if k % 2 == 0 else range(2 * M + 2, 0, -1)
        pi += [sigma(k, s) for s in levels]
    return pi

def is_staircase_site(pi, t):
    if t == 0 or t == len(pi) - 1:
        return False
    v = pi[t]; nbrs = {pi[t - 1], pi[t + 1]}
    x, y = v
    if (x + y) % 2 == 0:
        return nbrs == {(x, y - 1), (x + 1, y)}
    return nbrs == {(x - 1, y), (x, y + 1)}

def outer_star_boundary(V):
    xs = [v[0] for v in V]; ys = [v[1] for v in V]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2
    # complement component of infinity (4-connected) inside the enlarged box
    seen = {(x0, y0)}; dq = deque([(x0, y0)])
    while dq:
        x, y = dq.popleft()
        for w in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if x0 <= w[0] <= x1 and y0 <= w[1] <= y1 and w not in V and w not in seen:
                seen.add(w); dq.append(w)
    G = set()
    for (x, y) in V:
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                w = (x + i, y + j)
                if w not in V and w in seen:
                    G.add(w)
    return G, seen

def comp_of_0(G, V):
    start = (0, 0); seen = {start}; dq = deque([start])
    while dq:
        x, y = dq.popleft()
        for w in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if w not in G and w not in seen:
                seen.add(w); dq.append(w)
                if len(seen) > 10 * len(V) + 100:
                    return None
    return seen

def star_connected(G):
    G = set(G); s = next(iter(G)); seen = {s}; dq = deque([s])
    while dq:
        x, y = dq.popleft()
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                w = (x + i, y + j)
                if w in G and w not in seen:
                    seen.add(w); dq.append(w)
    return len(seen) == len(G)

if __name__ == "__main__":
    J, M = int(sys.argv[1]), int(sys.argv[2])
    pi = staircase(J, M)
    V = set(pi)
    assert len(V) == len(pi) == (2 * J + 1) * (2 * M + 2)
    assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(pi, pi[1:]))
    nst = sum(is_staircase_site(pi, t) for t in range(len(pi)))
    G, inf = outer_star_boundary(V)
    I = comp_of_0(G, V)
    holes = [v for v in ((x, y) for x in range(min(p[0] for p in V), max(p[0] for p in V) + 1)
                         for y in range(min(p[1] for p in V), max(p[1] for p in V) + 1)) if v not in V and v not in inf]
    print(f"J={J} M={M}: |V|={len(V)} (formula {(2*J+1)*(2*M+2)}), staircase sites {nst}, non-staircase {len(V)-nst} "
          f"(claimed {2*(2*J+1)}), start {pi[0]}, end {pi[-1]}, |Gamma|={len(G)}, Gamma *-connected {star_connected(G)}, "
          f"I(Gamma)==V {I == V}, enclosed non-V sites {len(holes)}")
    order = pi  # index 0 = start
    idx = {v: i for i, v in enumerate(order)}
    with open(f"/tmp/hcC/st_{J}_{M}.in", "w") as f:
        f.write(f"{len(order)}\n")
        for v in order:
            f.write(f"{v[0]} {v[1]}\n")
        f.write(f"{idx[pi[-1]]}\n")

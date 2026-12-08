"""Evidence for A5(a) ingredients (d=2):
 (1) outer boundary of a finite connected set is *-connected, has >=4 sites, contains (k,0), 1<=k<=|dA|-2;
 (2) finite-volume form of Lemma 5.1: if B_{m-1} (box first-passage ball) reaches l1-distance >= n then M_n >= n+2-m;
 (3) barrier facts of Lemma 5.3 (dB_j closed, T=j+1, pairwise disjoint);
 (4) Monte Carlo of P(M_n <= n+1-m) at a large eps, compared with q(eps)^m where that bound is finite.
Weights are binary {0,1} (closed=0), which is the extremal case for these events."""
import random
from collections import deque

NB = [(1, 0), (-1, 0), (0, 1), (0, -1)]
STAR = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]

def outer_boundary(A, R):
    """A: set of sites inside box [-R,R]^2 not touching its border. Returns dA (in unbounded comp of complement)."""
    # flood from box corner in complement within box [-R-1, R+1]
    start = (R + 1, R + 1)
    U = {start}; dq = deque([start])
    while dq:
        x = dq.popleft()
        for dx, dy in NB:
            y = (x[0] + dx, x[1] + dy)
            if max(abs(y[0]), abs(y[1])) <= R + 1 and y not in A and y not in U:
                U.add(y); dq.append(y)
    return {y for y in U if any((y[0] + dx, y[1] + dy) in A for dx, dy in NB)}

def star_connected(S):
    S = set(S)
    if not S: return True
    s0 = next(iter(S)); seen = {s0}; dq = deque([s0])
    while dq:
        x = dq.popleft()
        for dx, dy in STAR:
            y = (x[0] + dx, x[1] + dy)
            if y in S and y not in seen:
                seen.add(y); dq.append(y)
    return len(seen) == len(S)

def check_props(dA):
    ks = [x for (x, y) in dA if y == 0 and x >= 1]
    return star_connected(dA), len(dA) >= 4, any(1 <= k <= len(dA) - 2 for k in ks)

def first_passage(closed, R):
    """0-1 BFS for T(x) restricted to box [-R,R]^2; returns dict T and dict L (min length among minimisers) and parent."""
    INF = 10**9
    T = {}; L = {}; par = {}
    o = (0, 0)
    T[o] = 1 if closed(o) else 0; L[o] = 0
    dq = deque([o])
    # Dijkstra on lexicographic (T, L)
    import heapq
    h = [((T[o], 0), o)]
    best = {o: (T[o], 0)}
    done = set()
    while h:
        (t, l), x = heapq.heappop(h)
        if x in done: continue
        done.add(x)
        for dx, dy in NB:
            y = (x[0] + dx, x[1] + dy)
            if max(abs(y[0]), abs(y[1])) > R: continue
            cand = (t + (1 if closed(y) else 0), l + 1)
            if y not in best or cand < best[y]:
                best[y] = cand; par[y] = x
                heapq.heappush(h, (cand, y))
    T = {x: v[0] for x, v in best.items()}; L = {x: v[1] for x, v in best.items()}
    return T, L, par

def max_weight_saw(n, open_):
    """exact M_n for binary weights by DFS with bound."""
    best = [-1]
    occ = {(0, 0)}
    def rec(x, steps, w):
        if w + (n - steps) <= best[0]: return
        if steps == n:
            best[0] = max(best[0], w); return
        for dx, dy in NB:
            y = (x[0] + dx, x[1] + dy)
            if y not in occ:
                occ.add(y); rec(y, steps + 1, w + open_(y)); occ.discard(y)
    rec((0, 0), 0, open_((0, 0)))
    return best[0]

if __name__ == "__main__":
    rnd = random.Random(7)
    # (1) random connected sets: percolation clusters of the origin at p in [0.5,0.62] in box R=20
    R = 20; tested = 0; bad = [0, 0, 0]
    while tested < 3000:
        p = rnd.uniform(0.5, 0.62)
        occ = {}
        def isocc(x):
            if x not in occ: occ[x] = rnd.random() < p
            return occ[x]
        if not isocc((0, 0)): continue
        A = {(0, 0)}; dq = deque([(0, 0)]); touch = False
        while dq:
            x = dq.popleft()
            for dx, dy in NB:
                y = (x[0] + dx, x[1] + dy)
                if max(abs(y[0]), abs(y[1])) >= R: touch = True; continue
                if y not in A and isocc(y):
                    A.add(y); dq.append(y)
        if touch: continue
        tested += 1
        res = check_props(outer_boundary(A, R))
        for i in range(3): bad[i] += (not res[i])
    print("(1) clusters tested:", tested, " failures [*-conn, size>=4, axis site]:", bad)

    # (2),(3),(4)
    for eps, n, trials in [(0.35, 8, 3000), (0.45, 8, 3000)]:
        Rb = 14; viol2 = 0; viol3 = 0; cnt = {}
        for _ in range(trials):
            cl = {}
            def closed(x):
                if x not in cl: cl[x] = rnd.random() < eps
                return cl[x]
            T, L, par = first_passage(closed, Rb)
            Mn = max_weight_saw(n, lambda y: 0 if closed(y) else 1)
            deficit = n + 1 - Mn
            cnt[deficit] = cnt.get(deficit, 0) + 1
            for m in range(1, 6):
                reach = max((abs(x[0]) + abs(x[1]) for x, t in T.items() if t <= m - 1), default=-1)
                if reach >= n and Mn < n + 2 - m: viol2 += 1
            # barrier check for j with B_j not touching box border
            Gs = []
            for j in range(0, 4):
                Bj = {x for x, t in T.items() if t <= j}
                if not Bj:
                    Gs.append({(0, 0)}); continue
                if any(max(abs(x[0]), abs(x[1])) >= Rb - 1 for x in Bj): break
                G = outer_boundary(Bj, Rb)
                ok = all(closed(y) and T[y] == j + 1 for y in G) and all(check_props(G))
                if not ok: viol3 += 1
                Gs.append(G)
            for a in range(len(Gs)):
                for b in range(a + 1, len(Gs)):
                    if Gs[a] & Gs[b]: viol3 += 1
        tot = sum(cnt.values())
        dist = {k: cnt[k] / tot for k in sorted(cnt)}
        print(f"eps={eps}, n={n}: violations Lemma5.1-finite={viol2}, barrier-facts={viol3}; "
              f"P(deficit=k) ~ {dist}")
        # compare P(M_n <= n+1-m) = P(deficit >= m) with crude reference eps^m (q(eps)>=eps)
        for m in range(1, 5):
            pm = sum(v for k, v in cnt.items() if k >= m) / tot
            print(f"   m={m}: P(M_n<=n+1-m) ~ {pm:.4f}   eps^m={eps**m:.4f}   40^-(m-1)={40.0**-(m-1):.4g}")

# Curated by Paata Ivanisvili
"""Own check of Lemma 3.1: loads of the flow with the shares p_k(x), and (by integer max-flow) disjoint chains with q >= 2 for every site of D_m;
then the property of the lemma itself: phi is injective off the staircases and avoids them."""
import itertools, sys
from collections import defaultdict
sys.setrecursionlimit(10**6)
def sphere(d, m):
    def rec(i, left):
        if i == d-1:
            yield (left,)
            if left: yield (-left,)
            return
        for a in range(-left, left+1):
            for r in rec(i+1, left-abs(a)): yield (a,)+r
    return list(rec(0, m))
sg = lambda t: (t > 0)-(t < 0)
def idx(x): M = max(map(abs, x)); return next(i for i, t in enumerate(x) if abs(t) == M)
def us(x):
    i = idx(x); return i, {k: abs(x[i])-abs(x[k])-(k < i) for k in range(len(x)) if k != i}
def phi(x): i = idx(x); y = list(x); y[i] -= sg(x[i]); return tuple(y)
def test(d, m):
    L = sphere(d, m); lev = {}; U = {}
    for x in L: i, u = us(x); U[x] = (i, u); lev[x] = min(u.values())
    bd = d-1; tau = 1+1/(16*bd*bd); psi = lambda t: 1.0 if t == 0 else tau**(1-t)
    load = defaultdict(float); arcs = defaultdict(list)
    for x in L:
        if lev[x] == 0: load[x] = 1.0
    for h in range(0, 4):
        for x in L:
            if lev[x] != h: continue
            i, u = U[x]; ks = [k for k in u if x[k] != 0]; w = {k: psi(u[k]-h) for k in ks}; S = sum(w.values())
            for k in ks:
                y = list(x); y[i] += sg(x[i]); y[k] -= sg(x[k]); y = tuple(y); assert y in lev and lev[y]-h in (1, 2) and phi(y) == tuple(t-(sg(x[k]) if q == k else 0) for q, t in enumerate(x))
                arcs[x].append(y); load[y] += load[x]*w[k]/S
    mx = [max([load[x] for x in L if lev[x] == h] or [0]) for h in range(6)]
    D = [x for x in L if lev[x] == 0]
    return len(L), len(D), mx, arcs, lev, D, load
def disjoint(arcs, lev, D):
    import networkx as nx
    G = nx.DiGraph()
    for x in D: G.add_edge('S', (x, 0), capacity=1)
    for x in lev:
        if lev[x] <= 5: G.add_edge((x, 0), (x, 1), capacity=1)
        if lev[x] in (4, 5): G.add_edge((x, 1), 'T', capacity=1)
    for x in arcs:
        for y in arcs[x]: G.add_edge((x, 1), (y, 0), capacity=1)
    val, fl = nx.maximum_flow(G, 'S', 'T'); chains = []
    if val < len(D): return val, None
    for x in D:
        c = [x]
        while True:
            y = [z for z, f in fl[(c[-1], 1)].items() if f == 1]
            if y == ['T']: break
            c.append(y[0][0])
        chains.append(c)
    return val, chains
def main():
    for d, ms in ((2, (10, 40)), (3, (12, 24, 36)), (4, (12, 16))):
        for m in ms:
            n, k, mx, arcs, lev, D, load = test(d, m); val, ch = disjoint(arcs, lev, D); ok = None
            if ch:
                used_x = [x for c in ch for x in c]; ys = [phi(x) for c in ch for x in c[1:]]
                rest = [phi(x) for x in lev if x not in set(used_x)]
                ok = len(set(used_x)) == len(used_x) and all(len(c) >= 3 for c in ch) and len(set(ys+rest)) == len(ys)+len(rest)
            print("d=%d m=%d: |L_m|=%d |D_m|=%d  max load on levels 0..5: %s  disjoint chains %d of %d, property of the lemma: %s" % (d, m, n, k, " ".join("%.4f" % t for t in mx), val, k, ok), flush=True)
if __name__ == '__main__': main()

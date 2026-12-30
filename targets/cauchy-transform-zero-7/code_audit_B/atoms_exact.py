# Curated by Paata Ivanisvili
# Exact (rational) test of Lemma 1 (truncation, folded atoms) and of the construction in Theorem F(e) (atoms put back into the finite combs).
import random, sys
from fractions import Fraction as Q
INF = Q(-10**9)                                   # stands for -oo
def rand_general(rng, size):
    """random general comb: node tree; blocks = folded pairs, lower classes, atoms (1-4 intervals each), inserted in random order, so atoms can be split"""
    cnt = [0]
    def node(level, budget):
        items = [('p', None)]*rng.randint(0, 2)+[('a', rng.randint(1, 4)) for _ in range(rng.randint(0, 2))]
        budget -= len(items)
        while budget > 0 and rng.random() < .75:
            b = rng.randint(1, budget); budget -= b; items.append(('k', node(level-Q(rng.randint(1, 60), 20), b)))
        if len(items) == 0: items = [('a', 2)]
        rng.shuffle(items); w = []
        for kind, x in items:
            cnt[0] += 1
            if kind == 'p': x = [('p', cnt[0], [(None, level)])]*2
            elif kind == 'a': x = [('a', cnt[0], [(None, level)])]*x
            else: tag = object(); x = [(a, i, p+[(tag, level)]) for a, i, p in x]; r = rng.randrange(len(x)); x = x[r:]+x[:r]
            i = rng.randint(0, len(w)); w = w[:i]+x+w[i:]
        return w
    w = node(Q(0), size); n = len(w); L = [None]*n; pl = {}
    for a in range(n):
        if w[a][0] == 'p': L[a] = pl.setdefault(w[a][1], Q(rng.randint(1, 40), rng.choice([7, 9, 11])))
        else: L[a] = Q(rng.randint(1, 40), rng.choice([7, 9, 11]))
    st = [None]*n; first = {}
    for a in range(n):
        if w[a][0] == 'p':
            if w[a][1] in first: st[a] = first[w[a][1]]; st[first[w[a][1]]] = a
            else: first[w[a][1]] = a
    at = [w[a][1] if w[a][0] == 'a' else None for a in range(n)]
    def J(a, b):
        if w[a][1] == w[b][1]: return INF if at[a] else w[a][2][0][1]
        ta = [t for t, _ in w[a][2][1:]]; tb = [t for t, _ in w[b][2][1:]]; k = 0
        while k < min(len(ta), len(tb)) and ta[-1-k] is tb[-1-k]: k += 1
        return [l for _, l in w[a][2]][len(ta)-k]
    return L, st, at, [[J(a, b) for b in range(n)] for a in range(n)]
def errors(st, at, J):
    """(G1)-(G5) (for at = None everywhere: (C1)-(C5)) on the level of intervals; classes at every level incl. -oo must be non-crossing"""
    n = len(st); H = [J[a][a] for a in range(n)]; E = set(); inside = lambda a, b, x: min(a, b) < x < max(a, b)
    for a in range(n):
        if at[a] is None and (st[a] is None or st[a] == a or st[st[a]] != a or at[st[a]] is not None or H[a] <= INF): E.add('G1')
        for b in range(n):
            if J[a][b] != J[b][a] or J[a][b] < H[a]: E.add('G2a')
            if at[a] is None and J[st[a]][b] != J[a][b]: E.add('G2b')
            if at[a] is None and at[b] is None and len({a, b, st[a], st[b]}) == 4 and inside(a, st[a], b) != inside(a, st[a], st[b]): E.add('G3')
        if at[a] is None:
            lo, hi = sorted((a, st[a]))
            for x in range(lo+1, hi):
                for y in list(range(lo))+list(range(hi+1, n)):
                    if J[a][x] > J[x][y] or J[a][y] > J[x][y]: E.add('G4')
    for t in sorted({x for r in J for x in r}):
        cl = [None]*n; c = 0
        for a in range(n):
            if H[a] <= t and cl[a] is None:
                for b in range(n):
                    if J[a][b] <= t:
                        if cl[b] is not None: E.add('G2c')
                        cl[b] = c
                c += 1
        for k in range(c):
            K = [a for a in range(n) if cl[a] == k]
            if any(J[a][b] > t for a in K for b in K): E.add('G2c')
            for p in range(len(K)):
                q = K[(p+1) % len(K)]; gap = set(range(K[p]+1, q)) if q > K[p] else set(range(K[p]+1, n)) | set(range(q))
                if any(cl[b] is not None and any(cl[x] == cl[b] and x not in gap for x in range(n)) for b in gap): E.add('G5')
    return E
def truncate(L, st, at, J, Lv, Kv, rng, bad=False):
    """Lemma 1: k(J), atoms folded by l -> -l on the circle with closed gaps (zero point random).  Returns a comb without atoms (refined intervals)."""
    n = len(L); cuts = {a: {Q(0), L[a]} for a in range(n)}; info = {}
    for j in {x for x in at if x is not None}:
        mem = [a for a in range(n) if at[a] == j]; off = {}; s = Q(0)
        for a in mem: off[a] = s; s += L[a]
        z = s*Q(rng.randint(0, 30), 31); pts = {off[a] for a in mem} | {z}
        refl = (lambda x, z=z, s=s: (2*z-x) % s) if not bad else (lambda x, z=z, s=s: (x+s/2) % s)
        pts |= {refl(x) for x in pts} | {(z+s/2) % s}; pts |= {refl(x) for x in pts}
        for a in mem: cuts[a] |= {x-off[a] for x in pts if off[a] < x < off[a]+L[a]}
        info[j] = (mem, off, s, refl)
    P = [(a, x, y) for a in range(n) for x, y in zip(sorted(cuts[a])[:-1], sorted(cuts[a])[1:])]; pos = {(a, x, y): i for i, (a, x, y) in enumerate(P)}
    st2 = []
    for a, x, y in P:
        if at[a] is None: st2.append(pos[st[a], L[a]-y, L[a]-x] if (st[a], L[a]-y, L[a]-x) in pos else None)
        else:
            mem, off, s, refl = info[at[a]]; mid = refl(off[a]+(x+y)/2); b = next(b for b in mem if off[b] < mid < off[b]+L[b]); h = (y-x)/2; st2.append(pos.get((b, mid-off[b]-h, mid-off[b]+h)))
    k = lambda t: max(min(t, Kv), -Lv); J2 = [[k(J[a][b]) for b, _, _ in P] for a, _, _ in P]
    return [y-x for _, x, y in P], st2, J2, P
if __name__ == "__main__":
    rng = random.Random(8); runs = bad0 = bad1 = 0; neg = 0; sp = 0
    for trial in range(1500):
        L, st, at, J = rand_general(rng, rng.randint(1, 9)); bad0 += bool(errors(st, at, J))
        sp += any(at[a] is not None and at[a] != at[a-1] and sum(1 for b in range(len(at)) if at[b] == at[a]) > 1 for a in range(len(at)))
        for Lv, Kv in ((Q(20), Q(5)), (Q(3, 2), Q(-1, 3))):
            l2, s2, J2, P = truncate(L, st, at, J, Lv, Kv, rng); e = errors(s2, [None]*len(s2), J2); runs += 1; bad1 += bool(e)
        l2, s2, J2, P = truncate(L, st, at, J, Q(20), Q(5), rng, bad=True); neg += bool(errors(s2, [None]*len(s2), J2)) if all(x is not None for x in s2) else 1
    print("random general combs:", trial+1, "violating (G1)-(G5):", bad0, "| truncations:", runs, "violating (C1)-(C5):", bad1, "| control: atoms folded by l -> l + half instead of l -> -l: violations", neg)

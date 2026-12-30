# Curated by Paata Ivanisvili
# Check of Lemma 5 (Theorem B, target cauchy-transform-zero-5): random finite combs, explicit gluing of the closed
# rectangles, vertices by union-find, Euler characteristic V-E+F. Expected value: 2 for every comb.
# Output: {(Euler characteristic, number of components): how often}.
# Negative control: one crossing pair of a comb is forced; the value should then be smaller than 2 for some of them.
import random, sys

def random_comb(depth, rng):
    """Returns a cyclic list of intervals [(level, partner_id)], built from outside to inside:
    a class at a level is a cyclic word; it splits into folded pairs (Dyck words) and lower classes."""
    counter = [0]
    def pairs_word(n):            # non-crossing matching with n pairs, letters = ids
        if n == 0: return []
        k = rng.randrange(n)
        counter[0] += 1; c = counter[0]
        return [c] + pairs_word(k) + [c] + pairs_word(n-1-k)
    def cls(level):               # word of a class whose highest level graph is at 'level'
        n = rng.randrange(1, 4)
        w = [(level, c) for c in pairs_word(n)]
        if level > 1:
            for _ in range(rng.randrange(0, 3)):
                inner = cls(rng.randrange(1, level))
                tag = object()
                inner = [(x[0], x[1], [tag] + (x[2] if len(x) > 2 else [])) for x in inner]
                # insert the lower class non-crossing: cut it into two consecutive parts and wrap a balanced factor
                i = rng.randrange(len(w)+1)
                w = w[:i] + inner + w[i:]
        return [x if len(x) > 2 else (x[0], x[1], []) for x in w]
    return cls(depth)

def euler(word, classes_of_level):
    """word: list of (H, partner id); classes_of_level(i) -> list of classes (lists of positions, cyclic order) for i < u < i+1."""
    n = len(word); H = [x[0] for x in word]; k = max(H)
    partner = {}
    for a in range(n):
        for b in range(n):
            if a != b and word[a][1] == word[b][1]: partner[a] = b
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y): parent[find(x)] = find(y)
    F = 0; sides = 0
    for i in range(1, k+1):
        for K in classes_of_level(i):
            for p, a in enumerate(K):
                b = K[(p+1) % len(K)]
                F += 1
                # corners: (i,a,'lo'/'up','L'/'R'); for i = k the upper corners are the point oo
                up = lambda c, s: ('oo',) if i == k else (i, c, 'up', s)
                union((i, a, 'lo', 'R'), (i, b, 'lo', 'L')); union(up(a, 'R'), up(b, 'L')); sides += 2
                if H[a] < i:
                    union((i, a, 'lo', 'L'), (i-1, a, 'up', 'L')); union((i, a, 'lo', 'R'), (i-1, a, 'up', 'R')); sides += 2
                else:
                    c = partner[a]
                    union((i, a, 'lo', 'L'), (i, c, 'lo', 'R')); union((i, a, 'lo', 'R'), (i, c, 'lo', 'L')); sides += 1
    E = sides / 2
    V = len({find(x) for x in list(parent)})
    # connectedness: join all four corners of every rectangle
    comp = dict(parent); parent.update(comp)
    for x in list(parent):
        if x != ('oo',):
            union(x, (x[0], x[1], 'lo', 'L'))
            if x[0] == k: union(x, ('oo',))
    components = len({find(x) for x in list(parent)})
    return (V - E + F, components)

def make_classes(word):
    """classes at i < u < i+1: positions with H <= i, grouped by the innermost common nest (tags) alive below level i."""
    n = len(word)
    def classes(i):
        groups = {}
        for a in range(n):
            if word[a][0] <= i:
                # the class of a at height just above i: the outermost tag whose top level is <= i
                key = None
                for t, top in word[a][3]:
                    if top <= i: key = t; break
                groups.setdefault(key, []).append(a)
        return list(groups.values())
    return classes

def prepare(raw):
    tops = {}
    for x in raw:
        for t in x[2]: tops[t] = max(tops.get(t, 0), x[0])
    k = max(x[0] for x in raw)      # the top class S is one class above the highest level (missing in the first version)
    return [(x[0], x[1], None, [('S', k)] + [(t, tops[t]) for t in x[2]]) for x in raw]

rng = random.Random(54)
vals = {}; sizes = []
for trial in range(4000):
    w = prepare(random_comb(rng.randrange(1, 6), rng))
    if len(w) > 60: continue
    chi = euler(w, make_classes(w)); vals[chi] = vals.get(chi, 0)+1; sizes.append(len(w))
print("non-crossing combs:", sum(vals.values()), "largest number of intervals:", max(sizes), "Euler characteristics:", vals)

bad = {}
for trial in range(4000):
    w = prepare(random_comb(rng.randrange(1, 6), rng))
    if len(w) > 60 or len(w) < 4: continue
    # force a crossing: exchange the partners of two intervals of the same level and the same nest
    idx = [(a, b) for a in range(len(w)) for b in range(a+1, len(w)) if w[a][0] == w[b][0] and w[a][3] == w[b][3] and w[a][1] != w[b][1]]
    if not idx: continue
    a, b = rng.choice(idx); w2 = list(w)
    w2[a] = (w[a][0], w[b][1], None, w[a][3]); w2[b] = (w[b][0], w[a][1], None, w[b][3])
    chi = euler(w2, make_classes(w2)); bad[chi] = bad.get(chi, 0)+1
print("partners of two intervals exchanged (often crossing):", bad)

# Lemma 4 alone: all non-crossing partitions of q arcs, q <= 9, number of classes of points = q+1-|p|
def partitions(q):
    def rec(a, blocks):
        if a == q: yield [list(b) for b in blocks]; return
        for b in blocks:
            b.append(a); yield from rec(a+1, blocks); b.pop()
        blocks.append([a]); yield from rec(a+1, blocks); blocks.pop()
    yield from rec(0, [])
def crossing(p):
    for A in p:
        for B in p:
            if A is not B:
                for i in A:
                    for k in A:
                        if i < k and any(i < x < k for x in B) and any(x < i or x > k for x in B): return True
    return False
count = {}; wrong = 0; wrong_cross = 0; ncross = 0
for q in range(1, 10):
    for p in partitions(q):
        par = list(range(q))          # point i = left end of arc i = right end of arc i-1
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for K in p:
            for j, a in enumerate(K): par[f((a+1) % q)] = f(K[(j+1) % len(K)])
        c = len({f(x) for x in range(q)})
        if crossing(p):
            ncross += 1; wrong_cross += c != q+1-len(p)
        else:
            count[q] = count.get(q, 0)+1; wrong += c != q+1-len(p)
print("Lemma 4: non-crossing partitions (Catalan numbers):", count, "exceptions:", wrong, "| crossing ones:", ncross, "with another value:", wrong_cross)

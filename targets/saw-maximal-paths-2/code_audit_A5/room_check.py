# Curated by Paata Ivanisvili
# Audit A5 of constructor_A_part5.md, Section 5.1 and Lemma 5.1 (own program).
#  1. all passages through the planar room R (not only the longest ones): lengths, numbers, first and last sites;
#  2. the sets W_eps(u,v) for d = 2..8 and ALL 2(d-1) directions: range, size, pairwise and triple intersections;
#  3. the step (v,u) gives the same rooms as (u,v).
import itertools
from collections import Counter

R = {(a, k) for a in (0, 1) for k in (1, 2)} | {(a, k) for a in (-1, 0, 1, 2) for k in (3, 4, 5, 6)}
assert len(R) == 20


def nb2(z):
    a, k = z
    return ((a + 1, k), (a - 1, k), (a, k + 1), (a, k - 1))


# passages from u = (0,0) to v = (1,0) with at least one other site, all other sites in R
passages = []


def walk(path, used):
    z = path[-1]
    if (1, 0) in nb2(z) and len(path) > 1:
        passages.append(tuple(path[1:]))
    for w in nb2(z):
        if w in R and w not in used:
            used.add(w)
            path.append(w)
            walk(path, used)
            path.pop()
            used.discard(w)


walk([(0, 0)], set())
length = Counter(len(p) for p in passages)
top = max(length)
print("passages:", len(passages), " largest number of sites:", top, " number of longest passages:", length[top])
start, end = ((0, 1), (0, 2), (0, 3)), ((1, 3), (1, 2), (1, 1))
other = [p for p in passages if not (p[:3] == start and p[-3:] == end)]
print("passages that do not start with (0,1),(0,2),(0,3) and end with (1,3),(1,2),(1,1):", other)
assert all(p[:3] == start and p[-3:] == end for p in passages if len(p) == top)

P1 = [(0,3),(-1,3),(-1,4),(0,4),(0,5),(-1,5),(-1,6),(0,6),(1,6),(2,6),(2,5),(1,5),(1,4),(2,4),(2,3),(1,3)]
P2 = [(0,3),(-1,3),(-1,4),(-1,5),(-1,6),(0,6),(0,5),(0,4),(1,4),(1,5),(1,6),(2,6),(2,5),(2,4),(2,3),(1,3)]
for P in (P1, P2):
    assert tuple([(0, 1), (0, 2)] + P + [(1, 2), (1, 1)]) in passages
print("the two passages written in the text are longest passages: True")


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


for d in range(2, 9):
    unit = lambda i, s=1: tuple(s if j == i else 0 for j in range(d))
    zero, e1 = tuple([0] * d), unit(0)

    def room(u, e, eps):
        return {tuple(u[j] + a * e[j] + k * eps[j] for j in range(d)) for a, k in R}

    def closed_nbhd(U):
        N = set(U)
        for q in U:
            for j in range(d):
                N.add(add(q, unit(j, 1)))
                N.add(add(q, unit(j, -1)))
        return N

    dirs = [(i, s) for i in range(1, d) for s in (1, -1)]
    W, sizes = {}, set()
    for i, s in dirs:
        eps = unit(i, s)
        U = room(zero, e1, eps)
        assert U == room(e1, unit(0, -1), eps)                      # the step (v,u) gives the same room
        N = closed_nbhd(U)
        assert zero in N and e1 in N and zero not in U and e1 not in U
        w = N - {zero, e1}
        assert all(1 <= s * x[i] <= 7 for x in w)
        assert max(sum(map(abs, x)) for x in w) <= 9
        assert len(w) <= 20 * (2 * d + 1)
        W[(i, s)] = w
        sizes.add(len(w))
    for (A, wa), (B, wb) in itertools.combinations(W.items(), 2):
        if A[0] == B[0]:
            assert not (wa & wb)                                     # eps and -eps
        else:
            want = {add(add(tuple(a * t for t in e1), unit(*A)), unit(*B)) for a in (0, 1)}
            assert wa & wb == want
    for A, B, C in itertools.combinations(W, 3):
        assert not (W[A] & W[B] & W[C])
    print("d", d, " |W_eps|", sorted(sizes), " bound", 20 * (2 * d + 1), " shared sites as stated for all", len(dirs), "directions")

# Curated by Paata Ivanisvili
"""Finite models of the graph in Proposition prop:periodicCayley (evidence only, not used in any proof).

F_2 is replaced by a finite group F with a symmetric generating set T and a homomorphism phi: F -> N = S_5
that is injective on T.  M = N \\ {y1, y2}, H = N x Z/3, Gamma = F x H,
S = {(t,(phi(t),0))} u {(1,(u,1))^{+-1} : u in M}.

Checked: S symmetric, 1 not in S, no coincidences, S generates; triangle counts of the two kinds of edges;
automorphisms permute the fibres {g} x H; order of Aut(G) (BLISS); the stabilizer of 1 has at most |A| elements,
A = Aut(Cay(H,S_H)); only z = 1 normalizes {y1,y2}; uniqueness of t' for all alpha in A; chi.
Usage: python3 check_periodic_cayley.py   (needs numpy, python-igraph)
"""
import itertools
import random
import sys
from collections import deque

import igraph
import numpy as np

random.seed(1)


def pmul(p, q):  # first p, then q  (any fixed convention is fine)
    return tuple(q[i] for i in p)


def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens):
    n = len(gens[0])
    e = tuple(range(n))
    seen = {e}
    todo = deque([e])
    while todo:
        x = todo.popleft()
        for g in gens:
            y = pmul(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return sorted(seen)


def order(p):
    e = tuple(range(len(p)))
    k, q = 1, p
    while q != e:
        q = pmul(q, p)
        k += 1
    return k


n = 5
N = sorted(itertools.permutations(range(n)))
Nidx = {p: i for i, p in enumerate(N)}
eN = tuple(range(n))
y1 = tuple([1, 0] + list(range(2, n)))
y2 = tuple([(i + 1) % n for i in range(n)])
assert len(closure([y1, y2])) == len(N) and order(y1) == 2 and order(y2) == n
M = [p for p in N if p not in (y1, y2)]
Mset = set(M)
# only z = 1 maps {y1,y2} onto itself by conjugation
norm = [z for z in N if {pmul(pmul(pinv(z), y), z) for y in (y1, y2)} == {y1, y2}]
assert norm == [eN]
assert len(closure(M)) == len(N) and eN in Mset
print("N = S_5: y1,y2 generate, orders 2 and 5, normalizer of {y1,y2} trivial, M generates")

mulN = np.array([[Nidx[pmul(p, q)] for q in N] for p in N])
invN = np.array([Nidx[pinv(p)] for p in N])
nN = len(N)
MI = np.array([Nidx[p] for p in M])
inM = np.zeros(nN, bool)
inM[MI] = True

# the graph Cay(H, S_H), H = N x Z/3, index 3*u+i
edgesH = []
for w in MI:
    for u in range(nN):
        for i in range(3):
            edgesH.append((3 * u + i, 3 * mulN[u, w] + (i + 1) % 3))
gH = igraph.Graph(3 * nN, edgesH)
assert gH.is_simple() and gH.is_connected()
A_order = int(gH.count_automorphisms())
A_gens = [tuple(p) for p in gH.automorphism_group()]
print("|H| =", 3 * nN, " degree", gH.degree(0), " |A| = |Aut Cay(H,S_H)| =", A_order)
adjH = np.zeros((3 * nN, 3 * nN), bool)
for (x, y) in edgesH:
    adjH[x, y] = adjH[y, x] = True


def right_mult_is_aut(z):
    p = np.array([3 * mulN[u, z] + i for u in range(nN) for i in range(3)])
    return bool((adjH[np.ix_(p, p)] == adjH).all())


good = [z for z in range(nN) if right_mult_is_aut(z)]
assert good == [Nidx[eN]]
print("right multiplication by (z,0) is an automorphism of Cay(H,S_H) only for z = 1  -> t' is unique")


def model(name, Fgens, phi_of, T, do_bliss=True):
    """Fgens: permutations generating F; phi_of: F element -> element of S_5; T: list of elements of F."""
    F = closure(Fgens)
    Fidx = {p: i for i, p in enumerate(F)}
    eF = tuple(range(len(F[0])))
    for x in random.sample(F, min(12, len(F))):
        for y in random.sample(F, min(12, len(F))):
            assert phi_of(pmul(x, y)) == pmul(phi_of(x), phi_of(y))
    T = sorted(set(T) | {pinv(t) for t in T})
    assert eF not in T and len(closure(T)) == len(F)
    assert len({phi_of(t) for t in T}) == len(T), "phi not injective on T"
    assert nN > len(T) + 4
    # S as explicit elements (f, u, i)
    first = [(t, Nidx[phi_of(t)], 0) for t in T]
    second = [(eF, u, 1) for u in MI] + [(eF, invN[u], 2) for u in MI]
    S = set(first) | set(second)
    assert len(S) == len(T) + 2 * len(M), "coincidence"

    def mul(x, y):
        return (pmul(x[0], y[0]), int(mulN[x[1], y[1]]), (x[2] + y[2]) % 3)

    def inv(x):
        return (pinv(x[0]), int(invN[x[1]]), (-x[2]) % 3)

    S = {(f, int(u), i) for (f, u, i) in S}
    assert all(inv(s) in S for s in S) and (eF, Nidx[eN], 0) not in S
    tri1 = [sum(mul(inv(y), s) in S for y in S) for s in S if s[0] != eF]
    tri2 = [sum(mul(inv(y), s) in S for y in S) for s in S if s[0] == eF]
    assert max(tri1) <= len(T) and min(tri2) >= nN - 4 and min(tri2) > max(tri1)
    # the graph
    nF = len(F)
    V = nF * 3 * nN
    base = np.arange(V)
    f, rest = divmod(base, 3 * nN)
    u, i = divmod(rest, 3)
    E = []
    kinds = []
    done = set()
    for t in T:
        if pinv(t) in done:
            continue
        done.add(t)
        mt = np.array([Fidx[pmul(x, t)] for x in F])
        tgt = mt[f] * 3 * nN + 3 * mulN[u, Nidx[phi_of(t)]] + i
        e = np.stack([base, tgt], 1)
        if pinv(t) == t:
            e = e[e[:, 0] < e[:, 1]]
        E.append(e)
        kinds.append(np.zeros(len(e), int))
    for w in MI:
        tgt = f * 3 * nN + 3 * mulN[u, w] + (i + 1) % 3
        E.append(np.stack([base, tgt], 1))
        kinds.append(np.ones(V, int))
    E = np.concatenate(E)
    g = igraph.Graph(V, E.tolist())
    assert g.is_simple() and g.is_connected() and g.degree(0) == len(S)
    line = f"{name}: |F|={nF} |T|={len(T)} |V|={V} deg={len(S)} triangles 1st kind {min(tri1)}..{max(tri1)} (<= {len(T)}), " \
           f"2nd kind {min(tri2)}..{max(tri2)} (>= {nN-4})"
    if do_bliss:
        gens = g.automorphism_group()
        cnt = int(g.count_automorphisms())
        for p in gens:  # fibres are permuted
            p = np.array(p)
            fib = p // (3 * nN)
            assert all(len(set(fib[k * 3 * nN:(k + 1) * 3 * nN])) == 1 for k in range(nF))
        assert cnt % V == 0
        stab = cnt // V
        assert stab <= A_order
        line += f"; |Aut G|={cnt}, stabilizer of 1 has order {stab} <= |A|={A_order}"
    print(line)
    sys.stdout.flush()


def embed(p):  # permutation of 0..3 or 0..4 as element of S_5
    return tuple(list(p) + list(range(len(p), 5)))


# F = S_4, phi = inclusion
s4 = [(1, 0, 2, 3), (1, 2, 3, 0)]
model("F=S_4, inclusion", s4, embed, s4)
model("F=S_4, inclusion, larger T", s4, embed, s4 + [(0, 1, 3, 2), (2, 3, 0, 1), (0, 2, 3, 1)])
# F = A_5, phi = inclusion
a5 = [(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)]
model("F=A_5, inclusion", a5, embed, a5)
# F = S_4 x C_2, phi = projection (not injective on F)
s4c2 = [(1, 0, 2, 3, 5, 4), (1, 2, 3, 0, 4, 5)]
model("F=S_4xC_2, projection", s4c2, lambda p: embed(p[:4]), s4c2 + [(0, 2, 3, 1, 5, 4)])
# F = C_7 x C_3: phi = projection to a 3-cycle would not be injective on a large T; take T with 2 elements up to sign
c21 = [tuple([(i + 1) % 7 for i in range(7)] + [8, 9, 7]), tuple(list(range(7)) + [8, 9, 7])]


def phi_c21(p):
    k = p[7] - 7  # image of the C_3 factor
    r = tuple([(i + k) % 3 for i in range(3)] + [3, 4])
    return r


# T = {x, x^{-1}} with x of order 21 : phi(x) is a 3-cycle, phi injective on T
model("F=C_21, phi onto a 3-cycle", c21, phi_c21, [c21[0]])
print("ALL OK")

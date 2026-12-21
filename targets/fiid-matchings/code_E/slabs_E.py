"""Constructor E (fiid-matchings / N196): exact and certified tools for slabs of two-ended Cayley graphs.

Gamma = Z x|_phi Delta, Delta a finite group given by a multiplication table, phi in Aut(Delta).  Elements (n, d) mean t^n d
with t d t^-1 = phi(d), so (n, d)(m, e) = (n + m, phi^-m(d) e).  pi(n, d) = n.  Cay(Gamma, S) has edges {g, g s}, s in S.
Slab_l = subgraph induced on levels 1..l;  P = {l : Slab_l has a perfect matching}.

Certificates.
  * "l in P": the Tutte matrix with random entries mod a prime has nonzero determinant (this proves that the Tutte
    determinant is a nonzero polynomial, hence a perfect matching exists), or an explicit perfect matching (blossom).
  * "l not in P": an explicit Tutte barrier U (a union of levels, from the Gallai-Edmonds decomposition) with
    odd(Slab - U) > |U|, counted exactly by a component search.
Everything printed as a certificate is checked exactly; randomness only affects which candidate barrier is tried.
"""

import itertools
import math
import random

import numpy as np

PRIME = 2147483629  # prime < 2^31, so products of two residues fit in int64


# ------------------------------------------------------------------------------------------------------------------------
# finite groups from permutations
# ------------------------------------------------------------------------------------------------------------------------

def pcomp(a, b):  # (a b)(i) = a(b(i))
    return tuple(a[b[i]] for i in range(len(a)))


def pinv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


class FiniteGroup:
    def __init__(self, gens):
        k = len(gens[0])
        e = tuple(range(k))
        elems = [e]
        seen = {e}
        i = 0
        while i < len(elems):
            x = elems[i]
            i += 1
            for g in gens:
                y = pcomp(x, g)
                if y not in seen:
                    seen.add(y)
                    elems.append(y)
        self.perms = elems
        self.n = len(elems)
        self.idx = {p: j for j, p in enumerate(elems)}
        self.e = 0
        self.mul = [[self.idx[pcomp(a, b)] for b in elems] for a in elems]
        self.inv = [self.idx[pinv(a)] for a in elems]
        self.gens = [self.idx[g] for g in gens]
        self.order = []
        for a in range(self.n):
            x, o = a, 1
            while x != self.e:
                x, o = self.mul[x][a], o + 1
            self.order.append(o)

    def subgroup(self, gens):
        H = {self.e}
        frontier = [self.e]
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = self.mul[x][g]
                    if y not in H:
                        H.add(y)
                        new.append(y)
            frontier = new
        return H

    def small_gen_set(self):
        """A generating set of size <= 3 (greedy)."""
        best = None
        for r in (1, 2, 3):
            for gens in itertools.combinations(range(1, self.n), r):
                if len(self.subgroup(gens)) == self.n:
                    return list(gens)
        return best

    def automorphisms(self, limit=None):
        """All automorphisms, as lists phi[x]."""
        gens = self.small_gen_set() or []
        if not gens:
            return [list(range(self.n))]
        # words for each element in terms of gens (BFS)
        word = {self.e: []}
        frontier = [self.e]
        while frontier:
            new = []
            for x in frontier:
                for gi, g in enumerate(gens):
                    y = self.mul[x][g]
                    if y not in word:
                        word[y] = word[x] + [gi]
                        new.append(y)
            frontier = new
        auts = []
        cands = [[y for y in range(self.n) if self.order[y] == self.order[g]] for g in gens]
        for imgs in itertools.product(*cands):
            phi = [None] * self.n
            for x, w in word.items():
                y = self.e
                for gi in w:
                    y = self.mul[y][imgs[gi]]
                phi[x] = y
            if len(set(phi)) != self.n:
                continue
            ok = all(phi[self.mul[a][b]] == self.mul[phi[a]][phi[b]] for a in range(self.n) for b in range(self.n))
            if ok:
                auts.append(phi)
                if limit and len(auts) >= limit:
                    break
        return auts


class TwoEnded:
    """Gamma = Z x|_phi Delta."""

    def __init__(self, D, phi):
        self.D = D
        self.m = D.n
        self.phi = list(phi)
        ident = list(range(self.m))
        self.pows = [ident]
        x = self.phi[:]
        while x != ident:
            self.pows.append(x)
            x = [self.phi[i] for i in x]
        self.r = len(self.pows)  # order of phi

    def phi_pow(self, k, d):
        return self.pows[k % self.r][d]

    def mul(self, g, h):
        (n, d), (k, e) = g, h
        return (n + k, self.D.mul[self.phi_pow(-k, d)][e])

    def inv(self, g):
        n, d = g
        # (n,d)(-n,x) = (0, phi^{n}(d) x) = 1  =>  x = phi^n(d)^-1
        return (-n, self.D.inv[self.phi_pow(n, d)])

    def word_value(self, word):
        x = (0, self.D.e)
        for s in word:
            x = self.mul(x, s)
        return x


def symmetrize(G, gens):
    S = set()
    for g in gens:
        S.add(g)
        S.add(G.inv(g))
    S.discard((0, G.D.e))
    return sorted(S)


def generates(G, S):
    """Exact: <S> = Gamma iff gcd of levels is 1 and the subgroup <S> cap Delta is Delta (Schreier generators)."""
    g = 0
    for s in S:
        g = math.gcd(g, s[0])
    if g != 1:
        return False
    return len(kernel(G, S)) == G.m


def kernel(G, S):
    """<S> cap Delta (exact), assuming gcd of levels of S is 1 ... or any gcd g >= 1."""
    g = 0
    for s in S:
        g = math.gcd(g, s[0])
    if g == 0:
        return G.D.subgroup([s[1] for s in S])
    # find h0 in <S> of level g via BFS on levels in a window; then Schreier generators
    # BFS over group elements with |level| <= W is finite; collect an element of level g
    W = 4 * max(abs(s[0]) for s in S) + 4
    start = (0, G.D.e)
    seen = {start}
    stack = [start]
    h0 = None
    while stack and h0 is None:
        x = stack.pop()
        for s in S:
            y = G.mul(x, s)
            if abs(y[0]) <= W and y not in seen:
                seen.add(y)
                stack.append(y)
                if y[0] == g:
                    h0 = y
                    break
    assert h0 is not None
    # Schreier: K = <S> cap Delta is generated by s * h0^{-(level(s)/g)} and closed under conjugation by h0
    def power(x, k):
        r = (0, G.D.e)
        base = x if k >= 0 else G.inv(x)
        for _ in range(abs(k)):
            r = G.mul(r, base)
        return r
    gens = set()
    for s in S:
        y = G.mul(s, power(h0, -(s[0] // g)))
        assert y[0] == 0
        gens.add(y[1])
    frontier = list(gens)
    while frontier:
        new = []
        for d in frontier:
            c = G.mul(G.mul(h0, (0, d)), G.inv(h0))
            if c[1] not in gens:
                gens.add(c[1])
                new.append(c[1])
        frontier = new
    return G.D.subgroup(list(gens))


def is_bipartite(G, S):
    """Exact: Cay(Gamma,S) is bipartite iff there is a homomorphism f: Gamma -> Z/2 with f(S) = 1.
    Homomorphisms Gamma -> Z/2: f(n,d) = a n + chi(d) with chi: Delta -> Z/2 a phi-invariant homomorphism."""
    D = G.D
    chis = []
    # all homomorphisms Delta -> Z/2: kernels are index-<=2 subgroups; brute force over values on generators
    gens = D.small_gen_set() or []
    word = {D.e: []}
    frontier = [D.e]
    while frontier:
        new = []
        for x in frontier:
            for gi, g in enumerate(gens):
                y = D.mul[x][g]
                if y not in word:
                    word[y] = word[x] + [gi]
                    new.append(y)
        frontier = new
    for vals in itertools.product((0, 1), repeat=len(gens)):
        chi = [sum(vals[gi] for gi in word[x]) % 2 for x in range(D.n)]
        if all(chi[D.mul[a][b]] == (chi[a] + chi[b]) % 2 for a in range(D.n) for b in range(D.n)):
            if all(chi[G.phi[x]] == chi[x] for x in range(D.n)):
                chis.append(chi)
    for chi in chis:
        for a in (0, 1):
            if all((a * s[0] + chi[s[1]]) % 2 == 1 for s in S):
                return True
    return False


def level_parity_bipartite(S):
    return all(s[0] % 2 for s in S)


# ------------------------------------------------------------------------------------------------------------------------
# slabs, Tutte ranks, Gallai-Edmonds by levels, exact barrier checks
# ------------------------------------------------------------------------------------------------------------------------

def slab_graph(G, S, levels):
    levels = sorted(levels)
    V = [(n, d) for n in levels for d in range(G.m)]
    pos = {v: i for i, v in enumerate(V)}
    E = set()
    for v in V:
        for s in S:
            w = G.mul(v, s)
            if w in pos and w != v:
                a, b = pos[v], pos[w]
                E.add((min(a, b), max(a, b)))
    return V, sorted(E)


def tutte_rank(n, E, rng, keep=None):
    """Rank mod PRIME of a random specialisation of the Tutte matrix restricted to the index set keep."""
    if keep is None:
        keep = list(range(n))
    loc = {v: i for i, v in enumerate(keep)}
    k = len(keep)
    A = np.zeros((k, k), dtype=np.int64)
    for (u, v) in E:
        if u in loc and v in loc:
            x = rng.randrange(1, PRIME)
            A[loc[u], loc[v]] = x
            A[loc[v], loc[u]] = PRIME - x
    return rank_mod_p(A)


def rank_mod_p(A):
    A = A.copy() % PRIME
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r == rows:
            break
        piv = np.nonzero(A[r:, c])[0]
        if len(piv) == 0:
            continue
        p = r + piv[0]
        if p != r:
            A[[r, p]] = A[[p, r]]
        inv = pow(int(A[r, c]), PRIME - 2, PRIME)
        A[r] = (A[r] * inv) % PRIME
        f = A[:, c].copy()
        f[r] = 0
        nz = np.nonzero(f)[0]
        if len(nz):
            A[nz] = (A[nz] - (f[nz, None] * A[r][None, :]) % PRIME) % PRIME
        r += 1
    return r


def has_pm_cert(n, E, rng, trials=2):
    """True only with a certificate (nonzero Tutte determinant mod p); False means 'no certificate found'."""
    if n % 2:
        return False
    for _ in range(trials):
        if tutte_rank(n, E, rng) == n:
            return True
    return False


def components(n, E, removed):
    adj = [[] for _ in range(n)]
    for u, v in E:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    comps = []
    for s in range(n):
        if removed[s] or seen[s]:
            continue
        seen[s] = True
        stack, comp = [s], [s]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if not removed[w] and not seen[w]:
                    seen[w] = True
                    stack.append(w)
                    comp.append(w)
        comps.append(comp)
    return comps


def ge_levels(G, S, levels, rng, trials=2):
    """Gallai-Edmonds decomposition of the slab on `levels`, by levels (D, A, C are unions of levels because left
    multiplication by Delta is a group of automorphisms acting transitively on each level).  Returns (word, nu2, cert)
    where word[n] in 'DAC', nu2 = 2 nu (randomised rank, maximised over trials) and cert = exact deficiency of the barrier
    A (odd(Slab - A) - |A|), which equals the deficiency |V| - 2 nu when the decomposition is correct."""
    V, E = slab_graph(G, S, levels)
    n = len(V)
    nu2 = max(tutte_rank(n, E, rng) for _ in range(trials))
    lv = sorted(levels)
    inD = {}
    for L in lv:
        v = V.index((L, G.D.e))
        keep = [i for i in range(n) if i != v]
        r = max(tutte_rank(n, E, rng, keep) for _ in range(trials))
        inD[L] = (r == nu2)
    Dset = {L for L in lv if inD[L]}
    adjL = set()
    for L in Dset:
        for s in S:
            L2 = L + s[0]
            if L2 in inD and L2 not in Dset:
                adjL.add(L2)
    word = {L: ('D' if L in Dset else 'A' if L in adjL else 'C') for L in lv}
    removed = [V[i][0] in adjL for i in range(n)]
    comps = components(n, E, removed)
    odd = sum(1 for c in comps if len(c) % 2)
    cert = odd - sum(removed)
    return word, nu2, cert, n


def loop_group(G, S, J, base):
    """h_J: the set {d : (base, d) in the component of (base, e) in the subgraph induced on the levels J}."""
    J = set(J)
    start = (base, G.D.e)
    seen = {start}
    stack = [start]
    while stack:
        x = stack.pop()
        for s in S:
            y = G.mul(x, s)
            if y[0] in J and y not in seen:
                seen.add(y)
                stack.append(y)
    return sorted(d for (n, d) in seen if n == base), len(seen)


def compute_P(G, S, lmax, rng, odd_only=False, stop_at_odd=False):
    P = []
    for l in range(1, lmax + 1):
        if odd_only and l % 2 == 0:
            continue
        V, E = slab_graph(G, S, range(1, l + 1))
        if has_pm_cert(len(V), E, rng):
            P.append(l)
            if stop_at_odd and l % 2 == 1:
                break
    return P


# ------------------------------------------------------------------------------------------------------------------------
# explicit perfect matchings (Edmonds' blossom algorithm; copied from code_hostile_B/za4_slabs_exact.py)
# ------------------------------------------------------------------------------------------------------------------------

def max_matching(n, adj):
    match = [-1] * n

    def find_path(root):
        used = [False] * n
        p = [-1] * n
        base = list(range(n))
        used[root] = True
        q = [root]
        qi = 0

        def lca(a, b):
            seen = [False] * n
            while True:
                a = base[a]
                seen[a] = True
                if match[a] == -1:
                    break
                a = p[match[a]]
            while True:
                b = base[b]
                if seen[b]:
                    return b
                b = p[match[b]]

        def mark(v, b, child, blossom):
            while base[v] != b:
                blossom[base[v]] = blossom[base[match[v]]] = True
                p[v] = child
                child = match[v]
                v = p[match[v]]

        while qi < len(q):
            v = q[qi]
            qi += 1
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    cb = lca(v, to)
                    blossom = [False] * n
                    mark(v, cb, to, blossom)
                    mark(to, cb, v, blossom)
                    for i in range(n):
                        if blossom[base[i]]:
                            base[i] = cb
                            if not used[i]:
                                used[i] = True
                                q.append(i)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        return to, p
                    used[match[to]] = True
                    q.append(match[to])
        return -1, p

    for i in range(n):
        if match[i] == -1:
            v, p = find_path(i)
            while v != -1:
                pv = p[v]
                ppv = match[pv]
                match[v] = pv
                match[pv] = v
                v = ppv
    return match


def explicit_pm(n, E):
    adj = [[] for _ in range(n)]
    for u, v in E:
        adj[u].append(v)
        adj[v].append(u)
    m = max_matching(n, adj)
    if any(x == -1 for x in m):
        return None
    pairs = sorted({(min(i, m[i]), max(i, m[i])) for i in range(n)})
    Es = set(E)
    assert all(p in Es for p in pairs) and len(pairs) * 2 == n
    return pairs


# ------------------------------------------------------------------------------------------------------------------------
# a library of small groups Delta of even order (permutation generators)
# ------------------------------------------------------------------------------------------------------------------------

def cyc(k, shift=1):
    return tuple((i + shift) % k for i in range(k))


GROUPS = {
    "C2": [(1, 0)],
    "C4": [cyc(4)],
    "V4": [(1, 0, 3, 2), (2, 3, 0, 1)],
    "C6": [cyc(6)],
    "S3": [(1, 0, 2), (1, 2, 0)],
    "C8": [cyc(8)],
    "C2xC4": [(1, 2, 3, 0, 4, 5), (0, 1, 2, 3, 5, 4)],
    "D4": [(1, 2, 3, 0), (0, 3, 2, 1)],
    "Q8": [(1, 2, 3, 0, 5, 6, 7, 4), (4, 7, 6, 5, 2, 1, 0, 3)],
    "C2^3": [(1, 0, 2, 3, 4, 5), (0, 1, 3, 2, 4, 5), (0, 1, 2, 3, 5, 4)],
    "C10": [cyc(10)],
    "D5": [cyc(5), (0, 4, 3, 2, 1)],
    "A4": [(1, 2, 0, 3), (1, 0, 3, 2)],
    "D6": [cyc(6), (0, 5, 4, 3, 2, 1)],
    "C12": [cyc(12)],
    "Dic3": [(1, 2, 0, 3, 4, 5, 6), (0, 2, 1, 4, 5, 6, 3)],  # C3 x| C4 (an element of order 4 inverting a 3-cycle)
    "C2xC6": [cyc(6) + (6, 7), tuple(range(6)) + (7, 6)],
    "C3xS3": [(1, 2, 0, 3, 4, 5), (0, 1, 2, 4, 3, 5), (0, 1, 2, 4, 5, 3)],
    "S4": [(1, 2, 3, 0), (1, 0, 2, 3)],
    "C2xA4": [(1, 2, 0, 3, 4, 5), (1, 0, 3, 2, 4, 5), (0, 1, 2, 3, 5, 4)],
    "C7xC2": [cyc(7) + (7, 8), tuple(range(7)) + (8, 7)],
}

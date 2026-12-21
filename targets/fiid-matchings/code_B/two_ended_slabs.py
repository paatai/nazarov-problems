"""Numerical evidence (not proof) for constructor_B.md, Proposition 4.3 / Remark 4.4 (two-ended groups, |Delta| even).

Gamma = Z x|_phi Delta (Delta a small permutation group, phi = conjugation by a permutation normalising Delta), elements
(n, d) = t^n d with t d t^-1 = phi(d), so (n, d)(m, e) = (n + m, phi^-m(d) e).  For random finite symmetric generating sets
S without elements of even order, compute
  P = { l <= LMAX : the subgraph of Cay(Gamma, S) induced on the levels 1..l has a perfect matching }
and gcd(P).  By Proposition 4.3, gcd(P) = 1 implies that Cay(Gamma, S) has an FIID perfect matching.
Perfect matchings are detected by the Tutte matrix with random entries modulo a prime (Lovasz): a nonzero determinant proves
that a perfect matching exists; a zero determinant is wrong with probability <= (#vertices)/PRIME per test (two tests are run).
"""

import math
import random
from itertools import product

import numpy as np

PRIME = 2147483629  # prime < 2^31
LMAX = 7


def compose(a, b):  # (a*b)(i) = a(b(i))
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def closure(gens):
    k = len(gens[0])
    e = tuple(range(k))
    elems = {e}
    frontier = [e]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = compose(x, g)
                if y not in elems:
                    elems.add(y)
                    new.append(y)
        frontier = new
    return sorted(elems)


def order(a):
    e = tuple(range(len(a)))
    x, n = a, 1
    while x != e:
        x, n = compose(x, a), n + 1
    return n


class TwoEnded:
    def __init__(self, gens, p):
        self.D = closure(gens)
        self.idx = {d: i for i, d in enumerate(self.D)}
        pinv = inverse(p)
        phi = [self.idx[compose(compose(p, d), pinv)] for d in self.D]
        assert sorted(phi) == list(range(len(self.D))), "p must normalise Delta"
        self.phipow = {0: list(range(len(self.D)))}
        self.phi = phi
        self.ordphi = 1
        x = phi[:]
        while x != list(range(len(self.D))):
            x = [phi[i] for i in x]
            self.ordphi += 1
        for m in range(1, self.ordphi):
            self.phipow[m] = [phi[i] for i in self.phipow[m - 1]]
        self.mul_D = [[self.idx[compose(a, b)] for b in self.D] for a in self.D]
        self.e = self.idx[tuple(range(len(gens[0])))]
        self.ordD = [order(d) for d in self.D]
        self.invD = [self.idx[inverse(d)] for d in self.D]

    def phi_m(self, m, d):
        return self.phipow[m % self.ordphi][d]

    def mul(self, g, h):
        (n, d), (m, e) = g, h
        return (n + m, self.mul_D[self.phi_m(-m, d)][e])

    def inv(self, g):
        n, d = g
        return (-n, self.phi_m(n, self.invD[d]))


def has_pm(vertices, edges, rng):
    n = len(vertices)
    if n % 2:
        return False
    pos = {v: i for i, v in enumerate(vertices)}
    for _ in range(2):
        A = np.zeros((n, n), dtype=np.int64)
        for u, v in edges:
            x = rng.randrange(1, PRIME)
            A[pos[u], pos[v]] = x
            A[pos[v], pos[u]] = PRIME - x
        det_nonzero = True
        for k in range(n):
            piv = np.nonzero(A[k:, k])[0]
            if len(piv) == 0:
                det_nonzero = False
                break
            r = k + piv[0]
            if r != k:
                A[[k, r]] = A[[r, k]]
            inv = pow(int(A[k, k]), PRIME - 2, PRIME)
            f = (A[k + 1:, k] * inv) % PRIME
            A[k + 1:, k:] = (A[k + 1:, k:] - (f[:, None] * A[k, k:][None, :]) % PRIME) % PRIME
        if det_nonzero:
            return True
    return False


def slab(G, S, lo, hi):
    V = [(n, d) for n in range(lo, hi + 1) for d in range(len(G.D))]
    Vs = set(V)
    E = set()
    for g in V:
        for s in S:
            h = G.mul(g, s)
            if h in Vs and h != g:
                E.add((min(g, h), max(g, h)))
    return V, E


def generates(G, S, W=12):
    start = (0, G.e)
    seen = {start}
    stack = [start]
    while stack:
        g = stack.pop()
        for s in S:
            h = G.mul(g, s)
            if abs(h[0]) <= W and h not in seen:
                seen.add(h)
                stack.append(h)
    return all((0, d) in seen for d in range(len(G.D))) and (1, G.e) in seen


def bipartite(G, S, L=30):
    V, E = slab(G, S, 0, L)
    adj = {v: [] for v in V}
    for u, v in E:
        adj[u].append(v)
        adj[v].append(u)
    col = {}
    for v0 in V:
        if v0 in col:
            continue
        col[v0] = 0
        stack = [v0]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in col:
                    col[w] = 1 - col[u]
                    stack.append(w)
                elif col[w] == col[u]:
                    return False
    return True


def window_component(G, T, W=16):
    """Elements of <T> with |level| <= W reachable inside the window, with a 2-colouring; flag odd cycles."""
    start = (0, G.e)
    col = {start: 0}
    stack = [start]
    odd = False
    while stack:
        g = stack.pop()
        for s in T:
            h = G.mul(g, s)
            if abs(h[0]) > W:
                continue
            if h not in col:
                col[h] = 1 - col[g]
                stack.append(h)
            elif col[h] == col[g]:
                odd = True
    return col, odd


def covered(G, S):
    """Return a reason if some symmetric T in S gives a sub-Cayley graph with a known FIID perfect matching (Prop. 1 of
    constructor_A): <T> finite of even order (finite vertex-transitive graphs of even order have perfect matchings), or <T>
    infinite with |<T> cap Delta| even and Cay(<T>,T) bipartite (BKS Thm 1.4) or <T> abelian (Weilacher).  Finite subgroups lie in
    Delta, so Theorem 3.1 never applies here."""
    pairs = []
    for s in S:
        if not any(s in p for p in pairs):
            pairs.append({s, G.inv(s)})
    for mask in range(1, 2 ** len(pairs)):
        T = sorted(set().union(*[pairs[i] for i in range(len(pairs)) if mask >> i & 1]))
        comp, odd = window_component(G, T)
        if all(s[0] == 0 for s in T):
            if len(comp) % 2 == 0:
                return "finite even subgroup", T
            continue
        kernel = sum(1 for g in comp if g[0] == 0)
        if kernel % 2:
            continue
        abelian = all(G.mul(s, u) == G.mul(u, s) for s in T for u in T)
        if abelian or not odd:
            return ("abelian" if abelian else "bipartite") + " infinite subgroup with even kernel", T
    return None


GROUPS = {
    "C4, phi=inversion": ([(1, 2, 3, 0)], (0, 3, 2, 1)),
    "V4, phi of order 3": ([(1, 0, 3, 2), (2, 3, 0, 1)], (0, 2, 3, 1)),
    "V4, phi = id": ([(1, 0, 3, 2), (2, 3, 0, 1)], (0, 1, 2, 3)),
    "S3, phi inner": ([(1, 0, 2), (1, 2, 0)], (1, 0, 2)),
    "C6, phi=inversion": ([(1, 2, 3, 4, 5, 0)], (0, 5, 4, 3, 2, 1)),
    "D4, phi inner": ([(1, 2, 3, 0), (0, 3, 2, 1)], (1, 2, 3, 0)),
    "A4, phi outer": ([(1, 2, 0, 3), (1, 0, 3, 2)], (1, 0, 2, 3)),
    "A4, phi = id": ([(1, 2, 0, 3), (1, 0, 3, 2)], (0, 1, 2, 3)),
    "C2^3, phi of order 3": ([(1, 0, 2, 3, 4, 5), (0, 1, 3, 2, 4, 5), (0, 1, 2, 3, 5, 4)], (2, 3, 4, 5, 0, 1)),
}


def random_S(G, rng):
    k = rng.randint(2, 4)
    S = set()
    for _ in range(k):
        while True:
            n = rng.choice([-2, -1, 0, 1, 1, 2])
            d = rng.randrange(len(G.D))
            if n == 0 and (d == G.e or G.ordD[d] % 2 == 0):
                continue
            break
        g = (n, d)
        S.add(g)
        S.add(G.inv(g))
    return sorted(S)


def gcd_list(P):
    g = 0
    for l in P:
        g = math.gcd(g, l)
    return g


def main():
    rng = random.Random(4242)
    keys = ["nonbip", "nonbip_gcd1", "uncov", "uncov_gcd1", "bip", "bip_gcd1"]
    total = dict.fromkeys(keys, 0)
    bad, uncovered_examples = [], []
    for name, (gens, p) in GROUPS.items():
        G = TwoEnded(gens, p)
        assert len(G.D) % 2 == 0
        tried = 0
        stats = dict.fromkeys(keys, 0)
        while tried < 40:
            S = random_S(G, rng)
            if not generates(G, S):
                continue
            tried += 1
            P = [l for l in range(1, LMAX + 1) if has_pm(*slab(G, S, 1, l), rng)]
            g = gcd_list(P)
            if bipartite(G, S):
                stats["bip"] += 1
                stats["bip_gcd1"] += g == 1
                continue
            stats["nonbip"] += 1
            stats["nonbip_gcd1"] += g == 1
            if covered(G, S) is None:
                stats["uncov"] += 1
                stats["uncov_gcd1"] += g == 1
                uncovered_examples.append((name, S, P))
            if g != 1:
                bad.append((name, S, P))
        for k in total:
            total[k] += stats[k]
        print(f"{name:24s} |Delta|={len(G.D):2d}: non-bipartite {stats['nonbip_gcd1']}/{stats['nonbip']} with gcd(P)=1 "
              f"(not covered by known results: {stats['uncov_gcd1']}/{stats['uncov']}); "
              f"bipartite {stats['bip_gcd1']}/{stats['bip']}")
    print("TOTAL:", total)
    if bad:
        print("non-bipartite examples with gcd(P) != 1 (within l <= %d):" % LMAX)
        for name, S, P in bad:
            print("  ", name, "S =", S, "P =", P)
    print("first uncovered non-bipartite examples (level, index of Delta element):")
    for name, S, P in uncovered_examples[:6]:
        print("  ", name, "S =", S, "P =", P)
    # Z x A4 with S = {(+-1, 1), (0, c^+-1), (+-2, v)}: covered, since T = {(+-1,1), (+-2,v)} gives a bipartite Cay(Z x C2, T)
    gens, p = GROUPS["A4, phi = id"]
    G = TwoEnded(gens, p)
    c = G.idx[(1, 2, 0, 3)]
    v = G.idx[(1, 0, 3, 2)]
    S = sorted({(1, G.e), (-1, G.e), (0, c), (0, G.invD[c]), (2, v), G.inv((2, v))})
    assert generates(G, S) and not bipartite(G, S)
    print("Z x A4 example: covered =", covered(G, S))
    # Z x A4 with S = {(+-1, c), (0, c'^+-1)}, c, c' 3-cycles generating A4
    c2 = G.idx[(0, 2, 3, 1)]
    S = sorted({(1, c), G.inv((1, c)), (0, c2), (0, G.invD[c2])})
    assert generates(G, S) and not bipartite(G, S)
    P = [l for l in range(1, LMAX + 1) if has_pm(*slab(G, S, 1, l), rng)]
    print("Z x A4, S = {(+-1,c),(0,c'^+-1)}: covered =", covered(G, S), " P =", P)
    print("ALL CHECKS PASSED" if not bad else "SOME NON-BIPARTITE EXAMPLE HAS gcd(P) != 1")


if __name__ == "__main__":
    main()

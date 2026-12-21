# Paper audit 2, own code. Section 8 (Lemma 8.1, Theorems 8.2, 8.3, 8.4, Remark 8.5).
import itertools
import random
import sys
from pysat.solvers import Cadical153

sys.setrecursionlimit(100000)


def colourable(n, edges, k):
    v = lambda x, c: x * k + c + 1
    with Cadical153() as s:
        for x in range(n):
            s.add_clause([v(x, c) for c in range(k)])
        for x, y in edges:
            if x == y:
                return None
            for c in range(k):
                s.add_clause([-v(x, c), -v(y, c)])
        return s.solve()


# ---------- Lemma 8.1: largest |I| for given K, |W|
def max_equal(K, W):
    best = -1
    # choose for each v in W a pair (l, r); constraint l_v != r_w for v != w; search over multisets of pairs
    pairs = list(itertools.product(range(K), repeat=2))

    def rec(i, start, Ls, Rs, eq):
        nonlocal best
        if i == W:
            best = max(best, eq)
            return
        for p in range(start, len(pairs)):
            l, r = pairs[p]
            if l in Rs or r in Ls:
                continue
            rec(i + 1, p, Ls | {l}, Rs | {r}, eq + (l == r))

    rec(0, 0, frozenset(), frozenset(), 0)
    return best


# ---------- Theorem 8.2 on random actions
def th82(rng, trials=200):
    cnt = {}
    done = 0
    while done < trials:
        n = rng.randint(4, 40)
        a, b = list(range(n)), list(range(n))
        rng.shuffle(a), rng.shuffle(b)
        comp = lambda p, q: [q[i] for i in p]
        inv = lambda p: sorted(range(n), key=p.__getitem__)
        a2 = comp(a, a)
        S = [a, comp(a2, a)]
        p, q = b, inv(b)
        x, y = list(range(n)), list(range(n))
        for _ in range(3):
            x, y = comp(x, p), comp(y, q)
            S += [comp(x, a2), comp(y, a2)]
        if any(s[i] == i for s in S for i in range(n)):
            continue
        E = {(min(i, s[i]), max(i, s[i])) for s in S for i in range(n)}
        r = colourable(n, E, 3)
        assert r is False
        cnt[r] = cnt.get(r, 0) + 1
        done += 1
    print("Theorem 8.2: random actions of F_2 without fixed points of S_0, 3-colourable:", cnt)


# ---------- Theorem 8.3
def directions(n):
    D = []
    for h in itertools.product((-1, 0, 1), repeat=n):
        if any(h) and tuple(-x for x in h) not in D:
            D.append(h)
    return D


def lemma32a(x, y):
    if x != y:
        return x, y
    p, q = [c for c in range(3) if c != x][:2]
    return p, q


def th83(n, rng, trials):
    D = directions(n)
    assert len(D) == (3 ** n - 1) // 2
    V = list(itertools.product((0, 1), repeat=n))
    add = lambda x, h: tuple((i + j) % 2 for i, j in zip(x, h))
    memo = {(): {x: rng.randrange(3) for x in V}}

    def Phi(h, psi):
        r = {}
        for x in V:
            if x not in r:
                y = add(x, h)
                assert y != x
                r[x], r[y] = lemma32a(psi[x], psi[y])
        return r

    def psi(w):
        if w not in memo:
            memo[w] = Phi(D[w[-1][0]], psi(w[:-1]))
        return memo[w]

    def rmul(w, h, j):
        if w and w[-1][0] == h:
            e = w[-1][1] + j
            return w[:-1] + (((h, e),) if e else ())
        return w + ((h, j),)

    bad = 0
    m = 8 ** n
    for _ in range(trials):
        w = ()
        for _ in range(rng.randint(0, 7)):
            w = rmul(w, rng.randrange(len(D)), rng.choice([-1, 1]) * rng.randint(1, 5))
        for h in range(len(D)):
            js = {1, 2, m, rng.randint(1, m)}
            if w and w[-1][0] == h and w[-1][1] < 0:
                js.add(-w[-1][1])
            for j in js:
                w2 = rmul(w, h, j)
                for x in V:
                    bad += psi(w)[x] == psi(w2)[add(x, D[h])]
    pts = set(V)
    assert all(tuple(b - a for a, b in zip(x, y)) in D or tuple(a - b for a, b in zip(x, y)) in D
               for x, y in itertools.combinations(V, 2))
    print(f"Theorem 8.3, n={n}: |D|={len(D)}, colouring rule, bad edges {bad}")
    assert bad == 0


def th83_action(rng, q, p):
    D = directions(2)
    n = q * p * p
    E = set()
    idx = lambda y, x: y * p * p + (x[0] % p) * p + (x[1] % p)
    for h in D:
        c = list(range(q))
        rng.shuffle(c)  # c lists the q-cycle
        for i in range(q):
            for j in range(1, 65):
                for x in itertools.product(range(p), repeat=2):
                    u, v = idx(c[i], x), idx(c[(i + j) % q], (x[0] + h[0], x[1] + h[1]))
                    E.add((min(u, v), max(u, v)))
    r = colourable(n, E, 3)
    print(f"Theorem 8.3, n=2, m=64: action on {q} x (Z/{p})^2, vertices {n}, edges {len(E)}, 3-colourable: {r}")
    assert r is False


# ---------- Theorem 8.4: the amalgam <a> *_{a^5=b^m} <b>, normal forms (word, k) = word * t^k
class Gam:
    def __init__(self, m):
        self.m = m
        self.pat = {}

    def rmul(self, g, x, e):
        w, k = g
        N = 5 if x == "a" else self.m
        if w and w[-1][0] == x:
            e += w[-1][1]
            w = w[:-1]
        k += e // N
        e %= N
        return (w + ((x, e),) if e else w), k

    def pattern(self, w):
        """(colour of w t^k for even k, for odd k); colours 0,1,2"""
        if w in self.pat:
            return self.pat[w]
        if not w:
            r = (0, 0)
        else:
            x, e = w[-1]
            p, q = self.pattern(w[:-1])
            if x == "a":
                if p == q:
                    y, z = [c for c in range(3) if c != p]
                    r = {1: y, 2: p, 3: y, 4: z}[e]
                else:
                    z = 3 - p - q
                    r = {1: z, 2: p, 3: q, 4: z}[e]
                r = (r, r)
            else:
                if p == q:
                    y, z = [c for c in range(3) if c != p]
                else:
                    y, z = p, q
                r = (y, z) if e % 2 == 0 else (z, y)
        self.pat[w] = r
        return r

    def f(self, g):
        return self.pattern(g[0])[g[1] % 2]


def th84(m, rng, trials):
    G = Gam(m)
    Sa = [e for e in (1, 4, 6, 9)]
    Sb = [j for j in range(1, 2 * m) if j % 2 and j % m]
    size = 2 * len(Sa) + 2 * len(Sb)
    assert size == 2 * m + 6
    bad = tested = 0
    for _ in range(trials):
        g = ((), rng.randint(-3, 3))
        for _ in range(rng.randint(0, 9)):
            g = G.rmul(g, rng.choice("ab"), rng.randint(-3 * m, 3 * m))
        for x, L in (("a", Sa), ("b", Sb)):
            for e in L:
                tested += 1
                bad += G.f(g) == G.f(G.rmul(g, x, e))
    # homomorphism to Z/10 and the 5-colouring
    kap = {}
    for i in range(5):
        kap[i], kap[i + 5] = 2 * i % 5, (2 * i + 1) % 5
    piS = {(s * e) % 10 for e in Sa for s in (1, -1)} | {(5 * j * s) % 10 for j in Sb for s in (1, -1)}
    assert (5 * m) % 10 == 5 and piS == {1, 9, 4, 6, 5}
    assert all(kap[i] != kap[(i + s) % 10] for i in range(10) for s in piS)
    # the piece in <a>: least number of one-point sets among X_0..X_4 with K colours
    def least(K):
        sets = [frozenset(c) for r in (1, 2) for c in itertools.combinations(range(K), r)]
        best = 9
        for X in itertools.product(sets, repeat=5):
            if all(not (X[i] & X[(i + 1) % 5]) for i in range(5)):
                best = min(best, sum(len(x) == 1 for x in X))
        return best
    # adjacency claim for e_n, o_n
    ok = all(
        (o - e) % 2 == 1 and (o - e) % m and abs(o - e) <= 2 * m - 1
        for n in range(m) for n2 in range(m) if n != n2
        for e in [n if n % 2 == 0 else n + m] for o in [n2 if n2 % 2 else n2 + m]
    )
    print(f"Theorem 8.4, m={m}: |S|={size}, edges tested {tested}, bad {bad}; one-point sets at least "
          f"{least(4)} (4 colours), {least(3)} (3 colours); e_n ~ o_n': {ok}")
    assert bad == 0 and ok


def th84_action(m, c, rng):
    """random action of Gamma_m on 10 m c points with t of order 2"""
    Z = 5 * m * c
    def lifted(r):
        z = list(range(Z))
        rng.shuffle(z)
        P = {}
        for i in range(0, Z, r):
            cyc = z[i:i + r]
            tw = [rng.randrange(2) for _ in cyc]
            if sum(tw) % 2 == 0:
                tw[0] ^= 1
            for j, x in enumerate(cyc):
                for s in range(2):
                    P[2 * x + s] = 2 * cyc[(j + 1) % r] + (s ^ tw[j])
        return [P[i] for i in range(2 * Z)]
    a, b = lifted(5), lifted(m)
    n = 2 * Z
    comp = lambda p, q: [q[i] for i in p]
    def pw(p, e):
        r = list(range(n))
        for _ in range(e):
            r = comp(r, p)
        return r
    assert pw(a, 5) == pw(b, m) == [i ^ 1 for i in range(n)]
    S = [pw(a, e) for e in (1, 4, 6, 9)] + [pw(b, j) for j in range(1, 2 * m) if j % 2 and j % m]
    assert all(s[i] != i for s in S for i in range(n))
    E = {(min(i, s[i]), max(i, s[i])) for s in S for i in range(n)}
    r = colourable(n, E, 4)
    print(f"Theorem 8.4, m={m}: random action on {n} points, t of order 2, 4-colourable: {r}")
    assert r is False


if __name__ == "__main__":
    rng = random.Random(841)
    for K, W in [(2, 3), (3, 4), (3, 5), (4, 5), (4, 6), (4, 7), (3, 3), (4, 4)]:
        me = max_equal(K, W)
        print(f"Lemma 8.1: K={K}, |W|={W}: largest number of v with l_v=r_v is {me}" + ("" if W > K else "  (|W| > K is needed)"))
        assert (me <= K - 2) == (W > K)
    th82(rng)
    th83(2, rng, 3000)
    th83(3, rng, 300)
    for m in (5, 7, 9, 11, 15):
        th84(m, rng, 4000)
    for m, c in ((7, 1), (7, 2), (9, 1)):
        th84_action(m, c, rng)
    th83_action(rng, 67, 3)
    print("ALL OK")

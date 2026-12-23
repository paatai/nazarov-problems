# Curated by Paata Ivanisvili
"""Evidence only (not proof).  Claims C1, C2, C4, C7(a).

The 3- resp. k-colourings constructed in blind_reconstruction_A.md are evaluated lazily on random
reduced words of F_2 (resp. F x Z^n) and tested on all generators.  The finite local facts used in the
lower bounds are checked by enumeration.
"""
import itertools
import random

random.seed(12345)


# ---------------------------------------------------------------- free group, syllable form
def mul(x, y):
    """Product of two words given as tuples of (letter, nonzero exponent)."""
    x = list(x)
    for (l, e) in y:
        if x and x[-1][0] == l:
            e2 = x[-1][1] + e
            x.pop()
            if e2:
                x.append((l, e2))
        elif e:
            x.append((l, e))
    return tuple(x)


def word(*syl):
    w = ()
    for s in syl:
        w = mul(w, (s,))
    return w


def inv(w):
    return tuple((l, -e) for (l, e) in reversed(w))


def random_word(n, emax):
    w = ()
    l = random.choice("ab")
    for _ in range(n):
        e = random.randint(1, emax) * random.choice((1, -1))
        w = mul(w, ((l, e),))
        l = "b" if l == "a" else "a"
    return w


def pq(x, y, k):
    """Lemma 5: p != q, p != y, q != x."""
    if x != y:
        return x, y
    o = [c for c in range(k) if c != x]
    return o[0], o[1]


def make_colouring(k, root, children):
    """children(c0, i) -> function n -> colour (the map c_i, i != 0), c0 a function."""
    cache = {}

    def line(w):
        """Colour map n -> f(w a^n) for a word w not ending in a (transversal W)."""
        if w not in cache:
            if not w:
                cache[w] = root
            else:
                assert w[-1][0] == "b"
                i = w[-1][1]
                u = w[:-1]                     # u does not end in b
                e = u[-1][1] if u else 0       # u = w' a^e
                wp = u[:-1] if u else ()
                parent = line(wp)
                cache[w] = children(lambda n, p=parent, e=e: p(n + e), i)
        return cache[w]

    def f(g):
        if g and g[-1][0] == "a":
            return line(g[:-1])(g[-1][1])
        return line(g)(0)

    return f


# ---------------------------------------------------------------- C1
def c1():
    def children(c0, i):
        p, q = pq(c0(0), c0(2), 3)
        r = 3 - p - q
        return lambda n: r if n % 2 else (p if n % 4 == 0 else q)

    root = children(lambda n: 0, 1)
    f = make_colouring(3, root, children)
    S = [word(("a", 1)), word(("a", 3))] + [word(("b", j), ("a", 2)) for j in (-3, -2, -1, 1, 2, 3)]
    full = set(S) | {inv(s) for s in S}
    assert len(full) == 16
    bad = tot = 0
    for _ in range(40000):
        g = random_word(random.randint(0, 9), 6)
        for s in full:
            tot += 1
            bad += f(g) == f(mul(g, s))
    print("C1: edges tested", tot, "monochromatic", bad)
    # local facts
    m = min((u[0] == u[2]) + (u[1] == u[3]) for u in itertools.product(range(3), repeat=4)
            if u[0] != u[1] and u[1] != u[2] and u[2] != u[3] and u[0] != u[3])
    M = 0
    for x in itertools.product(range(3), repeat=4):
        for y in itertools.product(range(3), repeat=4):
            if all(x[i] != y[j] for i in range(4) for j in range(4) if i != j):
                M = max(M, sum(x[i] == y[i] for i in range(4)))
    print("C1: min(#u0=u2 + #u1=u3) =", m, "(>=1); max #{x_i=y_i} =", M, "(<=1)")
    print("C1: images in Z/4:", sorted({(sum(e for l, e in s if l == "a")) % 4 for s in full}))


# ---------------------------------------------------------------- C2 / C4
def interpolate(pres, k):
    """Lemma 6 for a finite dict pres: position -> colour, gaps >= 2; returns a function on Z."""
    pos = sorted(pres)
    vals = {}
    for z, z2 in zip(pos, pos[1:]):
        vals[z] = pres[z]
        for n in range(z + 1, z2):
            forb = {vals[n - 1]} | ({pres[z2]} if n == z2 - 1 else set())
            vals[n] = min(c for c in range(k) if c not in forb)
    vals[pos[-1]] = pres[pos[-1]]
    lo, hi = pos[0], pos[-1]
    l0, l1 = pres[lo], (pres[lo] + 1) % k
    h0, h1 = pres[hi], (pres[hi] + 1) % k

    def c(n):
        if n < lo:
            return l1 if (lo - n) % 2 else l0
        if n > hi:
            return h1 if (n - hi) % 2 else h0
        return vals[n]
    return c


def c2(k, K, trials):
    m = K ** 3

    def children(c0, i):
        pres = {0: (c0(0) + i) % k}
        for d in range(2, K):
            p, q = pq(c0(d * d), c0(d * d + d), k)
            pres[d * d], pres[d * d + d] = p, q
        return interpolate(pres, k)

    root = interpolate({0: 0}, k)
    f = make_colouring(k, root, children)
    S = [word(("a", 1))] + [word(("b", j)) for j in range(1, k)]
    S += [word(("a", -d * d), ("b", K * j), ("a", d * d + d)) for d in range(2, K) for j in range(1, m + 1)]
    full = set(S) | {inv(s) for s in S}
    zero = [s for s in full if sum(e for _, e in s) % K == 0]
    bad = tot = 0
    for _ in range(trials):
        g = random_word(random.randint(0, 7), 2 * K * K)
        fg = f(g)
        for s in full:
            tot += 1
            bad += fg == f(mul(g, s))
    print(f"C2: (k,K)=({k},{K}) |S|={len(full)} edges tested {tot} monochromatic {bad}; generators killed in Z/K: {len(zero)}")


def c4(dmax, jmax, trials):
    def children(c0, i):
        pres = {}
        for d in range(2, dmax + 1):
            p, q = pq(c0(d * d), c0(d * d + d), 3)
            pres[d * d], pres[d * d + d] = p, q
        return interpolate(pres, 3)

    f = make_colouring(3, interpolate({0: 0}, 3), children)
    S = [word(("a", 1))] + [word(("a", -d * d), ("b", j), ("a", d * d + d))
                            for d in range(2, dmax + 1) for j in range(1, jmax + 1)]
    full = set(S) | {inv(s) for s in S}
    bad = tot = 0
    for _ in range(trials):
        g = random_word(random.randint(0, 7), dmax * dmax)
        fg = f(g)
        for s in full:
            tot += 1
            bad += fg == f(mul(g, s))
    t = lambda d, j: word(("a", -d * d), ("b", j), ("a", d * d + d))
    cyc = mul(mul(t(2, 1), word(("a", -2))), t(2, 1)) == t(2, 2)
    print(f"C4: delta<={dmax}, j<={jmax}: edges tested {tot} monochromatic {bad}; t21 a^-2 t21 == t22: {cyc}")


# ---------------------------------------------------------------- C7(a)
def c7a(n, trials):
    C = range(3)
    # Lemma 10 (ii), (iii): all local configurations
    ok = True
    for x0, x1, x2 in itertools.product(C, repeat=3):
        adm = lambda a, b, p, q: p != q and p != b and q != a     # admissible at k for (x_k, x_{k+1}) = (a, b)
        A0 = [(p, q) for p in C for q in C if adm(x0, x1, p, q)]
        A1 = [(p, q) for p in C for q in C if adm(x1, x2, p, q)]
        ok &= bool(A0) and bool(A1)
        ok &= all(any(p != p2 and q != q2 for (p2, q2) in A1) for (p, q) in A0)
        ok &= all(any(p != p2 and q != q2 for (p, q) in A0) for (p2, q2) in A1)
    print("C7(a): Lemma 10 local extension in both directions:", ok)
    D = []
    for h in itertools.product((-1, 0, 1), repeat=n):
        if any(h) and tuple(-t for t in h) not in D:
            D.append(h)
    m = 8 ** n
    cache = {}
    root = {}

    def adm(xk, xk1, p, q):
        return p != q and p != xk1 and q != xk

    def rep(v, h):
        """Base point and index of v on its line along h."""
        i = next(t for t in range(n) if h[t])
        k = v[i] // h[i] if h[i] == 1 else -v[i]
        return tuple(v[t] - k * h[t] for t in range(n)), k

    def PQ(u, hi, base, k):
        """(p_k, q_k) on the line base + Z h for the parent u, by the recursion of Lemma 10."""
        key = (u, hi, base)
        tab = cache.setdefault(key, {})
        h = D[hi]
        x = lambda j: f(u, tuple(base[t] + j * h[t] for t in range(n)))
        if 0 not in tab:
            tab[0] = next((p, q) for p in C for q in C if adm(x(0), x(1), p, q))
        step = 1 if k > 0 else -1
        j = 0
        while j != k:
            if j + step not in tab:
                p, q = tab[j]
                tab[j + step] = next((p2, q2) for p2 in C for q2 in C
                                     if p2 != p and q2 != q and adm(x(j + step), x(j + step + 1), p2, q2))
            j += step
        return tab[k]

    def f(w, v):
        if not w:
            if v not in root:
                root[v] = random.randrange(3)
            return root[v]
        hi, i = w[-1]
        u = w[:-1]
        h = D[hi]
        if i < 0:
            base, k = rep(v, h)
            return PQ(u, hi, base, k)[0]
        vv = tuple(v[t] - h[t] for t in range(n))
        base, k = rep(vv, h)
        return PQ(u, hi, base, k)[1]

    bad = tot = 0
    for _ in range(trials):
        w = ()
        for _ in range(random.randint(0, 3)):
            w = mul(w, ((random.randrange(len(D)), random.choice((-3, -2, -1, 1, 2, 3))),))
        v = tuple(random.randint(-4, 4) for _ in range(n))
        for hi, h in enumerate(D):
            for j in random.sample(range(1, m + 1), 3) + [1, 2, 3]:
                w2 = mul(w, ((hi, j),))
                v2 = tuple(v[t] + h[t] for t in range(n))
                tot += 1
                bad += f(w, v) == f(w2, v2)
    print(f"C7(a): n={n}, |D|={len(D)}: edges tested {tot} monochromatic {bad}")


if __name__ == "__main__":
    c1()
    c2(3, 3, 3000)
    c2(3, 4, 1500)
    c2(3, 5, 800)
    c2(4, 5, 800)
    c2(5, 5, 800)
    c2(3, 6, 300)
    c4(7, 12, 1500)
    c7a(2, 1500)
    c7a(3, 400)

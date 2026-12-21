"""Exact generation tests and examples for Lemma 4 / Corollary 3 of constructor_A.md (evidence only).

Generation test.  Let S be a finite subset of Gamma_rho with gcd of the t-exponents equal to 1.  Take g1 in <S> with
h(g1) = 1 (built by the extended Euclidean algorithm).  Conjugation by g1 acts on Z^n x {0} by rho, so
<S> = L' x| <g1> with L' = Z[rho]-span of the vectors l_s defined by s = (l_s, 0) g1^{h(s)}.  Hence <S> = Gamma iff the
Z-span of {rho^i l_s : 0 <= i < k, s in S} has index 1 in Z^n.  The index is computed by exact integer row reduction.

Cross-check: for comp(Phi12), S = {(e1,3), (0,4)} gives L' = Z[rho](1+rho+rho^2+rho^3)e1, whose index is the norm of
(zeta^4-1)/(zeta-1) from Q(zeta_12), namely 9.

Usage: nice -n 10 python3 coverage.py
"""
import itertools
import sys
from math import gcd

from common import Group, examples


def lattice_index(vecs, n):
    """Index of the Z-span of vecs in Z^n (0 if the span has rank < n)."""
    rows = [list(v) for v in vecs if any(v)]
    idx, r0 = 1, 0
    for col in range(n):
        while True:
            nz = [i for i in range(r0, len(rows)) if rows[i][col] != 0]
            if not nz:
                return 0
            p = min(nz, key=lambda i: abs(rows[i][col]))
            rows[r0], rows[p] = rows[p], rows[r0]
            clean = True
            for i in range(r0 + 1, len(rows)):
                if rows[i][col] != 0:
                    q = rows[i][col] // rows[r0][col]
                    rows[i] = [x - q * y for x, y in zip(rows[i], rows[r0])]
                    if rows[i][col] != 0:
                        clean = False
            if clean:
                break
        idx *= abs(rows[r0][col])
        r0 += 1
    return idx


def element_with_h1(G, S):
    """An element of <S> with t-exponent 1, or None if gcd of exponents != 1."""
    cur, hc = G.one(), 0
    for s in S:
        hs = s[1]
        if hs == 0:
            continue
        if hc == 0:
            cur, hc = s, hs
            continue
        # combine cur (exponent hc) and s (exponent hs) into an element of exponent gcd(hc, hs)
        a, b = hc, hs
        x0, y0, x1, y1 = 1, 0, 0, 1
        while b:
            q = a // b
            a, b = b, a - q * b
            x0, x1 = x1, x0 - q * x1
            y0, y1 = y1, y0 - q * y1
        cur = G.mul(G.power(cur, x0), G.power(s, y0))
        hc = cur[1]
        assert hc == a
    if hc == -1:
        cur, hc = G.inv(cur), 1
    return cur if hc == 1 else None


def generation_index(G, S):
    """[Z^n : <S> cap Z^n] if h(<S>) = Z, else None.  <S> = Gamma iff the result is 1."""
    g1 = element_with_h1(G, S)
    if g1 is None:
        return None
    vecs = []
    for s in S:
        l = G.mul(s, G.power(g1, -s[1]))
        assert l[1] == 0
        for i in range(G.k):
            vecs.append(G.act(i, l[0]))
    return lattice_index(vecs, G.n)


def classify(G, S):
    """Which results of constructor_A.md cover S (S given without inverses)."""
    has_trans = any(s[1] == 0 and any(s[0]) for s in S)
    has_pm1 = any(abs(s[1]) == 1 for s in S)
    odd = [s for s in S if s[1] % 2]
    return has_trans, has_pm1, odd


def main():
    bad = 0
    ex = examples()
    # cross-check of the index computation
    G12 = Group(ex['Phi12'])
    e1 = tuple(int(i == 0) for i in range(4))
    ind = generation_index(G12, [(e1, 3), ((0,) * 4, 4)])
    print('cross-check: comp(Phi12), S = {(e1,3),(0,4)}: index', ind, '(expected 9)')
    bad += ind != 9
    print('example | k | e1 cyclic | {e1 t^3, t^4} index | first |S|=4 example {c,d}, h(c)=3, h(d)=4 (generating; '
          'no translation, no exponent +-1, <S_odd> = <c> cyclic) | {e1 t^3, t^3, t^4} generates')
    for name, rho in ex.items():
        G = Group(rho)
        n = G.n
        zero = (0,) * n
        basis = [tuple(int(i == j) for i in range(n)) for j in range(n)]
        e1 = basis[0]
        cyc = lattice_index([G.act(i, e1) for i in range(G.k)], n) == 1
        i0 = generation_index(G, [(e1, 3), (zero, 4)])
        small = [zero] + basis + [tuple(a - b for a, b in zip(basis[0], basis[1]))] + \
                [tuple(a + b for a, b in zip(basis[0], basis[1]))]
        found = None
        for f, g in itertools.product(small, repeat=2):
            S = [(f, 3), (g, 4)]
            if generation_index(G, S) == 1:
                found = S
                break
        if found is not None:
            ht, hp, odd = classify(G, found)
            assert not ht and not hp and len(odd) == 1
        i3 = generation_index(G, [(e1, 3), (zero, 3), (zero, 4)])
        # Corollary 3 example: generates iff e1 is cyclic; <S_odd> = <e1, t^3> is never cyclic
        if (i3 == 1) != cyc:
            bad += 1
        fs = 'none found' if found is None else '{(%s,3),(%s,4)}' % (found[0][0], found[1][0])
        print('%s | %d | %s | %s | %s | %s' % (name, G.k, cyc, i0, fs, i3 == 1))
    # Block sums whose Z[rho]-module Z^n is not cyclic: Gamma is not 2-generated (Nielsen argument, constructor_A.md
    # §7.3), so an uncovered S needs three generators.  Search {c, d1, d2} with h = 3, 4, 4 over small vectors.
    print('non-cyclic modules | random l with Z[rho] l = Z^n (out of 300) | first uncovered |S| = 6 example '
          '{(x,3),(y1,4),(y2,4)}')
    import random
    rng = random.Random(5)
    for name in ('Phi3+Phi6', 'Phi3+Phi12', 'Phi3+Phi3'):
        G = Group(ex[name])
        n = G.n
        zero = (0,) * n
        basis = [tuple(int(i == j) for i in range(n)) for j in range(n)]
        ncyc = 0
        for _ in range(300):
            l = tuple(rng.randint(-3, 3) for _ in range(n))
            if lattice_index([G.act(i, l) for i in range(G.k)], n) == 1:
                ncyc += 1
        bad += ncyc != 0
        small = [zero] + basis
        found = None
        for x, y1, y2 in itertools.product(small, repeat=3):
            if y1 >= y2:
                continue
            S = [(x, 3), (y1, 4), (y2, 4)]
            if generation_index(G, S) == 1:
                found = S
                break
        if found is not None:
            ht, hp, odd = classify(G, found)
            assert not ht and not hp and len(odd) == 1
        fs = 'none found' if found is None else '{(%s,3),(%s,4),(%s,4)}' % (found[0][0], found[1][0], found[2][0])
        print('%s | %d | %s' % (name, ncyc, fs))
    print('failures:', bad)
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)

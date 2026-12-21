"""Evidence for two combinatorial facts used in constructor_A.md, Lemma 3.2.

(1) In the cubical complex of Z^m, an l-face is contained in exactly (m-l)*2^(m-1-l)
    lattice (m-1)-faces (1 <= l <= m-1).
(2) A face of the complex is determined by its centre, and the face of dimension k of an
    m-cube is contained in exactly m-k facets of that cube (used in Lemma 3.1).
(3) binom(n+k-1, k-1) <= (n+1)^(k-1) (number of multi-indices of order n in k variables).

Faces are encoded as (v, I): v in Z^m, I a subset of {0..m-1}; the face is
v + sum_{i in I} [0,1] e_i.
"""
from itertools import combinations, product
from math import comb


def contains(big, small):
    (v, I), (w, J) = big, small
    if not set(J) <= set(I):
        return False
    for i in range(len(v)):
        if i in I:
            if not (v[i] <= w[i] and w[i] + (1 if i in J else 0) <= v[i] + 1):
                return False
        elif v[i] != w[i]:
            return False
    return True


def check(m):
    origin = tuple([0] * m)
    rng = [-1, 0, 1]
    facets = [(v, I) for I in combinations(range(m), m - 1) for v in product(rng, repeat=m)]
    for l in range(1, m):
        for J in combinations(range(m), l):
            tau = (origin, J)
            n = sum(contains(f, tau) for f in facets)
            assert n == (m - l) * 2 ** (m - 1 - l), (m, l, J, n)
    cube = (origin, tuple(range(m)))
    for k in range(0, m):
        for J in combinations(range(m), k):
            for w in product([0, 1], repeat=m):
                if any(w[i] != 0 for i in J):
                    continue
                tau = (w, J)
                own = [(v, I) for (v, I) in facets
                       if contains(cube, (v, I)) and contains((v, I), tau)]
                assert len(own) == m - k, (m, k, J, w, len(own))
    centres = {}
    for I in [c for r in range(m + 1) for c in combinations(range(m), r)]:
        for v in product(rng, repeat=m):
            c = tuple(2 * v[i] + (1 if i in I else 0) for i in range(m))
            assert centres.setdefault(c, (v, I)) == (v, I)
    return True


if __name__ == "__main__":
    for m in range(2, 6):
        check(m)
        print(f"m={m}: facet multiplicity (m-l)2^(m-1-l), facets of a cube through a k-face = m-k, centres determine faces: OK")
    for k in range(1, 8):
        for n in range(0, 60):
            assert comb(n + k - 1, k - 1) <= (n + 1) ** (k - 1)
    print("binom(n+k-1,k-1) <= (n+1)^(k-1) for k<=7, n<60: OK")

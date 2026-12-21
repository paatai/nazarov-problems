"""M2: the proof of the local lemma, run as an algorithm.

This follows the case analysis of Section M2.4 of blind_reconstruction_B.md step by step.
  solve(R)          -- R connected, |R| even: returns a valid D (odd degrees, at most one edge per
                       direction class at each point).
  rooted(B, p, j)   -- B connected, |B| odd, p in B, and p + u_{j-1}, p + u_j, p + u_{j+1} not in B:
                       returns D with odd degree off p, degree 0 or 2 at p, no edge at p in the
                       class of u_j.
Any failure of a step that the proof claims always succeeds raises AssertionError.  main() runs
solve on every fixed polyhex of even size up to nmax and on random larger sets, and checks every
output independently.
"""
import random
import sys

from m2_local_lemma import redelmeier

# u_k = omega^k with omega = e^{i pi/3}; a point (a, b) means a + b*omega.
U = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]


def add(p, v):
    return (p[0] + v[0], p[1] + v[1])


def direction(p, q):
    return U.index((q[0] - p[0], q[1] - p[1]))


def cls(p, q):
    return direction(p, q) % 3


def nbrs(p, S):
    return [add(p, u) for u in U if add(p, u) in S]


def components(S):
    S = set(S)
    out = []
    while S:
        s = S.pop()
        comp, stack = {s}, [s]
        while stack:
            v = stack.pop()
            for w in nbrs(v, S):
                S.remove(w)
                comp.add(w)
                stack.append(w)
        out.append(comp)
    return out


def cut_vertex(R):
    """Return a cut vertex of T_L[R] or None (|R| >= 3)."""
    for c in sorted(R):
        if len(components(R - {c})) > 1:
            return c
    return None


def rooted(B, p, j):
    assert len(B) % 2 == 1 and p in B
    for k in (j - 1, j, j + 1):
        assert add(p, U[k % 6]) not in B, "exposure hypothesis violated"
    if len(B) == 1:
        return set()
    rest = B - {p}
    comps = components(rest)
    if all(len(C) % 2 == 0 for C in comps):
        D = set()
        for C in comps:
            D |= solve(C)
        return D
    assert add(p, U[(j + 3) % 6]) not in B and len(comps) == 2
    qa, qb = add(p, U[(j + 2) % 6]), add(p, U[(j + 4) % 6])
    Ca = next(C for C in comps if qa in C)
    Cb = next(C for C in comps if qb in C)
    assert Ca is not Cb and len(Ca) % 2 == 1 and len(Cb) % 2 == 1
    D = rooted(Ca, qa, (j + 5) % 6) | rooted(Cb, qb, (j + 1) % 6)
    D |= {frozenset((p, qa)), frozenset((p, qb))}
    return D


def has_triangle(R, x, y):
    j = direction(y, x)
    return add(y, U[(j - 1) % 6]) in R or add(y, U[(j + 1) % 6]) in R


def solve(R):
    R = set(R)
    assert len(R) % 2 == 0
    if not R:
        return set()
    assert len(components(R)) == 1
    if len(R) == 2:
        a, b = sorted(R)
        return {frozenset((a, b))}
    c = cut_vertex(R)
    if c is not None:
        comps = components(R - {c})
        odd = [C for C in comps if len(C) % 2 == 1]
        if len(odd) == 1:
            D = solve(odd[0] | {c})
            for C in comps:
                if C is not odd[0]:
                    D |= solve(C)
            return D
        assert len(odd) == 3
        D = set()
        for C in comps:
            ps = nbrs(c, C)
            assert len(ps) == 1
            p = ps[0]
            D |= rooted(C, p, direction(p, c))
            D.add(frozenset((c, p)))
        return D
    for x in sorted(R):
        for y in nbrs(x, R):
            if not has_triangle(R, x, y):
                D = rooted(R - {x}, y, direction(y, x))
                D.add(frozenset((x, y)))
                return D
    # thick case: domino at the top-right extreme point
    x0 = max(R, key=lambda p: (p[1], p[0]))
    for y in nbrs(x0, R):
        comps = components(R - {x0, y})
        if all(len(C) % 2 == 0 for C in comps):
            D = {frozenset((x0, y))}
            for C in comps:
                D |= solve(C)
            return D
    raise AssertionError("thick case: no domino at the top-right extreme point")


def check(R, D):
    R = set(R)
    deg = {p: 0 for p in R}
    used = set()
    for e in D:
        p, q = tuple(e)
        assert p in R and q in R and direction(p, q) is not None
        deg[p] += 1
        deg[q] += 1
        for v, w in ((p, q), (q, p)):
            key = (v, cls(v, w))
            assert key not in used, "two edges of one class at a point"
            used.add(key)
    assert all(d % 2 == 1 for d in deg.values()), "even degree"


def random_connected(n, rng):
    S = {(0, 0)}
    while len(S) < n:
        p = rng.choice(sorted(S))
        S.add(add(p, rng.choice(U)))
    return S


def main():
    sys.setrecursionlimit(100000)
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    count = {}

    def cb(poly):
        n = len(poly)
        if n % 2:
            return
        D = solve(set(poly))
        check(poly, D)
        count[n] = count.get(n, 0) + 1

    redelmeier(nmax, cb)
    print("exhaustive: all connected even sets checked:", dict(sorted(count.items())))
    rng = random.Random(20261220)
    tested = 0
    for n in list(range(12, 61, 2)) * 40 + [100, 150, 200] * 5:
        R = random_connected(n, rng)
        if len(R) % 2:
            continue
        check(R, solve(R))
        tested += 1
    print("random connected even sets checked:", tested)


if __name__ == "__main__":
    main()

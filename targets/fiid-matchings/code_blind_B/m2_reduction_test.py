"""M2: test of a reduction step for the local lemma (exploratory, not a proof).

For a connected point set R of even size let x be its top-right extreme point (largest row
b, then largest a, in coordinates a + b*w).  The script checks whether one of these holds:
  (D) some neighbour y of x in R has R minus {x, y} with all components of even size;
  (Y) some neighbour y of x and two further neighbours a, b of y in R have the edges xy, ya, yb in
      three distinct direction classes, and R minus {x, y, a, b} has all components of even size.
If (D) or (Y) always holds, the local lemma follows by induction on |R|.
"""
import sys

from m2_local_lemma import UNIT, add, redelmeier

CLASS_OF = {(1, 0): 0, (-1, 0): 0, (-1, 1): 1, (1, -1): 1, (0, -1): 2, (0, 1): 2}


def components(S):
    S = set(S)
    comps = []
    while S:
        start = S.pop()
        comp, stack = [start], [start]
        while stack:
            p = stack.pop()
            for u in UNIT:
                q = add(p, u)
                if q in S:
                    S.remove(q)
                    comp.append(q)
                    stack.append(q)
        comps.append(comp)
    return comps


def all_even(S):
    return all(len(C) % 2 == 0 for C in components(S))


def cls(p, q):
    return CLASS_OF[(q[0] - p[0], q[1] - p[1])]


def top_right(R):
    return max(R, key=lambda p: (p[1], p[0]))


def reducible(R):
    Rset = set(R)
    x = top_right(R)
    nbrs = [add(x, u) for u in UNIT if add(x, u) in Rset]
    for y in nbrs:
        if all_even(Rset - {x, y}):
            return "D"
    for y in nbrs:
        others = [add(y, u) for u in UNIT if add(y, u) in Rset and add(y, u) != x]
        for i in range(len(others)):
            for j in range(i + 1, len(others)):
                a, b = others[i], others[j]
                if len({cls(x, y), cls(y, a), cls(y, b)}) == 3:
                    if all_even(Rset - {x, y, a, b}):
                        return "Y"
    return None


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    stats = {}
    bad = []

    def cb(poly):
        n = len(poly)
        if n % 2:
            return
        r = reducible(poly)
        stats[(n, r)] = stats.get((n, r), 0) + 1
        if r is None:
            bad.append(list(poly))

    redelmeier(nmax, cb)
    for key in sorted(stats, key=lambda k: (k[0], str(k[1]))):
        print(key, stats[key])
    print("irreducible sets:", len(bad))
    for R in bad[:15]:
        print("  ", sorted(R))


if __name__ == "__main__":
    main()

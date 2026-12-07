"""Enumerate the connected maps on the sphere with three faces and at most two vertices.

Such a map has M vertices and S = M + 1 edges (Euler: M - S + 3 = 2).  A map is encoded by a rotation system:
darts 2e, 2e+1 are the two ends of edge e, alpha swaps them, and sigma is the product of the cyclic orders of
the darts at the vertices.  The faces are the cycles of sigma o alpha.  Two rotation systems give the same map
up to homeomorphisms of the sphere (orientation-reversing ones included) if a relabelling of the darts that
commutes with alpha conjugates sigma to sigma or to its inverse.  Expected output: six classes (Figure 1 of the
paper).  Single-threaded; runs in well under a second.
"""
from itertools import permutations, product


def cycles(perm):
    seen, out = set(), []
    for start in range(len(perm)):
        if start in seen:
            continue
        cyc, d = [], start
        while d not in seen:
            seen.add(d)
            cyc.append(d)
            d = perm[d]
        out.append(cyc)
    return out


def cyclic_orders(items):
    items = list(items)
    if len(items) <= 1:
        yield tuple(items)
        return
    first = items[0]
    for rest in permutations(items[1:]):
        yield (first,) + rest


def sigma_from(orders, n):
    sigma = [None] * n
    for order in orders:
        for i, d in enumerate(order):
            sigma[d] = order[(i + 1) % len(order)]
    return tuple(sigma)


def canonical(sigma, n):
    """Lexicographically smallest relabelling of (sigma or its inverse) by permutations commuting with alpha."""
    inv = [0] * n
    for d, e in enumerate(sigma):
        inv[e] = d
    best = None
    E = n // 2
    for edge_perm in permutations(range(E)):
        for flips in product((0, 1), repeat=E):
            relabel = [0] * n
            for e in range(E):
                a, b = 2 * edge_perm[e], 2 * edge_perm[e] + 1
                if flips[e]:
                    a, b = b, a
                relabel[2 * e], relabel[2 * e + 1] = a, b
            for s in (sigma, inv):
                new = [0] * n
                for d in range(n):
                    new[relabel[d]] = relabel[s[d]]
                key = tuple(new)
                if best is None or key < best:
                    best = key
    return best


def maps_with(M):
    S = M + 1
    n = 2 * S
    found = {}
    for ends in product(range(M), repeat=n):
        # ends[d] = vertex of dart d; require every vertex used and connectivity
        if len(set(ends)) != M:
            continue
        if M == 2 and all(ends[2 * e] == ends[2 * e + 1] for e in range(S)):
            continue
        darts_at = [[d for d in range(n) if ends[d] == v] for v in range(M)]
        for orders in product(*(list(cyclic_orders(ds)) for ds in darts_at)):
            sigma = sigma_from(orders, n)
            alpha = [d ^ 1 for d in range(n)]
            phi = [sigma[alpha[d]] for d in range(n)]
            faces = cycles(phi)
            if len(faces) != 3:
                continue
            key = canonical(sigma, n)
            if key not in found:
                degrees = sorted(len(ds) for ds in darts_at)
                found[key] = (degrees, sorted(len(f) for f in faces))
    return found


if __name__ == "__main__":
    total = 0
    for M in (1, 2):
        classes = maps_with(M)
        total += len(classes)
        print(f"M = {M}: {len(classes)} map(s)")
        for degrees, faces in sorted(classes.values()):
            print(f"   vertex degrees {degrees}, face lengths {faces}")
    print("total:", total)

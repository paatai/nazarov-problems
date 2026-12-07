"""Enumerate connected maps on the sphere (rotation systems of genus 0) with V vertices, E = V + 1 edges (so F = 3
faces), V <= 2, up to isomorphism and mirror image.  Darts 0..2E-1, edge involution alpha(2k) = 2k+1; a rotation
system is a permutation sigma whose cycles are the vertices; faces are the cycles of sigma o alpha."""
from itertools import permutations, product


def cycles(perm):
    seen, out = set(), []
    for s in range(len(perm)):
        if s not in seen:
            c, x = [], s
            while x not in seen:
                seen.add(x)
                c.append(x)
                x = perm[x]
            out.append(tuple(c))
    return out


def canon(sigma, E):
    """Canonical form of (sigma, alpha) up to dart relabelling (alpha fixed as pairs) and mirror (sigma -> sigma^-1)."""
    n = 2 * E
    alpha = [d ^ 1 for d in range(n)]
    best = None
    for sg in (sigma, [sigma.index(d) for d in range(n)]):
        # relabel by BFS from every start dart: canonical labelling of a connected map
        for start in range(n):
            lab, order = {start: 0}, [start]
            i = 0
            while i < len(order):
                d = order[i]
                for e in (sg[d], alpha[d]):
                    if e not in lab:
                        lab[e] = len(order)
                        order.append(e)
                i += 1
            if len(order) < n:
                return None  # disconnected
            code = tuple((lab[sg[d]], lab[alpha[d]]) for d in order)
            if best is None or code < best:
                best = code
    return best


def enumerate_maps(V):
    E = V + 1
    n = 2 * E
    found = {}
    # assign darts to vertices, then cyclic orders
    for assign in product(range(V), repeat=n):
        if set(assign) != set(range(V)):
            continue
        groups = [[d for d in range(n) if assign[d] == v] for v in range(V)]
        orders = []
        for g in groups:
            first, rest = g[0], g[1:]
            orders.append([(first,) + p for p in permutations(rest)])
        for choice in product(*orders):
            sigma = [None] * n
            for cyc in choice:
                for i, d in enumerate(cyc):
                    sigma[d] = cyc[(i + 1) % len(cyc)]
            phi = [sigma[d ^ 1] for d in range(n)]
            F = len(cycles(phi))
            if V - E + F != 2:
                continue
            c = canon(sigma, E)
            if c is None:
                continue
            if c not in found:
                degs = sorted(len(cy) for cy in choice)
                faces = sorted(len(f) for f in cycles(phi))
                loops = sum(1 for k in range(E) if assign[2 * k] == assign[2 * k + 1])
                found[c] = (degs, faces, loops)
    return found


if __name__ == '__main__':
    total = 0
    for V in (1, 2):
        maps = enumerate_maps(V)
        for c, (degs, faces, loops) in maps.items():
            print(f"V={V}: vertex degrees {degs}, face degrees {faces}, loops {loops}")
        total += len(maps)
    print('total number of genus-0 maps with 3 faces and at most 2 vertices:', total)

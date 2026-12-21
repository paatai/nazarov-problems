"""Sanity check (evidence, not proof) that Cay(G, {a^+-1, b^+-1, c^+-1}) with G = <a,b | a^3 = b^3 = (ab)^3 = 1>
and c = (ab)^-1 looks like the triangular lattice: 6-regular, sphere sizes 6n, every vertex in exactly 6 triangles,
and its spanning subgraph on {a^+-1, b^+-1} is the kagome lattice (kagome_check.py).
Same exact affine model as kagome_check.py.
"""

import itertools
from collections import deque

from kagome_check import A, B, ID, compose, inverse

C = inverse(compose(A, B))
S = [A, inverse(A), B, inverse(B), C, inverse(C)]


def main(R=16):
    assert len(set(S)) == 6 and ID not in S
    dist = {ID: 0}
    queue = deque([ID])
    while queue:
        g = queue.popleft()
        if dist[g] == R:
            continue
        for s in S:
            h = compose(g, s)
            if h not in dist:
                dist[h] = dist[g] + 1
                queue.append(h)
    spheres = [sum(1 for v in dist.values() if v == n) for n in range(R + 1)]
    print("sphere sizes:", spheres)
    assert spheres[0] == 1 and all(spheres[n] == 6 * n for n in range(1, R + 1))
    sset = set(S)
    for g in (g for g in dist if dist[g] <= R - 2):
        nbrs = [compose(g, s) for s in S]
        tri = sum(1 for x, y in itertools.combinations(nbrs, 2) if compose(inverse(x), y) in sset)
        assert tri == 6
    print("6-regular, sphere sizes 6n, each vertex in exactly 6 triangles: consistent with the triangular lattice")


if __name__ == "__main__":
    main()

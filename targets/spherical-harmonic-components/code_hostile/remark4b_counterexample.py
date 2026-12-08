"""Counterexample to Remark 4(b) of constructor_A.md (combinatorial level).

Cuboctahedral checkerboard on S^2: 12 four-valent vertices, 24 edges, 8 triangles (colour -), 6 squares (colour +);
every face has at most 4 corners. Resolve every crossing so that the two squares at it merge (M_- empty).
Proposition 2 then gives D = c(M_+) + 1 + cyc(M_+); for a nonsingular resolution N = D - 1.
"""
import itertools
import numpy as np

V = [np.array(v, float) for v in set(itertools.permutations((1, 1, 0))) | set(itertools.permutations((1, -1, 0))) |
     set(itertools.permutations((-1, -1, 0))) | set(itertools.permutations((-1, 1, 0)))]
V = [v for i, v in enumerate(V) if not any(np.allclose(v, w) for w in V[:i])]
assert len(V) == 12
squares = [np.eye(3)[i] * s for i in range(3) for s in (1, -1)]           # face centres of the 6 squares
triangles = [np.array(t, float) for t in itertools.product((1, -1), repeat=3)]  # face centres of the 8 triangles
sq_corners = [[i for i, v in enumerate(V) if np.dot(c, v) == 1] for c in squares]
tr_corners = [[i for i, v in enumerate(V) if np.dot(c, v) == 2] for c in triangles]
assert all(len(x) == 4 for x in sq_corners) and all(len(x) == 3 for x in tr_corners)
# M_+: at each vertex, the two squares containing it are merged
edges = []
for i in range(12):
    s = [j for j, cs in enumerate(sq_corners) if i in cs]
    assert len(s) == 2
    edges.append(tuple(s))
parent = list(range(6))
def find(a):
    while parent[a] != a:
        a = parent[a]
    return a
for a, b in edges:
    parent[find(a)] = find(b)
c = len({find(a) for a in range(6)})
cyc = len(edges) - 6 + c
D = c + 1 + cyc
print(f"f_+ = 6 squares, f_- = 8 triangles; M_+ has {len(edges)} edges, {c} component(s), cycle rank {cyc}")
print(f"D = c + 1 + cyc = {D}, N = D - 1 = {D-1};  min(f_+, f_-) = 6,  f/2 = 7")

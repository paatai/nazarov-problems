"""Explicit enumeration for the minimal-support counterexample to C4(a) (Section 1.3).

pi = (0,0),(1,0),(1,1),(2,1),(2,2),(2,3),...,(2,10)   (n = 12 steps)
turns pi_1, pi_2, pi_3 with switch sites (0,1), (2,0), (1,2); open set = pi plus these three sites.
With supports {pi_j, pi_j^*} the three switches have pairwise disjoint supports inside {pi_0..pi_6} U (off pi),
so the minimal-convention reading of C4(a) would give N_12 >= 2^min(3,3) = 8.
"""
E = [(1, 0), (-1, 0), (0, 1), (0, -1)]
n = 12
pi = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)] + [(2, y) for y in range(3, 11)]
assert len(pi) == n + 1
stars = [(0, 1), (2, 0), (1, 2)]
for j, s in zip([1, 2, 3], stars):
    a, b, c = pi[j - 1], pi[j], pi[j + 1]
    assert s == (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
open_set = set(pi) | set(stars)

walks = []


def dfs(path):
    if len(path) == n + 1:
        walks.append(list(path))
        return
    x = path[-1]
    for dx, dy in E:
        y = (x[0] + dx, x[1] + dy)
        if y in open_set and y not in path:
            path.append(y)
            dfs(path)
            path.pop()


dfs([(0, 0)])
print("N_12 =", len(walks))
for w in walks:
    print("  ", w[:7], "...")

"""Independent spot-check of some enumeration numbers in constructor B §4 (plain DFS, no pruning; small cases only)."""
import sys
sys.setrecursionlimit(10000)


def counts(open_sites, src):
    """N[k] = number of open SAWs with k steps from src inside open_sites."""
    N = {}
    nb = {z: [w for w in ((z[0] + 1, z[1]), (z[0] - 1, z[1]), (z[0], z[1] + 1), (z[0], z[1] - 1)) if w in open_sites]
          for z in open_sites}
    def dfs(v, k, vis):
        N[k] = N.get(k, 0) + 1
        for w in nb[v]:
            if w not in vis:
                vis.add(w); dfs(w, k + 1, vis); vis.remove(w)
    dfs(src, 0, {src})
    return N


def box(m, holes=()):
    return {(x, y) for x in range(m) for y in range(m)} - set(holes)


if __name__ == '__main__':
    for m in (3, 4, 5):
        N = counts(box(m), (0, 0)); L = max(N)
        print(f"{m}x{m} corner: Lmax={L} N_Lmax={N[L]}")
    N = counts(box(5), (2, 2)); L = max(N); print(f"5x5 centre: Lmax={L} N_Lmax={N[L]}")
    N = counts(box(5, [(2, 0), (1, 4)]), (0, 0)); L = max(N)
    print(f"5x5 corner, holes (2,0),(1,4): Lmax={L}, N_Lmax, N_Lmax-1, N_Lmax-2 = {N[L]}, {N[L-1]}, {N[L-2]}")
    for Lad in (4, 8, 12):
        S = {(x, y) for x in range(Lad) for y in range(2)}
        N = counts(S, (0, 0)); L = max(N)
        print(f"2x{Lad} ladder corner: Lmax={L} N_Lmax={N[L]} N_Lmax-1={N[L-1]} N_Lmax-2={N[L-2]}")

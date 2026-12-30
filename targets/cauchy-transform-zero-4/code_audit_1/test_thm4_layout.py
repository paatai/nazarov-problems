# Curated by Paata Ivanisvili
# Theorem 4 for larger patterns: starts = planar drawing with the predicted angles + noise. Counts the distinct solutions that realise the pattern.
import sys
import numpy as np
from tree_solver import Tree

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
ntry = int(sys.argv[2]) if len(sys.argv) > 2 else 40
L = lambda: float(rng.uniform(0.5, 1.6))
P = {}
P['foot with (h,up,h,up), three arcs'] = (
    Tree([[0, 2, 1, 3], [0], [1], [2, 4], [3, 5], [4, 6], [6], [5, 7], [7]],
         [('h', 0, 1, L()), ('h', 0, 2, L()), ('v', 0, 3, L()), ('v', 0, 4, L()), ('v', 5, 3, L()), ('v', 7, 4, L()), ('h', 5, 6, L()), ('h', 7, 8, L())]),
    (2, 1), np.array([0, 1, -1, 1j, -1j, 2j, 3j, -2j, -3j]))
P['line from saddle to saddle, three arcs'] = (
    Tree([[0, 1], [0, 4], [1, 2, 3], [2, 5], [3, 6], [4], [5], [6]],
         [('v', 1, 0, L()), ('v', 2, 0, L()), ('v', 3, 2, L()), ('v', 4, 2, L()), ('h', 1, 5, L()), ('h', 3, 6, L()), ('h', 4, 7, L())]),
    (5, 2), np.array([0, -1, 1, 1 - 1j, 1 + 1j, -2, 1 - 2j, 1 + 2j]))
# saddle of order r = 4 (double zero of Q) with three down-edges to three arc ends
P['monkey saddle, three arcs'] = (
    Tree([[0, 1, 2], [0, 3], [1, 4], [2, 5], [3], [4], [5]],
         [('v', 1, 0, L()), ('v', 2, 0, L()), ('v', 3, 0, L()), ('h', 1, 4, L()), ('h', 2, 5, L()), ('h', 3, 6, L())]),
    (0, 4), np.array([0, 1, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3), 2, 2 * np.exp(2j * np.pi / 3), 2 * np.exp(-2j * np.pi / 3)]))
# double zero of Q at an inner point of an arc: (h, down, h, down), r = 4; total 12 quarter turns: h-down 3, so the four edges are at 90 degrees
P['(h,down,h,down), three arcs'] = (
    Tree([[0, 2, 1, 3], [0], [1], [2, 4], [3, 5], [4], [5]],
         [('h', 0, 1, L()), ('h', 0, 2, L()), ('v', 3, 0, L()), ('v', 4, 0, L()), ('h', 3, 5, L()), ('h', 4, 6, L())]),
    (2, 1), np.array([0, 1, -1, 1j, -1j, 2j, -2j]))
# fork joined to an arc: centre 0 with (h,h,h), a line comes down to an inner point 4 of one prong; arc 6-7 with foot at its end 6
P['fork + arc, foot inside a prong'] = (
    Tree([[0, 1, 2], [3], [1], [2], [0, 3, 4], [4, 5], [5, 6], [6]],
         [('h', 0, 4, L()), ('h', 0, 2, L()), ('h', 0, 3, L()), ('h', 4, 1, L()), ('v', 4, 5, L()), ('v', 6, 5, L()), ('h', 6, 7, L())]),
    (3, 2), np.array([0, 2, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3), 1, 1 + 1j, 1 + 2j, 1 + 3j]))
for name, (T, fix, lay) in P.items():
    sols, conv = [], 0
    lay = lay.astype(complex)
    for a in range(ntry):
        amp = 0.05 + 0.4 * a / ntry
        z0 = lay + amp * (rng.normal(size=T.V) + 1j * rng.normal(size=T.V))
        z0 = (z0 - z0[fix[0]]) / (z0[fix[1]] - z0[fix[0]])
        with np.errstate(all='ignore'):
            z, res = T.solve(z0, fix)
        if not res < 1e-9 or min(abs(z[a] - z[b]) for a in range(T.V) for b in range(a)) < 1e-5:
            continue
        conv += 1
        with np.errstate(all='ignore'):
            ok, msg = T.check(z)
        if ok and not any(np.max(np.abs(z - s)) < 1e-6 for s in sols):
            sols.append(z)
    print(f'{name}: edges {T.M}, orders r = {T.r}, k = {sum(1 for r in T.r if r % 2) // 2}; {ntry} starts, {conv} converged; '
          f'distinct solutions with the pattern: {len(sols)}')
    for s in sols[:2]:
        print('    vertices:', np.round(s, 4))
    sys.stdout.flush()

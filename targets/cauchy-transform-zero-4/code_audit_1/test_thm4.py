# Curated by Paata Ivanisvili
# Theorem 4: existence and uniqueness for several patterns with random lengths. For every tree the period equations are solved from many random
# starting positions; a solution counts only if tracing shows that the pattern (types, lengths, cyclic order, corner angles) is realised.
import sys
import numpy as np
from tree_solver import Tree

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def patterns():
    L = lambda: float(rng.uniform(0.4, 1.8))
    P = {}
    # one horizontal edge
    P['one arc'] = (Tree([[0], [0]], [('h', 0, 1, L())]), (0, 1))
    # fork: centre 3, leaves 0,1,2 (counterclockwise)
    P['fork, 3 lengths'] = (Tree([[0], [1], [2], [0, 1, 2]], [('h', 3, 0, L()), ('h', 3, 1, L()), ('h', 3, 2, L())]), (0, 1))
    # line, two arcs: a1 -h- b1 -up- l -down- a2 -h- b2
    P['path h v v h'] = (Tree([[0], [3], [0, 1], [2, 3], [1, 2]],
                              [('h', 0, 2, L()), ('v', 2, 4, L()), ('v', 3, 4, L()), ('h', 3, 1, L())]), (0, 1))
    # corner (h, h, down) with an arc below: vertices 0,1 leaves, 2 corner, 3 end of the arc, 4 other end
    P['right-angled corner (h,h,down)'] = (Tree([[0], [1], [0, 1, 2], [2, 3], [3]],
                                                [('h', 2, 0, L()), ('h', 2, 1, L()), ('v', 3, 2, L()), ('h', 3, 4, L())]), (0, 1))
    # generic two arcs: 0-2-1 (arc A, foot 2), 3-5-4 (arc B, foot 5), saddle 6
    P['two arcs, generic (6 edges)'] = (Tree([[0], [1], [0, 1, 4], [2], [3], [2, 3, 5], [4, 5]],
                                             [('h', 0, 2, L()), ('h', 2, 1, L()), ('h', 3, 5, L()), ('h', 5, 4, L()),
                                              ('v', 2, 6, L()), ('v', 5, 6, L())]), (0, 1))
    # (h, down) at an end point: arc 0-1, line from 1 down to the end 2 of the arc 2-3 but not a path: foot is an inner point 2 of the arc 3-2-4
    P['Q = 0 at an end point (h,down), foot inside'] = (Tree([[0], [0, 1], [1, 2, 3], [2], [3]],
                                                             [('h', 0, 1, L()), ('v', 2, 1, L()), ('h', 2, 3, L()), ('h', 2, 4, L())]), (0, 3))
    # the patterns with 7 and 8 edges are in test_thm4_layout.py (random starts rarely reach them)
    return P


ntry = int(sys.argv[2]) if len(sys.argv) > 2 else 200
for name, (T, fix) in patterns().items():
    sols, conv, other = [], 0, 0
    for _ in range(ntry):
        z0 = rng.normal(size=T.V) + 1j * rng.normal(size=T.V)
        z0[fix[0]], z0[fix[1]] = 0, 1
        try:
            with np.errstate(all='ignore'):
                z, res = T.solve(z0, fix)
        except (ZeroDivisionError, FloatingPointError, np.linalg.LinAlgError):
            continue
        if not res < 1e-9 or np.max(np.abs(z)) > 50 or min(abs(z[a] - z[b]) for a in range(T.V) for b in range(a)) < 1e-4:
            continue
        conv += 1
        with np.errstate(all='ignore'):
            ok, msg = T.check(z)
        if not ok:
            other += 1
            continue
        if not any(np.max(np.abs(z - s)) < 1e-6 for s in sols):
            sols.append(z)
    print(f'{name}: edges {T.M}, orders r = {T.r}, k = {sum(1 for r in T.r if r % 2) // 2}; {ntry} starts, {conv} converged, '
          f'{other} of them do not realise the pattern; distinct solutions with the pattern: {len(sols)}')
    for s in sols[:3]:
        print('    vertices:', np.round(s, 5))
    sys.stdout.flush()

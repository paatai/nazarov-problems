import numpy as np
from crit import *
def union_check(N, trials, seed):
    rng = np.random.default_rng(seed)
    bad = 0; mm = 0
    for t in range(trials):
        a = random_config(N, rng)
        B = crit_newton(a, 3000)
        A = crit_algebraic(a, rng)
        pts = [x for x, _ in B]
        for x, r in A:
            if all(np.linalg.norm(x - y) > 1e-6 for y in pts):
                pts.append(x)
        if len(pts) != len(B) or len(pts) != len(A):
            mm += 1
            M = S = 0
            for x in pts:
                assert np.linalg.norm(sgrad(x, a)) < 1e-6
                ev = np.linalg.eigvalsh(shess(x, a)[0])
                M += ev[1] < 0; S += ev[0] < 0 < ev[1]
            ok = (S - M == N - 2)
            bad += not ok
            print(N, t, 'newton', len(B), 'alg', len(A), 'union', len(pts), 'M,S', M, S, 'PH ok' if ok else 'PH FAIL', flush=True)
    print('N', N, 'mismatches', mm, 'union PH failures', bad)
for N, tr, sd in [(5, 80, 1005), (6, 60, 1006), (8, 30, 1008)]:
    union_check(N, tr, sd)

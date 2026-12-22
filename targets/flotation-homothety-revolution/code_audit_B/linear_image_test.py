# Curated by Paata Ivanisvili
# Evidence for Theorem 3' (K_delta = S K, S linear): S = lambda * rotation by pi/k0 (k0 = 4, 6), bodies K with k0-fold symmetry (k0 even, so K = -K),
# h = 1 + sum_j a_j cos(j k0 phi).  Gauss-Newton for "the cap area at the level lambda*h(phi - pi/k0) is constant".
import numpy as np
from common import Body

rng = np.random.default_rng(2)
for k0 in (4, 6):
    KS = k0 * np.arange(1, 9).astype(float)
    PHI = 2 * np.pi / k0 * np.arange(120) / 120
    q = 2 * np.pi / k0 * np.linspace(0, 1, 400)
    B = lambda a: Body(KS, a, 0 * a)
    for lam in (0.85, 0.6, 0.35, 0.12):
        def res(a):
            b = B(a)
            A, *_ = b.cap(PHI, lam * b.h(PHI - np.pi / k0))
            return (A - A.mean()) / (2 * lam)
        conv = 0
        worst = start = 0.0
        runs = 10
        for run in range(runs):
            a = rng.normal(size=8) / KS ** 1.6
            while B(a).R(q).min() < 0.03:
                a = 0.92 * a
            start = max(start, np.abs(B(a).h(q) - 1).max())
            r = res(a)
            mu = 1e-6
            for it in range(80):
                nr = np.linalg.norm(r)
                if nr < 1e-12:
                    break
                J = np.stack([(res(a + 1e-6 * e) - res(a - 1e-6 * e)) / 2e-6 for e in np.eye(8)], 1)
                U, s, Vt = np.linalg.svd(J, full_matrices=False)
                ok = False
                for _ in range(25):
                    y = a - Vt.T @ (s / (s ** 2 + mu * s[0] ** 2) * (U.T @ r))
                    if B(y).R(q).min() > 1e-3:
                        ry = res(y)
                        if np.linalg.norm(ry) < nr:
                            ok = True
                            break
                    mu = max(mu, 1e-14) * 5
                if not ok:
                    break
                a, r, mu = y, ry, mu / 10
            if np.linalg.norm(r) < 1e-9:
                conv += 1
                worst = max(worst, np.abs(B(a).h(q) - 1).max())
        print(f"k0={k0} lambda={lam}: runs {runs}, start max|h-1| up to {start:.3f}, converged {conv}, largest max|h-1| of a limit {worst:.1e}", flush=True)

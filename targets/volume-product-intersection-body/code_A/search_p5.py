# Curated by Paata Ivanisvili
"""Search for non-round convex solutions of (E_p) in a symmetry class, from many random convex starts (Levenberg-Marquardt)."""
import sys
import numpy as np
from symbody import Sym


def random_convex(S, rng, decay=2.5, frac=None):
    c = rng.normal(size=S.nb)*S.deg.astype(float)**-decay
    # scale so that the least principal radius is frac times ... of the ball
    frac = frac if frac is not None else rng.uniform(0.02, .5)
    lo, hi = 0., 50.
    for _ in range(50):
        mid = (lo + hi)/2
        if S.geom(mid*c)[3].min() > frac:
            lo = mid
        else:
            hi = mid
    return lo*c


def solve(S, c, p, itmax=60, tol=1e-11):
    r, lam = S.residual(c, p)
    lm = 1e-2
    for it in range(itmax):
        nr = np.linalg.norm(r)
        if nr < tol:
            return c, nr, lam, it
        Jm = S.jac(c, p)
        while True:
            d = np.linalg.solve(Jm.T @ Jm + lm*np.eye(S.nb), -Jm.T @ r)
            cn = c + d
            if S.geom(cn)[3].min() > 1e-4:
                rn, lamn = S.residual(cn, p)
                if rn is not None and np.linalg.norm(rn) < nr:
                    c, r, lam = cn, rn, lamn
                    lm = max(lm/5, 1e-14)
                    break
            lm *= 4
            if lm > 1e8:
                return c, nr, lam, it
    return c, np.linalg.norm(r), lam, itmax


if __name__ == '__main__':
    name, L, p, ntry = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    S = Sym(name, L, N=int(sys.argv[5]) if len(sys.argv) > 5 else 24)
    rng = np.random.default_rng(int(sys.argv[6]) if len(sys.argv) > 6 else 0)
    print(name, 'L', L, 'p', p, 'unknowns', S.nb)
    ball = stuck = other = 0
    for t in range(ntry):
        c0 = random_convex(S, rng, decay=rng.uniform(1.5, 3.5))
        c, nr, lam, it = solve(S, c0, p)
        if nr < 1e-8 and np.abs(c).max() < 1e-6:
            ball += 1
        elif nr < 1e-8:
            other += 1
            print('  SOLUTION', t, 'residual %.1e' % nr, 'min radius %.4f' % lam, 'c', np.round(c[:8], 5), 'Q-1 = %.2e' % (S.Q_product(c)[0] - 1))
        else:
            stuck += 1
            if stuck <= 6:
                print('  stuck', t, 'start |c| %.3f' % np.linalg.norm(c0), 'residual %.2e' % nr, 'min radius %.1e' % lam, 'it', it)
    print('ball', ball, 'other', other, 'stuck', stuck)

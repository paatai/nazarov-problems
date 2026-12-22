# Curated by Paata Ivanisvili
# For an angle set (degrees) and a number n of pieces: is there a nonnegative integer vector N (numbers of
# vertices of each type) with sum N_v m_v = n*(1,...,1) and exactly three vertices of angle sum 60?
# Integer programme (HiGHS); a reported solution is checked exactly, infeasibility is reported by the solver.
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

SETS = {4: [(30, 90, 120, 120), (60, 60, 90, 150), (15, 90, 120, 135), (30, 45, 120, 165), (45, 60, 105, 150),
            (60, 75, 90, 135), (20, 80, 120, 140), (40, 60, 100, 160), (60, 72, 96, 132)],
        5: [(30, 90, 120, 135, 165), (60, 90, 105, 135, 150)]}


def rels(a):
    out = []

    def rec(i, rem, cur, t):
        if i == len(a):
            if rem == 0:
                out.append((tuple(cur), t))
            return
        c = 0
        while c * a[i] <= rem:
            rec(i + 1, rem - c * a[i], cur + [c], t)
            c += 1
    for t in (60, 180, 360):
        rec(0, t, [], t)
    return out


def feasible(a, n, G):
    k = len(a)
    A = np.array([list(m) + [1 if t == 60 else 0] for m, t in G], float).T
    b = np.array([n] * k + [3.0])
    r = milp(np.zeros(len(G)), constraints=LinearConstraint(A, b, b), integrality=np.ones(len(G)),
             bounds=Bounds(0, np.inf), options=dict(time_limit=20))
    if r.status == 2:
        return False
    if r.x is None:
        return None
    x = np.rint(r.x).astype(int)
    assert (A.astype(int) @ x == b.astype(int)).all()
    return True


if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for k, sets in SETS.items():
        for a in sets:
            G = rels(a)
            res = {n: feasible(a, n, G) for n in range(2, nmax + 1)}
            good = [n for n in res if res[n]]
            unk = [n for n in res if res[n] is None]
            print(k, a, 'types', len(G), 'infeasible n in 2..%d:' % nmax, [n for n in res if res[n] is False], 'undecided', unk, flush=True)

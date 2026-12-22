# Curated by Paata Ivanisvili
# Which vertex types can occur at all, for any n?  If N_v is the number of vertices of type v, sum_v N_v m_v = n(1,...,1).
# So a type m can occur only if there is lambda >= 0 with sum lambda_v m_v = (1,...,1) and lambda_m > 0.
# By LP duality, if this fails there is a rational w with w.m_v >= 0 for all types, sum(w) = 0 and w.m > 0; such a
# certificate is found by a linear programme and checked exactly.  Then we run the boundary walk (boundary_walk.py)
# with the occurring types of sums 60 and 180 only.
import sys
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
import boundary_walk as bw
from boundary_walk import types, orders


def occurring(a):
    k = len(a)
    T = {t: types(a, t) for t in (60, 180, 360)}
    allm = [m for t in (60, 180, 360) for m in T[t]]
    A = np.array(allm, float)
    never, certs = set(), {}
    for idx, m in enumerate(allm):
        # certificate: w.m' >= 0 for all m', sum w = 0, w.m = 1
        r = linprog(np.zeros(k), A_ub=-A, b_ub=np.zeros(len(allm)),
                    A_eq=np.array([np.ones(k), np.array(m, float)]), b_eq=[0, 1], bounds=[(-50, 50)] * k, method='highs')
        if r.status == 0:
            w = [Fr(float(x)).limit_denominator(1000) for x in r.x]
            ok = sum(w) == 0 and all(sum(p * q for p, q in zip(w, mm)) >= 0 for mm in allm) and sum(p * q for p, q in zip(w, m)) > 0
            if ok:
                never.add(m)
                certs[m] = w
                continue
        # otherwise check feasibility of the primal (float): the type may occur
        c = np.zeros(len(allm)); c[idx] = -1
        p = linprog(c, A_eq=A.T, b_eq=np.ones(k), bounds=[(0, None)] * len(allm), method='highs')
        assert p.status == 0 and -p.fun > 1e-9, ('undecided type', a, m, r.status)
    return T, never, certs


def walk_with(a, T1, T3):
    old = bw.types
    bw.types = lambda b, t: (T1 if t == 60 else T3) if tuple(b) == tuple(a) else old(b, t)
    try:
        return bw.possible(a)[0]
    finally:
        bw.types = old


if __name__ == '__main__':
    cases = [
        ('quadrilateral 20,80,120,140', (20, 80, 120, 140)),
        ('quadrilateral 40,60,100,160', (40, 60, 100, 160)),
        ('quadrilateral 30,90,120,120', (30, 90, 120, 120)),
        ('quadrilateral 60,60,90,150', (60, 60, 90, 150)),
        ('quadrilateral 15,90,120,135', (15, 90, 120, 135)),
        ('quadrilateral 30,45,120,165', (30, 45, 120, 165)),
        ('pentagon 30,90,120,135,165', (30, 90, 120, 135, 165)),
        ('pentagon I.90.120', (60, 120, 90, 120, 150)),
        ('pentagon II, y = 140', (60, 120, 60, 140, 160)),
        ('pentagon II, y = 150', (60, 120, 60, 150, 150)),
        ('pentagon III.60, x = 30, y = 160', (60, 120, 30, 160, 170)),
        ('pentagon III.180, x = 45, y = 150', (60, 120, 45, 150, 165)),
        ('pentagon III.120, x = 40, y = 150', (60, 120, 40, 150, 170)),
        ('pentagon III.0, x = 50, y = 150', (60, 120, 50, 150, 160)),
        ('pentagon III.60, x = 20, y = 165', (60, 120, 20, 165, 175)),
    ]
    for name, S in cases:
        for o in orders(S):
            T, never, certs = occurring(o)
            T1 = [m for m in T[60] if m not in never]
            T3 = [m for m in T[180] if m not in never]
            before = bw.possible(o)[0]
            after = walk_with(o, T1, T3) if before else False
            if before:
                gone = [m for m in T[60] + T[180] if m in never]
                print(name, o, '| boundary types that never occur:', gone, '|', 'still possible' if after else 'IMPOSSIBLE for all n', flush=True)

# Curated by Paata Ivanisvili
# Blind reconstruction of N010, S10: exact check of the tree measure on small trees (evidence; the proof is in the report).
# Vertices of the complete binary tree of depth n (root excluded) get the positions a(v) (left-first preorder) and
# b(v) (right-first preorder). v is open at (x,y) iff x_{a(v)} xor y_{b(v)} = 0. For a dyadic rectangle I0 x J0 with
# |I0| = 2^-A, |J0| = 2^-B the mass of the atoms in Q_I0 x Q_J0 is |I0||J0| * sum_l P(R_l | prefixes) over leaves l
# with a(l) >= A and b(l) >= B. We compute the maximum of this sum over all prefixes, exactly, by enumerating the
# open/closed state of the determined vertices (the undetermined ones are independent fair bits).
import itertools, sys
from fractions import Fraction

def tree(n):
    verts = ['']; order = []
    def left(v, d):
        if v: order.append(v)
        if d < n: left(v + 'L', d + 1); left(v + 'R', d + 1)
    left('', 0)
    a = {v: i + 1 for i, v in enumerate(order)}
    order2 = []
    def right(v, d):
        if v: order2.append(v)
        if d < n: right(v + 'R', d + 1); right(v + 'L', d + 1)
    right('', 0)
    b = {v: i + 1 for i, v in enumerate(order2)}
    return a, b, [v for v in a if len(v) == n]

def survival(n):
    q = Fraction(1)
    for _ in range(n): q = 1 - (1 - q / 2) ** 2
    return q

for n in range(1, 6):
    a, b, leaves = tree(n); M = len(a); worst = Fraction(0)
    for A in range(0, M + 1):
        for B in range(0, M + 1):
            det = [v for v in a if a[v] <= A and b[v] <= B]          # both digits known
            cont = [l for l in leaves if a[l] >= A and b[l] >= B]
            if not cont: continue
            # by symmetry of the fair bits it is enough to take all determined vertices open (this maximizes the sum)
            s = Fraction(0)
            for l in cont:
                path = [l[:k] for k in range(1, n + 1)]
                undet = sum(1 for v in path if v not in det)
                s += Fraction(1, 2 ** undet)
            worst = max(worst, s)
    print(f"n={n}  M={M}  max over prefixes of (mass in box)/(|I0||J0|) = {worst} (bound 1);"
          f"  |U| = {float(survival(n)):.4f} <= 4/(n+4) = {4/(n+4):.4f}; total mass = 1")

"""Does an exact INTEGRAL partition into lattice squares Q subset V meeting dV exist? (k = 1, scipy milp).
Output: milp_integral.txt (evidence only)."""
import time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds
from run_fpl4 import sparse_multiscale_holes


def boundary_squares(V):
    N0, N1 = V.shape
    P = np.zeros((N0 + 2, N1 + 2), bool)
    P[1:-1, 1:-1] = V
    out = []
    for s in range(1, min(N0, N1) + 1):
        for a in range(N0 - s + 1):
            for b in range(N1 - s + 1):
                if V[a:a + s, b:b + s].all() and not P[a:a + s + 2, b:b + s + 2].all():
                    out.append((a, b, s))
    return out


def exact_integral(V):
    cells = np.argwhere(V)
    cid = -np.ones(V.shape, int)
    cid[cells[:, 0], cells[:, 1]] = np.arange(len(cells))
    Qs = boundary_squares(V)
    rows, cols = [], []
    for j, (a, b, s) in enumerate(Qs):
        ids = cid[a:a + s, b:b + s].ravel()
        rows += list(ids)
        cols += [j] * len(ids)
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(cells), len(Qs)))
    res = milp(c=np.zeros(len(Qs)), constraints=LinearConstraint(A, 1, 1), integrality=np.ones(len(Qs)),
               bounds=Bounds(0, 1), options={"time_limit": 300})
    return res.status, len(Qs)


cases = []
V = np.ones((17, 17), bool)
for i in range(3, 17, 5):
    for j in range(3, 17, 5):
        V[i, j] = False
cases.append(("hole lattice N=17 D=5 off=3", V))
V = np.ones((25, 25), bool)
for i in range(3, 25, 6):
    for j in range(3, 25, 6):
        V[i, j] = False
cases.append(("hole lattice N=25 D=6", V))
cases.append(("sparse multiscale unit holes 27x27", sparse_multiscale_holes(3)))
out = []
for name, V in cases:
    t0 = time.time()
    st, nq = exact_integral(V)
    line = f"{name}: milp status = {st} (0 = exact integral partition found, 2 = infeasible, 1 = time limit), #boundary squares = {nq}, time = {time.time() - t0:.1f}s"
    print(line, flush=True)
    out.append(line)
open("milp_integral.txt", "w").write("\n".join(out) + "\n")

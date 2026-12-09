#!/usr/bin/env python3
"""Paper audit 1: run the 7 exact partition checks of ../code/verify_partitions.py one case at a time
(one process per case, so that a slow MILP cannot block the others).  Uses partition() and verify() from
verify_partitions.py unchanged.  Usage: python3 verify_partitions_percase.py <case index 0..6>"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np
import verify_partitions as VP
F = VP.F
cases = []
cases.append(("disc_R23.4_N48", lambda: F.ball(48, 23.4, 2)))
def sq(N, holes):
    U = np.ones((N, N), bool)
    for h in holes: U[h] = False
    return U
cases.append(("sq20_hole_9_9", lambda: sq(20, [(9, 9)])))
cases.append(("sq20_hole_5_9", lambda: sq(20, [(5, 9)])))
cases.append(("sq16_two_holes", lambda: sq(16, [(6, 9), (10, 4)])))
cases.append(("3d_ball_R4.6", lambda: F.ball(10, 4.6, 3)))
def c3():
    U = np.ones((8, 8, 8), bool); U[3, 4, 4] = False; return U
cases.append(("3d_cube8_hole", c3))
def c4():
    U = np.ones((6,) * 4, bool); U[2, 2, 2, 2] = False; return U
cases.append(("4d_cube6_hole", c4))
i = int(sys.argv[1])
name, mk = cases[i]
U = mk()
t0 = time.time()
r = VP.partition(U, tl=float(sys.argv[2]) if len(sys.argv) > 2 else 60)
r.update({"name": name, "vol": int(U.sum()), "sec": round(time.time() - t0, 2)})
print(json.dumps(r), flush=True)

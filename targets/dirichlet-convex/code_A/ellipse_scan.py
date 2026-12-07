"""Scan axis-parallel ellipses x^2/X^2 + y^2/Y^2 <= 1 (lattice units X = lambda a, Y = lambda b).
Prints L (discrete), Lt (continuous), ratio, and L/sqrt(Y), Lt/sqrt(Y)."""
import sys, time
import numpy as np
from lebesgue import rows_ellipse, lebesgue_rows, cont_ellipse

osf = float(sys.argv[1]) if len(sys.argv) > 1 else 4
Ys = [int(v) for v in sys.argv[2].split(",")] if len(sys.argv) > 2 else [50, 100]
As = [float(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [1, 2, 4, 8, 16, 32, 64]
shift = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
print(f"# osf={osf} shift={shift}")
print("#   Y      A        X          L        Lt     L/Lt   L/sqrtY  Lt/sqrtY   sec")
for Y in Ys:
    for A in As:
        X = A * Y
        t = time.time()
        n, l, r = rows_ellipse(X + shift, Y + shift)
        M1 = int(osf * (2 * X + 4)); M2 = int(osf * (2 * Y + 4))
        L = lebesgue_rows(n, l, r, M1, M2, x1_half=True)
        Lt = cont_ellipse(X + shift, Y + shift)
        print(f"{Y:5d} {A:6.1f} {X:9.1f} {L:10.4f} {Lt:9.4f} {L/Lt:7.4f} {L/np.sqrt(Y):8.4f} {Lt/np.sqrt(Y):8.4f} {time.time()-t:6.1f}", flush=True)

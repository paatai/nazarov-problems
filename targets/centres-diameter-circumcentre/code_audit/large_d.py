# Curated by Paata Ivanisvili
"""Best m for the bodies of Corollary 4 for larger d (floating point; functions of table_Tc.py)."""
import io, contextlib, numpy as np
from scipy.optimize import minimize_scalar
exec(open("table_Tc.py").read().split("B = {m")[0])
for d in (16, 18, 20, 24, 30, 40, 60, 100):
    row = []
    for m in range(max(2, (d-1)//2-(4 if d < 50 else 7)), (d-1)//2+2):
        b = setup(m, 1<<12); r = minimize_scalar(lambda c: -ratio(m, d-m, c, b), bounds=(1e-4, .3), method="bounded", options=dict(xatol=1e-4)); row.append((m, -r.fun))
    k = max(row, key=lambda t: t[1]); print("d=%3d: best m = %d, floor((d-1)/2) = %d; "%(d, k[0], (d-1)//2)+", ".join("%d: %.5f"%t for t in row), flush=True)

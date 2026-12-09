"""Blind reconstruction D, numerics (evidence only): the two regimes separately.

(S) subcritical: L = 1.24, D <= 1.17 (n+1): max over D of sup_I K_V^{1/2} (Christoffel function of V).
(P) supercritical: L = 3, sqrt(2) D >= (1+eps)(n+m), eps = 0.05: max over D of sup_I K_V^{1/2},
    and min over D of lambda_min (Gram matrix of the remainders r_l = (I-Pi)(E U_l)).
"""
import sys
import numpy as np
from scan_V import analyse

ms = [int(x) for x in sys.argv[1].split(",")]
ns = [int(x) for x in sys.argv[2].split(",")]
eps = 0.05
for m in ms:
    for n in ns:
        DS = list(np.geomspace(1e-3, 0.3 * (n + 1), 10)) + list(np.linspace(0.3 * (n + 1), 1.17 * (n + 1), 40))
        worstS = max((analyse(n, m, D, 1.24)["supK"], D) for D in DS)
        D0 = (1 + eps) * (n + m) / np.sqrt(2)
        DP = list(np.linspace(D0, 3 * D0, 40)) + list(np.geomspace(3 * D0, 30 * D0, 10))
        resP = [analyse(n, m, D, 3.0) for D in DP]
        worstP = max((r["supK"], r["D"]) for r in resP)
        minlam = min((r["lmin"], r["D"]) for r in resP)
        print(f"m={m} n={n:5d}  (S) max supK={worstS[0]:.4f} at D/(n+1)={worstS[1]/(n+1):.3f}   "
              f"(P) max supK={worstP[0]:.4f} at D/D0={worstP[1]/D0:.2f}   min lambda_min={minlam[0]:.4f} at D/D0={minlam[1]/D0:.2f}",
              flush=True)

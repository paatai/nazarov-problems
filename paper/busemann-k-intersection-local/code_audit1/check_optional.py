# Curated by Paata Ivanisvili
"""Check of (7.2) in optional_theorem5.diff for m = 6, k = n/6 (floating point, evidence only).
F = ||.||_K^{-n+k}, H = F*F*F*F has degree -2k, its transform is (T_k f)^4 |xi|^{-4k}; so H on the sphere is a multiple of h = Lambda_{2k}((Lambda_k f)^4),
and (l/l_1)^{2k} = (mean h^3)^{1/3}.  Printed: min of (l/l_1)^{2k} - int (Lambda f)^6 and max of l/l_1; both inequalities of (7.2) say >= 0 and <= 1."""
import numpy as np
from check_paper import Zonal, bodies

for n in [2, 3, 5, 8]:
    Z = Zonal(n); k = n / 6; a, b = 9.0, 0.0
    for g in bodies(Z, 300):
        f = (g / Z.mean(g ** n) ** (1 / n)) ** (n - k); u = Z.op(f, Z.mult(k)); h = Z.op(u ** 4, Z.mult(2 * k))
        r = Z.mean(h ** 3) ** (1 / 3); a = min(a, r - Z.mean(u ** 6)); b = max(b, r ** (1 / (2 * k)))
    print(f"n={n}, k=n/6: min((l/l_1)^(2k) - int (Lambda f)^6) = {a:.2e}, max l/l_1 = {b:.7f}", flush=True)

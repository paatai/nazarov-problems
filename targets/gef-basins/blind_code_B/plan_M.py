import numpy as np
from cert_core import *
c12 = Fraction(5, 2) ** 12
coeffs = [Fraction(3, 10), Fraction(-1)] + [0] * 10 + [Fraction(-3, 10) / c12, 1 / c12]
F = Fam(coeffs, eps=2.0**-30, R0=3.0, name='g_M')
# critical points by Newton from a grid
found = []
for x in np.arange(-2.7, 2.71, 0.05):
    for y in np.arange(-2.7, 2.71, 0.05):
        z = complex(x, y)
        if abs(z) > 2.75: continue
        try:
            w = F.newton_crit(z, 40)
        except Exception:
            continue
        if not np.isfinite(w) or abs(w) > 2.7: continue
        G = F.g_np(w, 1) / F.g_np(w) - np.conj(w)
        if abs(G) > 1e-9: continue
        if all(abs(w - q) > 1e-6 for q in found): found.append(w)
rows = []
for w in found:
    ps = abs(F.psi_np(w)); U = F.U_np(w)
    rows.append((U, w, ps))
rows.sort(key=lambda t: -t[0])
for U, w, ps in rows:
    if abs(w) < 2.6:
        print('%-26s U=%.6f |psi|=%.4f %s' % (np.round(w, 5), U, ps, 'saddle' if ps > 1 else 'MAX'))

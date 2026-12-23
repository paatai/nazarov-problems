# Curated by Paata Ivanisvili
"""Independent check of (11.1) and Proposition 11.1 with the multilinear algebra of audit_forms.py."""
import numpy as np
from audit_forms import *
rng = np.random.default_rng(5)
def b_exact(Fm, z, ends):
    return Fm.bsum(z, ends)
for ths, e in (([0.7], (0, 1)), ([np.pi / 3], (0, 1)), ([np.pi / 2], (0, 1)), ([np.pi / 4], (1, 0)), ([0.6, 1.9], (1, 1)), ([], (1, 1)), ([], (1, 0)), ([2 * np.pi / 3, 0.9], (0, 1)), ([np.pi/3, 2*np.pi/3], (1, 1))):
    zs = [(2 * np.cos(t), 2) for t in ths] + ([(2.0, 2)] if e[0] else []) + ([(-2.0, 2)] if e[1] else [])
    A = poly_from_zeros(zs, extra=np.array([1.5, 0.3, 0.6]))
    ends = ([0.0] if e[0] else []) + ([np.pi] if e[1] else [])
    A2 = lambda x: np.polyval(np.polyder(np.polyder(A[::-1])), x)
    B0, Bp = 0.5 * A2(2.0), 0.5 * A2(-2.0)
    Fm = Form(A, ths, ends)
    # (11.1): c3 = 0 for resonant triples with one element in Theta_e
    om = Fm.om; w3 = 0
    for i, a in enumerate(om):
        for j, b in enumerate(om):
            if i >= Fm.nI or j >= Fm.nI:
                for s in (0, np.pi): w3 = max(w3, abs(sym(A, [a, b, -(a + b + s)])))
    lo = 1e9; hi = -1e9
    for _ in range(1500):
        z = rng.normal(size=len(ths)) + 1j * rng.normal(size=len(ths)); U = rng.normal() * e[0]; W = rng.normal() * e[1]
        nr = np.sqrt(np.sum(abs(z) ** 2) + U * U + W * W); z, U, W = z / nr, U / nr, W / nr
        en = ([U] if e[0] else []) + ([W] if e[1] else [])
        f = Fm.F(z, en)
        lb = 5 / 8 * B0 * U ** 4 * e[0] + 5 / 8 * Bp * W ** 4 * e[1]
        for zz, t in zip(z, ths):
            D = 2 * np.sin(t) ** 2 * A2(2 * np.cos(t)); nu = 0.25 * (U / np.tan(t / 2) - W * np.tan(t / 2))
            lb += D * (abs(zz) ** 4 / (4 * np.sin(t) ** 2) + 4 * nu ** 2 * abs(zz) ** 2)
        lo = min(lo, f.real - lb); hi = max(hi, f.real - lb)
    print("angles/pi", np.round(np.array(ths) / np.pi, 4), "zeros at (2,-2):", e, " max|c3| in (11.1): %.1e" % w3, " F - bound in [%.2e, %.2e]" % (lo, hi))

# Curated by Paata Ivanisvili
"""Supplement to checks_s2.py (evidence only): inequality (6.3) at deterministic complex points x_j + w_j, |w_j| = 1/T,
with w_j = x_j/T (radially outward), w_j = i e_j/T (imaginary tangential, e_j the unit eastward vector), over the whole sphere."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "checks_s2.py"), encoding="utf-8").read()
exec(src[:src.index('out("(1)')])
out("alpha  T  #points  lam_max(real)  lam_max(radial)  lam_max(i*tangential)")
for alpha in (0.0, 0.5):
    for T in (6, 12, 24):
        ls = band(alpha, T)
        sig2 = sum(2 * l + 1 for l in ls) / (4 * np.pi)
        n = int(4 * np.pi * T * T / 1.5)
        while min_sep(spiral(n)) * T < 1:
            n = int(n * 0.93)
        X = spiral(n)
        e = np.cross(np.array([[0.0, 0, 1]]), X)
        e /= np.linalg.norm(e, axis=1)[:, None]
        r = []
        for Z in (X + 0j, X * (1 + 1 / T) + 0j, X + 1j * e / T):
            r.append(op_norm(solid_kernel(Z, np.conj(Z), ls) / sig2, it=80))
        out(f"{alpha:4.1f} {T:3d} {n:6d} {r[0]:12.3f} {r[1]:14.3f} {r[2]:18.3f}")

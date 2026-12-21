"""Lemma 5 (a), (b), (5.1), (c) for m = 2: planar side integrated directly in R^2 from the explicit density
g of Lemma 5(a); sphere side by singularity-subtracted geodesic polar quadrature.  Evidence only."""
import sys
import numpy as np
from audit_lib import (sphere_field_on, planar_field, planar_mass, sphere_nodes, g_density, Phi, dPhi, B_s, U_sigma,
                       NPOLE, make_vmf, make_bump, make_sum, rot_toward_e1, unit)

rng = np.random.default_rng(7)
quick = "--quick" in sys.argv

print("== calibration with f = 1 (exact: R^s sigma = -B_s x; planar field from (I1), V from (I0)) ==")
one = lambda y: np.ones(np.atleast_2d(y).shape[0])
for s in (1.25, 1.75):
    worst_sph, worst_pl = 0.0, 0.0
    for xi in [np.array([0.3, -0.2]), np.array([2.0, 1.0]), np.array([-15.0, 4.0]), np.array([60.0, 0.0])]:
        x = Phi(xi)[0]
        R, U = sphere_field_on(x, one, s)
        worst_sph = max(worst_sph, np.linalg.norm(R + B_s(s) * x) / B_s(s), abs(U / U_sigma(s) - 1))
        F, V = planar_field(xi, one, s)
        n2 = xi @ xi
        Fex = -U_sigma(s) * xi * (1 + n2) ** (-(s + 1) / 2)
        Vex = U_sigma(s) * (1 + n2) ** ((1 - s) / 2)
        worst_pl = max(worst_pl, np.linalg.norm(F - Fex) / np.linalg.norm(Fex), abs(V / Vex - 1))
    print(f"s={s}: sphere rel err {worst_sph:.1e}; planar rel err {worst_pl:.1e}")

dens = {
    "vMF(k=4, generic axis)": make_vmf(4.0, [1.0, 2.0, -1.0]),
    "bump through N (C^3 edge, supp nu unbounded)": make_bump(rot_toward_e1(0.26), 0.8, power=4),
    "vMF near N + bump near S-pole + equator bump": make_sum(make_vmf(6.0, rot_toward_e1(0.09)),
                                                            make_bump(rot_toward_e1(np.pi - 0.3), 0.7),
                                                            make_bump([1.0, 1.0, 0.1], 0.5), weights=[1.0, 0.7, 2.0]),
}

pts = [rng.uniform(-2.5, 2.5, 2) for _ in range(6 if quick else 14)]
for rad in (5.0, 12.0, 40.0):
    for ang in (0.3, 2.0, 4.1):
        pts.append(rad * np.array([np.cos(ang), np.sin(ang)]))

for s in (1.25, 1.5, 1.75):
    for name, f in dens.items():
        y, d, w = sphere_nodes(NPOLE)
        massS = np.sum(w * f(y) * np.linalg.norm(d, axis=1) ** (1 - s))
        massP = planar_mass(f, s)
        e51, e5b, ratio_c, ratio_mid, normal = 0.0, 0.0, 0.0, 0.0, 0.0
        for xi in pts:
            x = Phi(xi)[0]
            R, U = sphere_field_on(x, f, s)
            T = R - (x @ R) * x
            n2 = xi @ xi
            rhs = -xi * (1 + n2) ** (-(s + 1) / 2) * U + (1 + n2) ** ((1 - s) / 2) * dPhi(xi).T @ T
            F, V = planar_field(xi, f, s)
            scale = (1 + n2) ** (-s / 2) * (U + 2 * np.linalg.norm(T))
            e51 = max(e51, np.linalg.norm(F - rhs) / scale)
            e5b = max(e5b, abs(V / ((1 + n2) ** ((1 - s) / 2) * U) - 1))
            ratio_c = max(ratio_c, np.linalg.norm(F) / np.linalg.norm(R))
            ratio_mid = max(ratio_mid, np.linalg.norm(F) / (U + 2 * np.linalg.norm(T)))
            normal = max(normal, abs(x @ R + U / 2) / U)
        print(f"s={s} {name}:\n   mass rel err {abs(massP / massS - 1):.1e}; (5.1) max err/scale {e51:.1e}; "
              f"Lemma5(b) max rel err {e5b:.1e}; |x.R+U/2|/U {normal:.1e};\n"
              f"   max |R2 nu|/(U+2|T|) = {ratio_mid:.4f} (<=1 claimed); max |R2 nu(xi)|/|R mu(Phi xi)| = {ratio_c:.4f} "
              f"(<= 2 sqrt2 = 2.8284 claimed)")
        sys.stdout.flush()

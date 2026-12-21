"""Lemma 2 / 2' for projected measures with unbounded support (caps at or through the pole N), Proposition 6,
Lemma 3 (two-sided inequality and growth ratio against c_g), and sphere-level ratios (Proposition 11, theta/Lambda,
sup over R^3 / Lambda) for caps at or near N.  Evidence only; grids give lower bounds for every supremum."""
import sys
import time
import numpy as np
from scipy.special import gamma
from audit_lib import (sphere_field_on, sphere_field_off, sphere_mass_ball, planar_field, planar_quantities, Phi,
                       g_density, NPOLE, make_bump, make_sum, rot_toward_e1, unit, frame)

FAST = dict(nphi=128, npan=2, nphi_far=512)


def rho_m(m, s):
    return gamma((m - s) / 2) * gamma((m + 1) / 2) / (gamma(m / 2) * gamma((m + 1 - s) / 2))


def c_g(s, m=2):
    return 2 ** s * (s - 1) * rho_m(m, s) / (2 ** (s - 1) - 1)


def check_rho(s, m=2):
    """rho_m(s) = int P_1(v)|v| dv, by 1-D quadrature (m = 2)."""
    from scipy.integrate import quad
    al = m + 1 - s
    c = gamma((m + al) / 2) / (np.pi ** (m / 2) * gamma(al / 2))
    val = quad(lambda r: c * (1 + r * r) ** (-(m + al) / 2) * r * 2 * np.pi * r, 0, np.inf, limit=400)[0]
    return val


def cap_grid(center, ang, nr=9, nphi=20):
    c = unit(center)
    e1, e2 = frame(c)
    pts = [c]
    for th in np.linspace(0, ang, nr + 1)[1:] * 0.999:
        for ph in 2 * np.pi * np.arange(nphi) / nphi:
            pts.append(np.cos(th) * c + np.sin(th) * (np.cos(ph) * e1 + np.sin(ph) * e2))
    return np.array(pts)


def fibonacci(n):
    k = np.arange(n) + 0.5
    z = 1 - 2 * k / n
    ph = np.pi * (1 + 5 ** 0.5) * k
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)


def chord_to_angle(r0):
    return 2 * np.arcsin(min(r0 / 2, 1.0))


def run_case(name, f, bumps, s, planar_radii, do_growth=True):
    t0 = time.time()
    print(f"\n=== {name}, s = {s} ===")
    # ---- sphere level
    cap_pts = np.vstack([cap_grid(c, chord_to_angle(r0)) for c, r0 in bumps])
    cap_pts = cap_pts[f(cap_pts) > 0]
    vals = np.array([np.linalg.norm(sphere_field_on(x, f, s)[0]) for x in cap_pts])
    Lam = vals.max()
    allS = np.vstack([fibonacci(600), cap_pts])
    supS = max(np.linalg.norm(sphere_field_on(x, f, s)[0]) for x in allS)
    off = []
    for x in cap_pts[::3]:
        for dl in (-0.1, -0.02, -0.004, 0.004, 0.02, 0.1):
            off.append(np.linalg.norm(sphere_field_off((1 + dl) * x, f, s)[0]))
    supR3 = max(max(off), supS)
    theta = 0.0
    for x in cap_pts[::4]:
        for r in (0.02, 0.05, 0.1, 0.2, 0.4, 0.8, 1.6):
            theta = max(theta, sphere_mass_ball(x, r, f) / r ** s)
    print(f"Lambda(grid) = {Lam:.6g}; sup_S|R mu|/Lambda = {supS / Lam:.4f} (Prop 11: <= sqrt3 = 1.7321); "
          f"sup_grid(R^3)/Lambda = {supR3 / Lam:.4f}; theta_est/Lambda = {theta / Lam:.4f} "
          f"(C_theta = {2 ** (4 * s) * (1 + c_g(s)):.1f})")
    # ---- planar level: Lemma 2, 2', Proposition 6
    rows = []
    for rad in planar_radii:
        nang = 1 if rad == 0 else 24
        for k in range(nang):
            ang = 2 * np.pi * k / nang + 0.1
            xi = rad * np.array([np.cos(ang), np.sin(ang)])
            F, V = planar_field(xi, f, s, **FAST)
            ins = g_density(xi, f, s)[0] > 0
            rows.append((xi, F, V, ins))
    Fs = np.array([r[1] for r in rows])
    Vs = np.array([r[2] for r in rows])
    ins = np.array([r[3] for r in rows])
    nF = np.linalg.norm(Fs, axis=1)
    L = nF.max()
    print(f"planar grid: {ins.sum()} points in supp nu, {(~ins).sum()} in the hole")
    print(f"  sup|R2 nu|: supp {nF[ins].max():.6g}, hole {nF[~ins].max() if (~ins).any() else float('nan'):.6g}; "
          f"sup/Lambda = {L / Lam:.4f} (Prop 6: <= 4; via 5(c): <= 2sqrt2 = 2.8284)")
    worst = -np.inf
    for k in range(16):
        e = np.array([np.cos(np.pi * k / 8), np.sin(np.pi * k / 8)])
        G = Fs @ e
        if (~ins).any():
            worst = max(worst, G[~ins].max() - max(0.0, G[ins].max()))
    print(f"  Lemma 2: max_e [sup_hole e.F - max(0, sup_supp e.F)] = {worst:.3e} (<= 0 claimed)")
    if (~ins).any():
        print(f"  Lemma 2': sup_hole V - sup_supp V = {Vs[~ins].max() - Vs[ins].max():.3e} (<= 0 claimed)")
    # ---- Lemma 3
    if do_growth:
        cg = c_g(s)
        rlist = [0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0]
        best_ratio, lo_viol, up_viol = 0.0, -np.inf, -np.inf
        cen = [r[0] for r in rows][:: max(1, len(rows) // 40)]
        for xi in cen:
            sc = max(1.0, np.linalg.norm(xi))
            rl = [r * sc for r in rlist]
            tl = [2 * r for r in rl]
            F, V, D, M = planar_quantities(xi, f, s, t_list=tl, r_list=rl, **FAST)
            for r, t, Dv, Mv in zip(rl, tl, D, M):
                best_ratio = max(best_ratio, Mv / r ** s)
                lo_viol = max(lo_viol, (2 ** (s - 1) - 1) * t ** (1 - s) * Mv - Dv)
                up_viol = max(up_viol, (Dv - (s - 1) * L * t * rho_m(2, s)) / ((s - 1) * L * t * rho_m(2, s)))
        print(f"  Lemma 3: max nu(B(xi,r))/r^s = {best_ratio:.5g}; c_g*L = {cg * L:.5g} "
              f"(ratio {best_ratio / (cg * L):.4f} <= 1 claimed); 4 c_g Lambda = {4 * cg * Lam:.5g}")
        print(f"  Lemma 3 inequalities: max[(2^(s-1)-1)t^(1-s)nu(B(xi,t/2)) - D] = {lo_viol:.2e} (<= 0); "
              f"max[(D - (s-1)L t rho)/((s-1)L t rho)] = {up_viol:.3f} (<= 0)")
    print(f"  [{time.time() - t0:.0f}s]")
    sys.stdout.flush()


if __name__ == "__main__":
    for s in (1.2, 1.5, 1.85):
        print(f"rho_2({s}) closed form {rho_m(2, s):.10f}, quadrature {check_rho(s):.10f}; c_g = {c_g(s):.4f}")
    cases = []
    for r0 in (0.6, 0.2):
        R0 = 1 / np.tan(np.arcsin(r0 / 2))
        rad = [0.0] + list(np.geomspace(0.05 * R0, 4 * R0, 16))
        cases.append((f"cap centred at N, chordal radius {r0} (supp nu = {{|eta| >= {R0:.2f}}})",
                      make_bump(NPOLE, r0), [(NPOLE, r0)], rad))
    cB = rot_toward_e1(0.15)
    cases.append(("off-centre cap containing N (centre 0.15 rad from N, chordal radius 0.4)",
                  make_bump(cB, 0.4), [(cB, 0.4)], [0.0] + list(np.geomspace(0.2, 40, 18))))
    cC1, cC2 = rot_toward_e1(0.1), unit([1.0, 0.3, 0.05])
    cases.append(("cap containing N + small bump on the equator",
                  make_sum(make_bump(cC1, 0.5), make_bump(cC2, 0.3), weights=[1.0, 0.5]),
                  [(cC1, 0.5), (cC2, 0.3)], [0.0] + list(np.geomspace(0.1, 30, 18))))
    s_list = [float(a) for a in sys.argv[1:]] or [1.2, 1.5, 1.85]
    for s in s_list:
        for name, f, bumps, rad in cases:
            run_case(name, f, bumps, s, rad)

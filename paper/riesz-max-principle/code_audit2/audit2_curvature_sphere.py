"""Paper audit 2: s = 1 in R^3, axisymmetric configurations (evidence only; single-threaded).

For s = 1 the field K(z) = z/|z|^2 of a horizontal ring of radius r (mass lam per radian) at a point at horizontal
distance P > 0 from the axis and relative height Z is elementary:
    E_rho = (pi lam / P) (N/sqrt(Q) - 1),   E_z = -2 pi lam Z / sqrt(Q),
    N = r^2 - P^2 + Z^2,  Q = ((r-P)^2 + Z^2)((r+P)^2 + Z^2),
and N/sqrt(Q) - 1 = -4 P^2 Z^2 / (sqrt(Q)(N + sqrt(Q))) when N >= 0 (stable form).

Part 1 (Theorem C at (d,s) = (3,1)): unit sphere with uniform density 1 (A = 2 pi, field -2 pi x on the sphere and
-2 pi g(R) x/|x| outside), plus the profile lam |u|^{-1} g(eps log(|u|/r0)) on the tangent plane at p = e_3, with
r0 = eps e^{-1/eps}, g(t) = (1-|t|)_+ and lam = rho A / c_F = pi/2.  We compute sup over the support (tangent-plane part
and the whole sphere) and the field on the axis above p, and compare the ratio with (1 + pi^2/4)^{1/2}.

Part 2 (Theorem D): axisymmetric densities on the unit sphere; normal component, sup over S versus sup over supp f,
the cap bound (6.1), theta_mu <= 4A, and the ratio sup_{R^3} / sup_{supp}.
"""
import math

import numpy as np
from scipy.integrate import quad

PI = math.pi


def ring_kernel(r, P, Z):
    """(E_rho, E_z) per unit lam for a ring of radius r at height 0, point at (P, Z)."""
    if P == 0.0:
        return 0.0, -2 * PI * Z / (r * r + Z * Z)
    N = r * r - P * P + Z * Z
    Q = ((r - P) ** 2 + Z * Z) * ((r + P) ** 2 + Z * Z)
    sq = math.sqrt(Q)
    if N >= 0:
        er = -4 * PI * P * Z * Z / (sq * (N + sq))
    else:
        er = PI / P * (N / sq - 1)
    return er, -2 * PI * Z / sq


def g_out(t):
    """g(1+t) for t >= 0, computed without forming 1+t - 1."""
    if t == 0:
        return 1.0
    R = 1 + t
    return 1 / R + t * (2 + t) / (2 * R * R) * math.log((2 + t) / t)


gfun = lambda tau: max(0.0, 1.0 - abs(tau))

print("== Part 1: curvature boost at (d,s) = (3,1); limit (1+pi^2/4)^1/2 =", math.sqrt(1 + PI ** 2 / 4))
A = 2 * PI
lam = PI / 2
for eps in [0.2, 0.1, 0.05, 0.03, 0.02]:
    r0 = eps * math.exp(-1 / eps)
    V = 1 / eps

    def prof_field(P, Z):
        """Field of the profile (physical density lam |u|^{-1} g(eps log(|u|/r0))) at (P, Z) relative to p."""
        def integrand(v, comp):
            r = r0 * math.exp(v)
            return lam * gfun(eps * v) * r * ring_kernel(r, P, Z)[comp]
        pts = [0.0]
        if P > 0:
            vP = math.log(P / r0)
            if -V < vP < V:
                pts.append(vP)
        pts = sorted(set([-V] + pts + [V]))
        out = []
        for comp in (0, 1):
            tot = 0.0
            for lo, hi in zip(pts[:-1], pts[1:]):
                tot += quad(integrand, lo, hi, args=(comp,), limit=400, epsabs=0, epsrel=1e-10)[0]
            out.append(tot)
        return out

    def Gint(P):
        """int_0^P g(eps log(r/r0)) dr (in-plane Gauss law)."""
        vP = min(math.log(P / r0), V)
        if vP <= -V:
            return 0.0
        pts = sorted(set([-V, vP] + ([0.0] if -V < 0 < vP else [])))
        return sum(quad(lambda v: gfun(eps * v) * r0 * math.exp(v), lo, hi, limit=200, epsrel=1e-12)[0]
                   for lo, hi in zip(pts[:-1], pts[1:]))

    # (i) tangent-plane support: rho in [r0 e^{-V}, eps]
    best_plane = 0.0
    for lv in np.linspace(-V, V, 801):
        P = r0 * math.exp(lv)
        R = math.sqrt(1 + P * P)
        tR = P * P / (R + 1)
        gs = g_out(tR)
        hor = 2 * PI * gs * P / R + 2 * PI * lam * Gint(P) / P
        ver = 2 * PI * gs / R
        best_plane = max(best_plane, math.hypot(hor, ver))
    # (ii) sphere: polar angle th from p; relative coordinates (sin th, -2 sin^2(th/2))
    best_sph = A  # value at p
    ths = list(r0 * np.exp(np.linspace(-V - 2, V + 0.5, 700))) + list(np.linspace(eps, PI - 1e-9, 200))
    for th in ths:
        P = math.sin(th)
        Z = -2 * math.sin(th / 2) ** 2
        er, ez = prof_field(P, Z)
        x = (math.sin(th), math.cos(th))  # (horizontal, vertical) of the point on the unit sphere
        fx, fz = -A * x[0] + er, -A * x[1] + ez
        best_sph = max(best_sph, math.hypot(fx, fz))
    sup_supp = max(best_plane, best_sph)
    # axis above p: height t
    best_axis = 0.0
    for lt in np.linspace(math.log(r0) - 3, math.log(eps) + 2, 400):
        t = math.exp(lt)
        ez = prof_field(0.0, t)[1]
        best_axis = max(best_axis, 2 * PI * g_out(t) - ez)
    print(f"eps={eps:<5} r0={r0:.3e}  sup on plane part {best_plane:.6f}  sup on sphere {best_sph:.6f}"
          f"  (limit sqrt(A^2+lam^2 c_F^2) = {math.hypot(A, lam * 2 * PI):.6f})  max on axis {best_axis:.6f}"
          f" (limit A + lam N0 = {A + lam * PI ** 2:.6f})  ratio {best_axis / sup_supp:.6f}")

print("\n== Part 2: axisymmetric densities on the unit sphere (Theorem D) ==")


def sphere_field(f, P, Zabs, th_pts):
    """Field at (P, Zabs) (absolute height) of f(theta') dsigma on the unit sphere; f supported per th_pts."""
    def integrand(tp, comp):
        r = math.sin(tp)
        return f(tp) * math.sin(tp) * ring_kernel(r, P, Zabs - math.cos(tp))[comp]
    out = []
    for comp in (0, 1):
        tot = 0.0
        for lo, hi in zip(th_pts[:-1], th_pts[1:]):
            if hi > lo:
                tot += quad(integrand, lo, hi, args=(comp,), limit=400, epsabs=1e-12, epsrel=1e-10)[0]
        out.append(tot)
    return out


tests = {
    "cap (1-(th/0.5)^2)_+^2": (lambda t: max(0.0, 1 - (t / 0.5) ** 2) ** 2, [0.0, 0.5]),
    "narrow cap (1-(th/0.1)^2)_+": (lambda t: max(0.0, 1 - (t / 0.1) ** 2), [0.0, 0.1]),
    "two caps (N strong, S weak)": (lambda t: max(0.0, 1 - (t / 0.4) ** 2) + 0.3 * max(0.0, 1 - ((PI - t) / 0.7) ** 2),
                                    [0.0, 0.4, PI - 0.7, PI]),
    "band 0.8<th<1.6": (lambda t: max(0.0, 1 - ((t - 1.2) / 0.4) ** 2), [0.8, 1.6]),
}
for name, (f, supp) in tests.items():
    M = 2 * PI * sum(quad(lambda t: f(t) * math.sin(t), lo, hi, limit=200)[0] for lo, hi in zip(supp[:-1], supp[1:]))
    in_supp = lambda t: any(lo <= t <= hi for lo, hi in zip(supp[0::2], supp[1::2])) and f(t) > 0
    normals, tang_all, tang_supp, mod_all, mod_supp = [], [], [], [], []
    for th in np.linspace(1e-4, PI - 1e-4, 181):
        P, Z = math.sin(th), math.cos(th)
        pts = sorted(set([0.0, PI] + supp + [th]))
        er, ez = sphere_field(f, P, Z, pts)
        nrm = er * math.sin(th) + ez * math.cos(th)
        tan = er * math.cos(th) - ez * math.sin(th)
        normals.append(nrm)
        tang_all.append(abs(tan))
        mod_all.append(math.hypot(er, ez))
        if f(th) > 0:
            tang_supp.append(abs(tan))
            mod_supp.append(math.hypot(er, ez))
    Aval = max(mod_supp)
    tau = max(tang_all)
    # sup off the sphere on a polar grid (R, angle), R in (0, 3]
    best_off = 0.0
    for R in list(np.linspace(0.05, 0.95, 19)) + list(1 + np.array([-0.02, -0.005, -0.001, 0.001, 0.005, 0.02, 0.05,
                                                                       0.1, 0.2, 0.4, 0.7, 1.0, 2.0])):
        for ang in np.linspace(0.0, PI, 61):
            P, Z = R * math.sin(ang), R * math.cos(ang)
            pts = sorted(set([0.0, PI] + supp))
            er, ez = sphere_field(f, P, Z, pts)
            best_off = max(best_off, math.hypot(er, ez))
    # cap bound (6.1) at sphere points x0 (axisymmetric -> any x0; use the pole and the equator), and theta_mu
    worst_cap, theta_est = -1e9, 0.0
    for c_th in [0.0, 0.25, 0.5, PI / 2, PI]:
        c = np.array([math.sin(c_th), 0.0, math.cos(c_th)])
        for r in [0.02, 0.05, 0.1, 0.2, 0.4, 0.8, 1.2, 1.6, 1.99]:
            # mu(B(c, r)): |y-c|^2 < r^2 iff cos(phi) > q(theta'); azimuthal measure 2 arccos(q), clipped
            def inner(tp):
                if f(tp) == 0:
                    return 0.0
                num = 1 - r * r / 2 - math.cos(tp) * math.cos(c_th)
                den = math.sin(tp) * math.sin(c_th)
                if den < 1e-15:
                    ext = 2 * PI if num < 0 else 0.0
                else:
                    q = num / den
                    ext = 2 * PI if q <= -1 else (0.0 if q >= 1 else 2 * math.acos(q))
                return f(tp) * math.sin(tp) * ext
            mass = sum(quad(inner, lo, hi, limit=400)[0] for lo, hi in zip(supp[:-1], supp[1:]))
            worst_cap = max(worst_cap, mass - (tau * r + M * r * r / 4))
            theta_est = max(theta_est, mass / r)
    print(f"{name}: M = {M:.6f}; normal component on S: min {min(normals):.8f} max {max(normals):.8f}"
          f" (-M/2 = {-M / 2:.8f}); sup_S|R| = {max(mod_all):.6f}, sup_supp|R| = {Aval:.6f};"
          f" sup off S (grid) = {best_off:.6f}; ratio >= {max(best_off, max(mod_all)) / Aval:.4f} (bound 19.2);"
          f" max[mu(B)-(tau r+M r^2/4)] = {worst_cap:.2e} (should be <= 0); theta est {theta_est:.4f} <= 4A = {4 * Aval:.4f}")

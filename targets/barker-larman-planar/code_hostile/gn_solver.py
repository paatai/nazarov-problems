"""Hostile audit: independent Gauss-Newton solver for the ansatz (K, R_{pi/2} K) near sqrt(2) B.

K is symmetric in both axes, rho(phi) = sum_{m even <= M} c_m cos(m phi), c_2 = delta fixed.
Chord on L_theta: roots phi1 < theta < phi2 of rho(phi) cos(phi - theta) = 1 (vectorised bisection + Newton),
ell = tan(phi2 - theta) - tan(phi1 - theta).  Analytic Jacobian by implicit differentiation of the roots:
d phi/d c_m = -cos(m phi) cos(phi - theta) / F_phi,  F_phi = rho' cos(phi - theta) - rho sin(phi - theta).
Equations: cosine coefficients L_m of ell, m = 2 mod 4, 2 <= m <= RES*M.
Mode sets: FREE   -> unknowns c_0, c_4, c_6, c_8, ... (all even m except 2)
           FIXEDW -> unknowns c_0, c_4, c_8, ... only (c_{4k+2} = 0 for k >= 1: the R-odd part of rho is delta cos 2 phi)
Step: minimum-weighted-norm least squares, weight (1+m)^WP, with backtracking.
MODE Q6: ansatz (K, -K) near (2/sqrt3) B: all cosine modes 0..M, c_3 = delta fixed, equations = odd modes of ell.
Usage: python gn_solver.py MODE M RES delta [init.npy|none] [out.npy] [WP]
"""
import sys
import numpy as np

MODE = sys.argv[1]
M = int(sys.argv[2])
RES = int(sys.argv[3])
delta = float(sys.argv[4])
init = sys.argv[5] if len(sys.argv) > 5 else "none"
out = sys.argv[6] if len(sys.argv) > 6 else None
WP = float(sys.argv[7]) if len(sys.argv) > 7 else 3.0
MRES = RES * M
G = 4 * max(256, 2 * MRES)
G -= G % 8
Q6 = (MODE == "Q6")
ms = np.arange(0, M + 1, 1 if Q6 else 2)
KM = 3 if Q6 else 2
if Q6:
    unk = np.array([m for m in ms if m != 3])
elif MODE == "FREE":
    unk = np.array([m for m in ms if m != 2])
else:
    unk = np.array([m for m in ms if m % 4 == 0])
eqm = np.arange(1, MRES + 1, 2) if Q6 else np.arange(2, MRES + 1, 4)
th = 2 * np.pi * np.arange(G) / G


def rho_all(c, phi):
    C = np.cos(np.outer(phi, ms))
    S = np.sin(np.outer(phi, ms))
    return C @ c, -(S * ms) @ c, C


def roots(c, side):
    lo = th - np.pi / 2 + 1e-12 if side < 0 else th.copy()
    hi = th.copy() if side < 0 else th + np.pi / 2 - 1e-12
    # g(theta) > 0 (rho > 1), g -> -1 at theta +- pi/2: bisection on the sign
    for _ in range(26):
        mid = 0.5 * (lo + hi)
        r, _, _ = rho_all(c, mid)
        g = r * np.cos(mid - th) - 1
        if side < 0:
            lo = np.where(g < 0, mid, lo); hi = np.where(g < 0, hi, mid)
        else:
            lo = np.where(g > 0, mid, lo); hi = np.where(g > 0, hi, mid)
    phi = 0.5 * (lo + hi)
    for _ in range(8):
        r, dr, _ = rho_all(c, phi)
        g = r * np.cos(phi - th) - 1
        dg = dr * np.cos(phi - th) - r * np.sin(phi - th)
        phi = phi - g / dg
    return phi


def ell_and_jac(c):
    p1 = roots(c, -1)
    p2 = roots(c, +1)
    ell = np.tan(p2 - th) - np.tan(p1 - th)
    J = np.zeros((G, len(ms)))
    for p, sg in [(p1, -1.0), (p2, 1.0)]:
        r, dr, C = rho_all(c, p)
        Fphi = dr * np.cos(p - th) - r * np.sin(p - th)
        dphi = -(C * np.cos(p - th)[:, None]) / Fphi[:, None]
        J += sg * dphi / np.cos(p - th)[:, None] ** 2
    return ell, J


def coeffs(f):
    F = np.fft.rfft(f, axis=0) / G
    return 2 * F.real


c = np.zeros(len(ms))
if init != "none":
    c0 = np.load(init)
    for i, m in enumerate(ms):
        if m < len(c0):
            c[i] = c0[m]
    if MODE == "FIXEDW":
        for i, m in enumerate(ms):
            if m % 4 == 2 and m != 2:
                c[i] = 0.0
else:
    c[0] = 2 / np.sqrt(3.0) if Q6 else np.sqrt(2.0)
c[list(ms).index(KM)] = delta
iu = np.array([list(ms).index(m) for m in unk])
Wd = (1.0 + unk) ** WP
best = None
for it in range(60):
    ell, J = ell_and_jac(c)
    F = coeffs(ell)[eqm]
    Jm = coeffs(J)[eqm][:, iu]
    nr = np.max(np.abs(F))
    if best is None or nr < best[0]:
        best = (nr, c.copy())
    if nr < 3e-16:
        break
    sw, *_ = np.linalg.lstsq(Jm / Wd[None, :], -F, rcond=1e-14)
    step = sw / Wd
    lam = 1.0
    for _ in range(25):
        ct = c.copy(); ct[iu] += lam * step
        Ft = coeffs(ell_and_jac(ct)[0])[eqm]
        if np.max(np.abs(Ft)) < nr:
            break
        lam /= 2
    if lam < 1e-6:
        break
    c = ct
nr, c = best
ell, _ = ell_and_jac(c)
Lall = coeffs(ell)
mm = np.arange(len(Lall))
D = ell - np.roll(ell, -(G // 2 if Q6 else G // 4))
mask = (mm % 2 == 1) if Q6 else (mm % 4 == 2)
lowmax = np.max(np.abs(Lall[mask & (mm <= M)]))
highmax = np.max(np.abs(Lall[mask & (mm > M)]))
# convexity numerator
php = 2 * np.pi * np.arange(8192) / 8192
Cp = np.cos(np.outer(php, ms)); Sp = np.sin(np.outer(php, ms))
r0 = Cp @ c; r1 = -(Sp * ms) @ c; r2 = -(Cp * ms ** 2) @ c
kmin = np.min(r0 * r0 + 2 * r1 * r1 - r0 * r2)
w_odd = np.max(np.abs(c[[i for i, m in enumerate(ms) if m % 4 == 2 and m != 2]])) if MODE == "FREE" else 0.0
if Q6:
    w_odd = np.max(np.abs(c[[i for i, m in enumerate(ms) if m % 2 == 1 and m != 3]]))
print(f"{MODE} M={M} RES={RES} delta={delta:g} WP={WP:g}: its={it+1} max|L_m|(m=2 mod 4,<= {MRES})={nr:.3e} "
      f"max|D|={np.max(np.abs(D)):.3e} [low m<=M {lowmax:.2e}, high m>M {highmax:.2e}] "
      f"min rho={r0.min():.4f} min k={kmin:.3f} max|c_(4k+2),k>=1|={w_odd:.2e} |c_M|={abs(c[-1]):.1e}", flush=True)
if out:
    full = np.zeros(M + 1)
    full[ms] = c
    np.save(out, full)

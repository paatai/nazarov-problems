"""Numerical evidence for the non-degeneracy lemmas and the explicit variance bound (constructor_A.md).

Checks:
 (1) B-matrix and conditional determinant against an independent formula on the unit sphere
     (Cov(d_u f(p), d_v f(q)) = P''(p.q)(u.q)(p.v) + P'(p.q)(u.v)), rescaled to S^2(nu).
 (2) D4(n) = (l-2)^2(l-6)/(512 l^3), l = n(n+1), vs the great-circle spectral measure.
 (3) s_n(rho) = det Cov(U(q)|U(p)) > 0 on (0, pi nu) for n = 3..N; minima on ranges; s_n(rho)/rho^10 near 0.
 (4) Lemma constants: near-diagonal s >= c1 rho^10 on (0, rho1]; Gegenbauer bound 1-g^2 >= rho^2/21 on (0, sqrt 6];
     far-range ||Btilde||_F^2 <= 1/4 for rho >= R0.
 (5) Explicit bound  V(n) := (2^{5/3}/(8 pi)) nu^4 int_0^pi |P_n(cos t)| s_n(nu t)^{-1/6} sin t dt  vs n^{7/2}.
"""
import sys
import numpy as np
import mpmath as mp
from scipy.special import j0, j1
from legendre_tools import (kernel_data, kernel_data_mp, detS_from_entries, detS, detS_mp, D4,
                            legendre_P_dP_ddP)

mp.mp.dps = 90
out = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)
    sys.stdout.flush()


# ---------------------------------------------------------------- (1) independent check of B
def B_independent(n, rho):
    nu = np.sqrt(n * (n + 1.0))
    th = rho / nu
    p = np.array([0.0, 0.0, 1.0])
    q = np.array([np.sin(th), 0.0, np.cos(th)])
    e1p = np.array([1.0, 0.0, 0.0])            # at p, towards q
    e1q = np.array([np.cos(th), 0.0, -np.sin(th)])  # at q, continuing direction
    e2 = np.array([0.0, 1.0, 0.0])
    x = p @ q
    P, dP, ddP = [float(v[0]) for v in legendre_P_dP_ddP(n, np.array([x]))]
    def c_fd(u, qq):   # Cov(d_u f(p), f(qq))
        return dP * (u @ qq)
    def c_dd(u, v):    # Cov(d_u f(p), d_v f(q))
        return ddP * (u @ q) * (p @ v) + dP * (u @ v)
    # rows f(p), d1 f(p), d2 f(p); cols f(q), d1 f(q), d2 f(q); derivatives scaled by 1/nu
    B = np.zeros((3, 3))
    B[0, 0] = P
    B[0, 1] = dP * (p @ e1q) / nu            # Cov(f(p), d_v f(q)) = P'(p.q)(p.v)
    B[0, 2] = dP * (p @ e2) / nu
    B[1, 0] = c_fd(e1p, q) / nu
    B[2, 0] = c_fd(e2, q) / nu
    B[1, 1] = c_dd(e1p, e1q) / nu ** 2
    B[1, 2] = c_dd(e1p, e2) / nu ** 2
    B[2, 1] = c_dd(e2, e1q) / nu ** 2
    B[2, 2] = c_dd(e2, e2) / nu ** 2
    return B


log("== (1) independent check of B and det S ==")
for n in [3, 7, 20]:
    for rho in [0.3, 2.0, 7.5]:
        k, k1, k2, qt = kernel_data(n, np.array([rho]))
        Bm = np.array([[k[0], k1[0], 0], [-k1[0], -k2[0], 0], [0, 0, qt[0]]])
        Bi = B_independent(n, rho)
        A = np.diag([1, .5, .5])
        S = A - Bi.T @ np.linalg.inv(A) @ Bi
        log(f"n={n:3d} rho={rho:4.1f}  max|B-B_indep|={np.abs(Bm-Bi).max():.2e}  "
            f"detS(indep)={np.linalg.det(S):.6e}  detS(block)={detS(n, np.array([rho]))[0]:.6e}")

# Hessian traceless-part variance: Var(a) = Var((f11-f22)/2) = 1/8 - 1/(4 nu^2).
# From the covariance: E f11^2 etc. via 4th derivatives of k at 0 using k(rho) Taylor: m4 = (3l-2)/(8l).
log("\n== Hessian check: Var a = (E f11^2 - E f11 f22)/2 ; planar formulas need curvature terms, so use the Bochner value ==")
for n in [3, 10, 100]:
    l = n * (n + 1.0)
    log(f"n={n}: sigma^2 = 1/8 - 1/(4 nu^2) = {1/8 - 1/(4*l):.6f}  (8 sigma^4 = {8*(1/8-1/(4*l))**2:.6f} <= 1/8)")

# ---------------------------------------------------------------- (2) D4 vs spectral measure
log("\n== (2) D4 closed form vs spectral measure of the great-circle process ==")
from math import comb
for n in [3, 4, 5, 10, 50, 200]:
    nu = np.sqrt(n * (n + 1.0))
    a = np.array([comb(2 * j, j) / 4.0 ** j for j in range(n + 1)])
    w = np.array([a[j] * a[n - j] for j in range(n + 1)])
    lam = np.array([(n - 2 * j) / nu for j in range(n + 1)])
    m = [np.sum(w * lam ** (2 * i)) for i in range(4)]
    d4 = (m[0] * m[2] - m[1] ** 2) * (m[1] * m[3] - m[2] ** 2)
    log(f"n={n:4d}: sum w = {w.sum():.12f}, m2={m[1]:.10f}, D4(spec)={d4:.10e}, D4(formula)={D4(n):.10e}, max|lam|={lam.max():.4f}")

# ---------------------------------------------------------------- (3) positivity scan
log("\n== (3) s_n(rho) on (0, pi nu/2] (symmetric about pi nu/2) ==")
rho1 = 0.0441
R0 = 160.0
res = {}
for n in list(range(3, 41)) + [50, 60, 80, 100, 150, 200, 300, 400, 600]:
    nu = np.sqrt(n * (n + 1.0))
    rr = np.linspace(rho1, np.pi * nu / 2, 20000)
    s = detS(n, rr)
    i = np.argmin(s)
    # near diagonal in high precision
    small = [mp.mpf(10) ** (-e) for e in np.linspace(1.36, 6, 12)]
    ratios = [detS_mp(n, r) / r ** 10 for r in small]
    res[n] = (s.min(), rr[i])
    log(f"n={n:4d}: min_[rho1, pi nu/2] s = {s.min():.5e} at rho={rr[i]:8.3f};  "
        f"min s/rho^10 on rho in [1e-6, 0.0441] = {float(min(ratios)):.4e};  s(pi nu/2)={detS(n, np.array([np.pi*nu/2]))[0]:.4f}")

# RPW limit
log("\n== RPW limit s_inf(rho) ==")
rr = np.linspace(rho1, 200, 200000)
k, k1, k2, qt = j0(rr), -j1(rr), -j0(rr) + j1(rr) / rr, j1(rr) / rr
sinf = detS_from_entries(k, k1, k2, qt)[0]
log(f"min_[0.0441, 200] s_inf = {sinf.min():.5e} at rho = {rr[np.argmin(sinf)]:.3f}; s_inf(200) = {sinf[-1]:.5f}; det A = 0.25")
for a, b in [(0.0441, 1), (1, 5), (5, 20), (20, 60), (60, 200)]:
    msk = (rr >= a) & (rr <= b)
    log(f"   min on [{a}, {b}] = {sinf[msk].min():.5e}")

# ---------------------------------------------------------------- (4) lemma constants
log("\n== (4a) Gegenbauer: 1 - g^2 >= rho^2/21 on (0, sqrt 6], n >= 3 ==")
worst = np.inf
for n in range(3, 400):
    nu = np.sqrt(n * (n + 1.0))
    rr = np.linspace(1e-4, np.sqrt(6), 4000)
    _, _, _, qt = kernel_data(n, rr)
    g = 2 * qt
    worst = min(worst, np.min((1 - g ** 2) / (rr ** 2 / 21)))
log(f"min over n in [3,400], rho in (0, sqrt6] of (1-g^2)/(rho^2/21) = {worst:.4f}  (lemma needs >= 1)")

log("\n== (4b) near-diagonal: s_n(rho) >= c1 rho^10 on (0, 0.0441], c1 = D4(3)/(576*21) ==")
c1 = D4(3) / (576 * 21)
log(f"c1 = {c1:.4e}")
worst = mp.inf
for n in list(range(3, 60)) + [80, 120, 200, 400, 800]:
    for e in np.linspace(1.3557, 8, 25):
        r = mp.mpf(10) ** (-e)
        val = detS_mp(n, r) / (r ** 10 * c1)
        worst = min(worst, val)
log(f"min of s/(c1 rho^10) over the grid = {float(worst):.4f}  (lemma needs >= 1)")

log("\n== (4c) far range: ||Btilde||_F^2 = k^2 + 4k'^2 + 4k''^2 + 4qt^2 and the analytic majorant ==")
for n in [20, 50, 100, 400, 2000]:
    nu = np.sqrt(n * (n + 1.0))
    for R in [40.0, 160.0]:
        if R > np.pi * nu / 2:
            continue
        rr = np.linspace(R, np.pi * nu / 2, 200000)
        k, k1, k2, qt = kernel_data(n, rr)
        F2 = k ** 2 + 4 * k1 ** 2 + 4 * k2 ** 2 + 4 * qt ** 2
        log(f"n={n:5d} R0={R:5.0f}: max_[R0, pi nu/2] ||Bt||_F^2 = {F2.max():.4f};  max rho*||Bt||_F^2 = {(rr*F2).max():.3f}")

# ---------------------------------------------------------------- (5) the explicit bound
log("\n== (5) explicit bound V(n) = (2^{5/3}/(8 pi)) nu^4 int_0^pi |P_n(cos t)| s_n(nu t)^{-1/6} sin t dt ==")
pref = 2 ** (5 / 3) / (8 * np.pi)
for n in [3, 5, 10, 20, 40, 80, 160, 320, 640]:
    nu = np.sqrt(n * (n + 1.0))
    # integrate over t in (0, pi/2] and double; split [0, t1] analytic-ish with fine log grid
    t_small = np.logspace(-9, np.log10(0.05 / nu), 4000)
    t_big = np.linspace(0.05 / nu, np.pi / 2, 400000)
    tot = 0.0
    for tt in (t_small, t_big):
        rr = nu * tt
        if tt is t_small:
            sv = np.array([float(detS_mp(n, mp.mpf(r))) for r in rr[::40]])
            sv = np.interp(np.log(rr), np.log(rr[::40]), np.log(sv))
            sv = np.exp(sv)
        else:
            sv = detS(n, rr)
        P = legendre_P_dP_ddP(n, np.cos(tt))[0]
        f = np.abs(P) * sv ** (-1 / 6) * np.sin(tt)
        tot += np.trapezoid(f, tt)
    V = pref * nu ** 4 * 2 * tot
    log(f"n={n:4d}: V(n) = {V:.5e},  V/n^3.5 = {V/n**3.5:.4f},  n^4 = {n**4:.3e}")

with open("nondeg_output.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")

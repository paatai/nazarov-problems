"""Hostile audit: independent high-precision check of constructor A's stored candidate bodies.

Body K: radial function rho(phi) = sum_m c_m cos(m phi), with the float64 coefficients of a stored .npy file
taken EXACTLY (each binary64 number converted exactly to an mpf).  Partner body: g K with g = rotation by 2 pi/s
(s = 4: R_{pi/2}; s = 2: -id).  ell_{gK}(theta) = ell_K(theta - 2 pi/s), so the defect is max |ell(theta) - ell(theta + 2 pi/s)|.

Chord on L_theta = {<x,u(theta)> = 1}: the boundary points are rho(phi) u(phi) with rho(phi) cos(phi - theta) = 1,
one root phi1 in (theta - pi/2, theta), one root phi2 in (theta, theta + pi/2); their positions along L_theta are
tan(phi - theta), so ell(theta) = tan(phi2 - theta) - tan(phi1 - theta).  Roots: double-precision sign scan + brentq
(also checks that each half-interval has exactly one sign change), then Newton in mpmath at DPS digits.
No Poncelet parametrisation, no symmetry assumption, no use of the constructor's code.

Convexity: k(phi) = rho^2 + 2 rho'^2 - rho rho'' > 0 on a grid of NPHI points, plus a Lipschitz margin
|k'| <= 2|rho||rho'| + 3|rho'||rho''| + |rho||rho'''| bounded by coefficient sums; same for min rho > 1.
Usage: python hp_verify.py s DPS NTH NRAND file1.npy [file2.npy ...]
"""
import sys
import numpy as np
import mpmath as mp
from scipy.optimize import brentq

s = int(sys.argv[1])
mp.mp.dps = int(sys.argv[2])
NTH = int(sys.argv[3])
NRAND = int(sys.argv[4])
files = sys.argv[5:]
TOL = mp.mpf(10) ** (-(mp.mp.dps - 4))


def make(cf):
    c = [mp.mpf(float(x)) for x in cf]
    M = len(c) - 1

    def rho_d(phi):
        cp, sp_ = mp.cos(phi), mp.sin(phi)
        Cm1, C0 = cp, mp.mpf(1)       # cos(-phi)=cos phi, cos 0
        Sm1, S0 = -sp_, mp.mpf(0)
        r, dr = c[0], mp.mpf(0)
        for m in range(1, M + 1):
            C1 = 2 * cp * C0 - Cm1
            S1 = 2 * cp * S0 - Sm1
            r += c[m] * C1
            dr -= m * c[m] * S1
            Cm1, C0, Sm1, S0 = C0, C1, S0, S1
        return r, dr
    return c, rho_d


def chord(cf_np, rho_d, theta_f):
    m = np.arange(len(cf_np))
    g = lambda ph: float(np.cos(m * ph) @ cf_np) * np.cos(ph - theta_f) - 1.0
    roots = []
    for lo, hi in [(theta_f - np.pi / 2 + 1e-9, theta_f), (theta_f, theta_f + np.pi / 2 - 1e-9)]:
        xs = np.linspace(lo, hi, 241)
        gs = np.array([g(x) for x in xs])
        nsc = int(np.sum(np.sign(gs[1:]) != np.sign(gs[:-1])))
        if nsc != 1:
            raise RuntimeError(f"theta={theta_f}: {nsc} sign changes")
        roots.append(brentq(g, lo, hi, xtol=1e-15, rtol=1e-15, maxiter=200))
    th = mp.mpf(theta_f)
    out = []
    for r0 in roots:
        phi = mp.mpf(r0)
        for _ in range(30):
            r, dr = rho_d(phi)
            cs, sn = mp.cos(phi - th), mp.sin(phi - th)
            G = r * cs - 1
            dG = dr * cs - r * sn
            step = G / dG
            phi -= step
            if abs(step) < TOL:
                break
        out.append(phi)
    return mp.tan(out[1] - th) - mp.tan(out[0] - th), out


def analyse(fname):
    cf = np.load(fname)
    c, rho_d = make(cf)
    M = len(cf) - 1
    mm = np.arange(M + 1)
    shift = NTH // s
    assert NTH % s == 0
    thetas = [2 * np.pi * j / NTH for j in range(NTH)]
    ell = []
    pts = []
    for t in thetas:
        L, phis = chord(cf, rho_d, t)
        ell.append(L)
        pts.append(phis)
    D = [ell[j] - ell[(j + shift) % NTH] for j in range(NTH)]
    Dmax = max(abs(x) for x in D)
    # off-grid random thetas
    rng = np.random.default_rng(12345)
    Dr = []
    for t in rng.uniform(0, 2 * np.pi, NRAND):
        L1, _ = chord(cf, rho_d, t)
        L2, _ = chord(cf, rho_d, t + 2 * np.pi / s)
        Dr.append(abs(L1 - L2))
    Drmax = max(Dr) if Dr else mp.mpf(0)
    # spectrum of the defect (D is O(1e-13): float64 keeps its leading digits)
    Df = np.array([float(x) for x in D])
    F = np.abs(np.fft.rfft(Df)) / NTH * 2
    top = np.argsort(F)[::-1][:6]
    ellf = np.array([float(x) for x in ell])
    # geometry: rho on a fine grid, convexity with Lipschitz margin
    NPHI = 1 << 16
    ph = 2 * np.pi * np.arange(NPHI) / NPHI
    C = np.cos(np.outer(ph, mm)); S = np.sin(np.outer(ph, mm))
    r0 = C @ cf; r1 = -(S * mm) @ cf; r2 = -(C * mm ** 2) @ cf
    k = r0 * r0 + 2 * r1 * r1 - r0 * r2
    a = [np.sum(np.abs(cf) * mm ** j) for j in range(4)]
    Lk = 2 * a[0] * a[1] + 3 * a[1] * a[2] + a[0] * a[3]
    h = 2 * np.pi / NPHI
    kmin_cert = k.min() - Lk * h / 2
    rmin_cert = r0.min() - a[1] * h / 2
    rrot = np.cos(np.outer(ph - 2 * np.pi / s, mm)) @ cf
    drad = np.max(np.abs(r0 - rrot))
    # Hausdorff distance via support functions h(t) = max_phi rho(phi) cos(phi - t)
    X, Y = r0 * np.cos(ph), r0 * np.sin(ph)
    ts = 2 * np.pi * np.arange(2048) / 2048
    hK = np.array([np.max(X * np.cos(t) + Y * np.sin(t)) for t in ts])
    hR = np.array([np.max(X * np.cos(t - 2 * np.pi / s) + Y * np.sin(t - 2 * np.pi / s)) for t in ts])
    haus = np.max(np.abs(hK - hR))
    # common boundary points (zeros of rho - rho o g^{-1}) and their radii
    dd = r0 - rrot
    pos = dd >= 0
    idx = np.where(pos != np.roll(pos, -1))[0]
    rad = []
    for i in idx:
        f = lambda x: float(np.cos(mm * x) @ cf - np.cos(mm * (x - 2 * np.pi / s)) @ cf)
        x0 = brentq(f, ph[i], ph[i] + h, xtol=1e-15)
        rad.append(float(np.cos(mm * x0) @ cf))
    print(f"== {fname}  (M={M}, s={s}, dps={mp.mp.dps}, grid {NTH} + {NRAND} random thetas)")
    print(f"   max_grid |ell(t)-ell(t+2pi/s)| = {mp.nstr(Dmax, 6)};  max_random = {mp.nstr(Drmax, 6)}")
    print(f"   defect spectrum, largest modes: " + ", ".join(f"m={t}:{F[t]:.2e}" for t in top))
    print(f"   ell range [{ellf.min():.10f}, {ellf.max():.10f}]")
    print(f"   max|rho_K - rho_gK| = {drad:.4f};  Hausdorff(K, gK) = {haus:.4f}")
    print(f"   min rho (grid) = {r0.min():.6f}, certified > {rmin_cert:.6f};  "
          f"min k (grid) = {k.min():.4f}, certified > {kmin_cert:.4f} (Lip {Lk:.3g}, h {h:.2e})")
    print(f"   #common boundary pts = {len(idx)}; their radii: " + ", ".join(f"{x:.10f}" for x in rad)
          + f"   (sqrt2 = {np.sqrt(2):.10f}, 2/sqrt3 = {2/np.sqrt(3):.10f})", flush=True)


for f in files:
    analyse(f)

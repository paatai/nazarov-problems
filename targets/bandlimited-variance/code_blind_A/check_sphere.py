"""Numerical evidence for blind_reconstruction_A.md (round S^2, V = 0).

(a) V4: K(x,-x)/K(x,x) for degree bands [l0, l1], exact rationals, plus an
    independent check through an explicit orthonormal basis of spherical harmonics.
(b) Szego (4.5.3): sum_{k<=n} (2k+1) P_k = (n+1) P_n^{(1,0)}; decay of the
    normalized band kernel: sup_theta |k(theta)| (1 + T theta) stays bounded.
(c) Antipodal value of the normalized kernel: sharp band (~1/T) versus a smooth
    spectral cutoff psi(sqrt(P')/T) inside the band (faster than any power).
(d) Two-point covariance of (F, grad F) at near-antipodal and antipodal pairs,
    F = T^{-1} f in rescaled units: smallest eigenvalues for the sharp and the
    smoothed ensembles, and the PSD order Cov_sharp - Cov_smooth >= 0 (Lemma 2.5).

Run: nice -n 10 python3 check_sphere.py   (single-threaded numpy is enough)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
sys.dont_write_bytecode = True
from fractions import Fraction
import numpy as np
from scipy.special import eval_jacobi, eval_legendre, sph_harm_y

ALPHA = 0.3
A_CUT = ALPHA + (1 - ALPHA) / 3
B_CUT = ALPHA + 2 * (1 - ALPHA) / 3


def chi(t):
    t = np.asarray(t, dtype=float)
    u = (2 * t - A_CUT - B_CUT) / (B_CUT - A_CUT)
    out = np.zeros_like(t)
    m = np.abs(u) < 1
    out[m] = np.exp(1.0 - 1.0 / (1.0 - u[m] ** 2))
    return out


def band(T):
    l = np.arange(0, int(T) + 3)
    mu = l * (l + 1.0)
    keep = (mu >= (ALPHA * T) ** 2) & (mu <= T ** 2)
    return l[keep]


def weights_sharp(T, lmax):
    w = np.zeros(lmax + 1)
    w[band(T)] = 1.0
    return w


def weights_smooth(T, lmax):
    l = np.arange(lmax + 1)
    return chi(np.sqrt(l * (l + 1.0) + 1.0) / T) ** 2


def kernel_derivs(w, t):
    """k(t), k'(t), k''(t) for k(t) = sum_l w_l (2l+1)/(4 pi) P_l(t)."""
    l = np.arange(len(w))
    c = w * (2 * l + 1) / (4 * np.pi)
    P = np.array([eval_legendre(n, t) for n in l])
    dP = np.array([0.0 if n < 1 else (n + 1) / 2 * eval_jacobi(n - 1, 1, 1, t) for n in l])
    d2P = np.array([0.0 if n < 2 else (n + 1) * (n + 2) / 4 * eval_jacobi(n - 2, 2, 2, t) for n in l])
    return c @ P, c @ dP, c @ d2P


def two_point_cov(w, theta, T):
    """Cov of (F(x), dF(x), F(y), dF(y)), x = north pole, y at polar angle theta;
    F = T^{-1} f, derivatives in units of 1/T (rescaled metric T^2 g, s = 1)."""
    x = np.array([0.0, 0.0, 1.0])
    ex = [np.array([1.0, 0, 0]), np.array([0, 1.0, 0])]
    y = np.array([np.sin(theta), 0.0, np.cos(theta)])
    ey = [np.array([np.cos(theta), 0.0, -np.sin(theta)]), np.array([0, 1.0, 0])]
    pts = [(x, ex), (y, ey)]

    def cov_block(p, q):
        (u, eu), (v, ev) = p, q
        t = float(np.clip(u @ v, -1, 1))
        k0, k1, k2 = kernel_derivs(w, t)
        B = np.zeros((3, 3))
        B[0, 0] = k0
        for i in range(2):
            B[1 + i, 0] = k1 * (eu[i] @ v)
            B[0, 1 + i] = k1 * (u @ ev[i])
            for j in range(2):
                B[1 + i, 1 + j] = k2 * (eu[i] @ v) * (u @ ev[j]) + k1 * (eu[i] @ ev[j])
        return B

    C = np.zeros((6, 6))
    for a in range(2):
        for b in range(2):
            C[3 * a:3 * a + 3, 3 * b:3 * b + 3] = cov_block(pts[a], pts[b])
    S = np.diag([1 / T, 1 / T ** 2, 1 / T ** 2] * 2)
    return S @ C @ S


def part_a():
    print("(a) V4 exact check")
    bad = 0
    for l1 in range(0, 80):
        for l0 in range(0, l1 + 1):
            num = sum((2 * l + 1) * (-1) ** l for l in range(l0, l1 + 1))
            den = sum(2 * l + 1 for l in range(l0, l1 + 1))
            r = Fraction(num, den)
            pred = Fraction((-1) ** l1, l1 + 1 - l0) if (l1 - l0) % 2 == 0 else Fraction((-1) ** l1, l1 + 1 + l0)
            bad += r != pred
    print("   bands 0<=l0<=l1<80: mismatches =", bad)
    rng = np.random.default_rng(1)
    v = rng.normal(size=3)
    v /= np.linalg.norm(v)
    th, ph = np.arccos(v[2]), np.arctan2(v[1], v[0])
    for (l0, l1) in [(3, 9), (4, 9), (0, 12), (5, 5)]:
        Kxx = Kxm = 0.0
        for l in range(l0, l1 + 1):
            for m in range(-l, l + 1):
                Y1 = sph_harm_y(l, m, th, ph)
                Y2 = sph_harm_y(l, m, np.pi - th, ph + np.pi)
                Kxx += (Y1 * np.conj(Y1)).real
                Kxm += (Y1 * np.conj(Y2)).real
        pred = ((-1) ** l1 / (l1 + 1 - l0)) if (l1 - l0) % 2 == 0 else ((-1) ** l1 / (l1 + 1 + l0))
        print(f"   ONB check l0={l0} l1={l1}: 4piK(x,x)={4*np.pi*Kxx:.6f} (pred {(l1+1)**2-l0**2}), "
              f"ratio={Kxm/Kxx:+.6f} (pred {pred:+.6f})")


def part_b():
    print("(b) Szego (4.5.3) and decay of the normalized band kernel")
    t = np.linspace(-1, 1, 41)
    err = 0.0
    for n in range(0, 60):
        lhs = sum((2 * k + 1) * eval_legendre(k, t) for k in range(n + 1))
        err = max(err, np.max(np.abs(lhs - (n + 1) * eval_jacobi(n, 1, 0, t))) / (n + 1) ** 2)
    print(f"   max relative error of the identity, n<60: {err:.2e}")
    for T in [50, 100, 200, 400]:
        lmax = int(T) + 2
        w = weights_sharp(T, lmax)
        th = np.linspace(1e-4, np.pi, 6000)
        ct = np.cos(th)
        k = sum(w[l] * (2 * l + 1) * eval_legendre(l, ct) for l in range(lmax + 1) if w[l] != 0)
        k0 = sum(w[l] * (2 * l + 1) for l in range(lmax + 1))
        kn = k / k0
        far = th >= np.pi / 2
        print(f"   T={T}: sup|k|(1+T theta) = {np.max(np.abs(kn) * (1 + T * th)):.3f}, "
              f"sup_(theta>=pi/2) T|k| = {np.max(T * np.abs(kn[far])):.3f}, T|k(pi)| = {T*abs(kn[-1]):.3f}")


def part_c():
    print("(c) antipodal normalized kernel: sharp vs smooth cutoff")
    for T in [25, 50, 100, 200, 400, 800]:
        lmax = int(T) + 2
        ws, wg = weights_sharp(T, lmax), weights_smooth(T, lmax)
        l = np.arange(lmax + 1)
        sgn = (-1.0) ** l
        rs = (ws * (2 * l + 1) * sgn).sum() / (ws * (2 * l + 1)).sum()
        rg = (wg * (2 * l + 1) * sgn).sum() / (wg * (2 * l + 1)).sum()
        print(f"   T={T}: sharp k(pi)/k(0) = {rs:+.3e} (T*ratio {T*rs:+.3f}), smooth = {rg:+.3e}")


def part_d():
    print("(d) two-point covariance of (F, grad F), rescaled units")
    for T in [40, 80, 160]:
        lmax = int(T) + 2
        ws, wg = weights_sharp(T, lmax), weights_smooth(T, lmax)
        for theta in [3.0 / T, np.pi / 2, np.pi - 1.0 / T, np.pi]:
            Cs, Cg = two_point_cov(ws, theta, T), two_point_cov(wg, theta, T)
            ls, lg = np.linalg.eigvalsh(Cs)[0], np.linalg.eigvalsh(Cg)[0]
            ld = np.linalg.eigvalsh(Cs - Cg)[0]
            print(f"   T={T} theta={theta:.4f}: lmin sharp={ls:.4e} smooth={lg:.4e} "
                  f"lmin(sharp-smooth)={ld:+.2e} offdiag norm sharp={np.linalg.norm(Cs[:3,3:],2):.3e} "
                  f"smooth={np.linalg.norm(Cg[:3,3:],2):.3e}")


def part_e():
    """Lemma 2.4 on S^2: T^{-2} kappa_T(theta = w/T) -> k_psi(w) = (2 pi)^{-1} int psi(r) J_0(w r) r dr."""
    from scipy.special import j0
    from scipy.integrate import quad
    print("(e) local scaling limit of the smoothed kernel (Lemma 2.4)")
    ws_ = [0.0, 1.0, 3.0, 10.0]
    lim = [quad(lambda r: chi(np.array([r]))[0] ** 2 * j0(w * r) * r, A_CUT, B_CUT, limit=200)[0] / (2 * np.pi) for w in ws_]
    print("   limit k_psi(w):", " ".join(f"{v:+.6e}" for v in lim))
    for T in [50, 100, 200, 400, 800]:
        lmax = int(T) + 2
        wg = weights_smooth(T, lmax)
        vals = []
        for w in ws_:
            k0 = kernel_derivs(wg, float(np.cos(w / T)))[0] / T ** 2
            vals.append(k0)
        print(f"   T={T}:", " ".join(f"{v:+.6e}" for v in vals),
              " max abs err =", f"{max(abs(a-b) for a, b in zip(vals, lim)):.2e}")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
